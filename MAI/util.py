"""
Utility helpers for database-style function calls, alert ingestion, and FAISS search.

All query templates live here so the LLM agents only have to reference function
names instead of generating ad-hoc Cypher. Each helper returns compact natural
language snippets to keep the conversational context short.
"""

from __future__ import annotations

import csv
import logging
import os
import pickle
from collections import defaultdict, OrderedDict
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

logger = logging.getLogger(__name__)

try:  # Lazy optional dependencies for FAISS search.
    import numpy as np  # type: ignore
except ImportError:  # pragma: no cover - dependency optional
    np = None  # type: ignore

try:
    import faiss  # type: ignore
except ImportError:  # pragma: no cover - dependency optional
    faiss = None  # type: ignore

try:  # Optional dependency for PostgreSQL access.
    import psycopg2  # type: ignore
    from psycopg2 import sql  # type: ignore
    from psycopg2.extras import RealDictCursor  # type: ignore
except ImportError:  # pragma: no cover - dependency optional
    psycopg2 = None  # type: ignore
    sql = None  # type: ignore
    RealDictCursor = None  # type: ignore


RunQueryFn = Callable[..., List[Dict[str, Any]]]


# ------------------------------------------------------------------------------
# Environment helpers
# ------------------------------------------------------------------------------


def load_env_file(path: str = ".env") -> None:
    env_path = Path(path)
    if not env_path.exists():
        return
    with env_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


def _get_env_var(name: str) -> Optional[str]:
    return os.getenv(name) or os.getenv(name.upper())


def get_postgres_connection():
    """
    Create a PostgreSQL connection using credentials from the environment.
    """

    if psycopg2 is None:
        logger.error("psycopg2 is not installed; cannot connect to PostgreSQL.")
        return None

    load_env_file()
    user = _get_env_var("pg_user")
    password = _get_env_var("pg_password")
    host = _get_env_var("pg_host")
    port = _get_env_var("pg_port")
    database = _get_env_var("pg_database")

    missing = [name for name, value in (("pg_user", user), ("pg_password", password), ("pg_host", host), ("pg_port", port), ("pg_database", database)) if not value]
    if missing:
        logger.error("Missing PostgreSQL credentials: %s", ", ".join(missing))
        return None

    try:
        return psycopg2.connect(
            user=user,
            password=password,
            host=host,
            port=port,
            dbname=database,
        )
    except Exception as exc:  # pragma: no cover - best effort logging
        logger.error("Failed to connect to PostgreSQL: %s", exc)
        return None


BENIGN_REFERENCE_GRAPH_MAP: Dict[str, List[str]] = {
    "cadets_e3": [
        "graph_2",
        "graph_3",
        "graph_4",
        "graph_5",
        "graph_7",
        "graph_8",
        "graph_9",
        "graph_10",
    ],
    "theia_e3": [
        "graph_2",
        "graph_3",
        "graph_4",
        "graph_5",
        "graph_9",
    ],
}

# ------------------------------------------------------------------------------
# Query templates
# ------------------------------------------------------------------------------

NODE_METADATA_QUERY = """
MATCH (n {node_uuid: $node_uuid})
WHERE $graph_name IS NULL OR n.graph_name = $graph_name
RETURN elementId(n) AS internal_id,
       n.graph_name AS graph_name,
       n.label AS label,
       n.node_type AS node_type
LIMIT 1
"""

NODE_NEIGHBOR_QUERY = """
MATCH (n {node_uuid: $node_uuid})-[r]->(m)
WHERE $graph_name IS NULL OR n.graph_name = $graph_name
RETURN 'OUT' AS direction,
       r.label AS edge_label,
       m.node_uuid AS neighbor_uuid,
       m.label AS neighbor_label,
       m.node_type AS neighbor_type
UNION ALL
MATCH (m)-[r]->(n {node_uuid: $node_uuid})
WHERE $graph_name IS NULL OR n.graph_name = $graph_name
RETURN 'IN' AS direction,
       r.label AS edge_label,
       m.node_uuid AS neighbor_uuid,
       m.label AS neighbor_label,
       m.node_type AS neighbor_type
"""

TEMPORAL_EVENTS_QUERY = """
MATCH (n {node_uuid: $node_uuid})-[r]-(m)
WHERE ($graph_name IS NULL OR n.graph_name = $graph_name) AND r.time IS NOT NULL
RETURN CASE WHEN startNode(r) = n THEN 'OUT' ELSE 'IN' END AS direction,
       r.time AS ts,
       r.label AS edge_label,
       m.node_uuid AS neighbor_uuid,
       m.label AS neighbor_label,
       m.node_type AS neighbor_type
ORDER BY ts ASC
LIMIT $limit
"""

REFERENCE_NODE_QUERY = """
MATCH (ref {label: $label, node_type: $node_type})
WHERE ref.graph_name IN $graphs
WITH ref LIMIT $limit
OPTIONAL MATCH (ref)-[r]->(nbr)
RETURN ref.graph_name AS graph_name,
       ref.node_uuid AS ref_uuid,
       ref.label AS ref_label,
       ref.node_type AS ref_node_type,
       'OUT' AS direction,
       r.label AS edge_label,
       nbr.label AS neighbor_label,
       nbr.node_uuid AS neighbor_uuid,
       nbr.node_type AS neighbor_type
UNION ALL
MATCH (ref {label: $label, node_type: $node_type})
WHERE ref.graph_name IN $graphs
WITH ref LIMIT $limit
OPTIONAL MATCH (nbr)-[r]->(ref)
RETURN ref.graph_name AS graph_name,
       ref.node_uuid AS ref_uuid,
       ref.label AS ref_label,
       ref.node_type AS ref_node_type,
       'IN' AS direction,
       r.label AS edge_label,
       nbr.label AS neighbor_label,
       nbr.node_uuid AS neighbor_uuid,
       nbr.node_type AS neighbor_type
"""

LABEL_NEIGHBOR_QUERY = """
MATCH (ref {label: $label})
WHERE ref.graph_name IN $graphs
WITH ref LIMIT $limit
OPTIONAL MATCH (ref)-[r]->(nbr)
RETURN ref.graph_name AS graph_name,
       ref.node_uuid AS ref_uuid,
       ref.label AS ref_label,
       ref.node_type AS ref_node_type,
       'OUT' AS direction,
       r.label AS edge_label,
       nbr.label AS neighbor_label,
       nbr.node_uuid AS neighbor_uuid,
       nbr.node_type AS neighbor_type
UNION ALL
MATCH (ref {label: $label})
WHERE ref.graph_name IN $graphs
WITH ref LIMIT $limit
OPTIONAL MATCH (nbr)-[r]->(ref)
RETURN ref.graph_name AS graph_name,
       ref.node_uuid AS ref_uuid,
       ref.label AS ref_label,
       ref.node_type AS ref_node_type,
       'IN' AS direction,
       r.label AS edge_label,
       nbr.label AS neighbor_label,
       nbr.node_uuid AS neighbor_uuid,
       nbr.node_type AS neighbor_type
"""


# ------------------------------------------------------------------------------
# Alert ingestion helpers
# ------------------------------------------------------------------------------


def load_subject_alert_rows(
    csv_path: str,
    source: str = "auto",
) -> Tuple[List[Dict[str, str]], str]:
    """
    Load alert rows from PostgreSQL or CSV.

    Args:
        csv_path: Path to the CSV file (used when source='csv' or as fallback)
        source: Data source - 'auto' (try PostgreSQL first, fallback to CSV),
                'postgres' (PostgreSQL only), or 'csv' (CSV only)

    Returns subject-only rows and a compact summary string.
    """
    source = source.lower()

    # Try PostgreSQL first for 'auto' or 'postgres' mode
    if source in ("auto", "postgres"):
        pg_rows = _load_alert_rows_from_postgres()
        if pg_rows is not None:
            subject_rows = _prepare_subject_alert_rows(pg_rows)
            summary = summarize_alert_rows(subject_rows)
            summary = f"{summary}\n(Source: PostgreSQL alert table)"
            logger.info("Loaded %d subject alerts from PostgreSQL.", len(subject_rows))
            return subject_rows, summary
        elif source == "postgres":
            logger.error("Failed to load from PostgreSQL and source is set to 'postgres' only.")
            return [], "Failed to load alerts from PostgreSQL."

    # Fallback to CSV for 'auto' mode or use CSV directly for 'csv' mode
    if source in ("auto", "csv"):
        logger.info("Loading alerts from CSV file %s.", csv_path)
        subject_rows, summary = _load_subject_alert_rows_from_csv(csv_path)
        summary = f"{summary}\n(Source: CSV file {csv_path})"
        return subject_rows, summary

    logger.error("Invalid source '%s'. Must be 'auto', 'postgres', or 'csv'.", source)
    return [], f"Invalid data source: {source}"


def _prepare_subject_alert_rows(
    rows: Iterable[Dict[str, Any]]
) -> List[Dict[str, str]]:
    subject_rows: List[Dict[str, str]] = []
    for row in rows:
        normalized = {key: ("" if value is None else str(value).strip()) for key, value in row.items()}
        if normalized.get("node_type", "").lower() != "subject":
            continue
        # Always set pretriage_label to REVIEW_NEEDED
        normalized["pretriage_label"] = normalized.get("pretriage_label") or "REVIEW_NEEDED"
        subject_rows.append(normalized)
    return subject_rows


def _load_subject_alert_rows_from_csv(
    csv_path: str,
) -> Tuple[List[Dict[str, str]], str]:
    path = Path(csv_path)
    if not path.exists():
        logger.warning("CSV file %s not found.", csv_path)
        return [], f"No subject alerts found because {csv_path} does not exist."

    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        normalized_rows = [{key: (value or "").strip() for key, value in row.items()} for row in reader]

    subject_rows = _prepare_subject_alert_rows(normalized_rows)
    summary = summarize_alert_rows(subject_rows)
    return subject_rows, summary


def _load_alert_rows_from_postgres() -> Optional[List[Dict[str, Any]]]:
    connection = get_postgres_connection()
    if not connection or RealDictCursor is None:
        return None

    try:
        with connection:
            with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """
                    SELECT
                        graph_name,
                        node_uuid,
                        node_type,
                        label,
                        result
                    FROM alert
                    """
                )
                records = cursor.fetchall()
    except Exception as exc:  # pragma: no cover - best effort logging
        logger.error("Failed to load alerts from PostgreSQL: %s", exc)
        return None
    finally:
        connection.close()

    return [dict(record) for record in records]


def summarize_alert_rows(
    all_rows: Sequence[Dict[str, str]],
    sample_size: int = 3,
) -> str:
    """Return a compact description of subject alerts."""

    if not all_rows:
        return "No subject alerts available for review."

    lines = [
        f"Subject alerts: {len(all_rows)} rows.",
    ]
    if all_rows:
        examples = all_rows[:sample_size]
        lines.append("Examples of alerts:")
        for row in examples:
            lines.append(
                f"- {row.get('graph_name')} | {row.get('node_uuid')} | "
                f"label={row.get('label')}"
            )
    return "\n".join(lines)


def _ensure_iocs_table(connection, table_name: str = "IOCs") -> bool:
    """Ensure IOC storage table exists before read/write operations."""

    if sql is None:
        logger.error("psycopg2.sql is unavailable; cannot ensure IOC table.")
        return False

    create_sql = sql.SQL(
        """
        CREATE TABLE IF NOT EXISTS {table} (
            graph_name TEXT NOT NULL,
            node_uuid TEXT NOT NULL,
            node_type TEXT,
            label TEXT,
            related_ioc_uuid TEXT,
            related_ioc_label TEXT,
            event TEXT,
            reason TEXT,
            created_at TIMESTAMP DEFAULT NOW(),
            updated_at TIMESTAMP DEFAULT NOW(),
            PRIMARY KEY (graph_name, node_uuid)
        )
        """
    ).format(table=sql.Identifier(table_name))

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(create_sql)
        return True
    except Exception as exc:  # pragma: no cover - best effort logging
        logger.error("Failed to ensure IOC table exists: %s", exc)
        return False


def persist_iocs(
    records: Sequence[Dict[str, Optional[str]]],
    table_name: str = "IOCs",
) -> int:
    """Persist IOC candidates into PostgreSQL."""

    if not records:
        return 0

    if sql is None:
        logger.error("psycopg2.sql is unavailable; cannot persist IOC records.")
        return 0

    connection = get_postgres_connection()
    if not connection:
        logger.error("Unable to connect to PostgreSQL; IOC persistence skipped.")
        return 0

    if not _ensure_iocs_table(connection, table_name):
        connection.close()
        return 0

    affected = 0
    insert_sql = sql.SQL(
        """
        INSERT INTO {table} (
            graph_name,
            node_uuid,
            node_type,
            label,
            related_ioc_uuid,
            related_ioc_label,
            event,
            reason
        )
        SELECT %s, %s, %s, %s, %s, %s, %s, %s
        WHERE NOT EXISTS (
            SELECT 1 FROM {table}
            WHERE graph_name = %s AND node_uuid = %s
        )
        """
    ).format(table=sql.Identifier(table_name))
    update_sql = sql.SQL(
        """
        UPDATE {table}
        SET
            node_type = %s,
            label = %s,
            related_ioc_uuid = %s,
            related_ioc_label = %s,
            event = %s,
            reason = %s
        WHERE graph_name = %s AND node_uuid = %s
        """
    ).format(table=sql.Identifier(table_name))

    try:
        with connection:
            with connection.cursor() as cursor:
                for record in records:
                    params = (
                        record.get("graph_name") or "",
                        record.get("node_uuid") or "",
                        record.get("node_type") or "",
                        record.get("label"),
                        record.get("related_ioc_uuid"),
                        record.get("related_ioc_label"),
                        record.get("event"),
                        record.get("reason"),
                        record.get("graph_name") or "",
                        record.get("node_uuid") or "",
                    )
                    cursor.execute(insert_sql, params)
                    if cursor.rowcount == 0:
                        update_params = (
                            record.get("node_type") or "",
                            record.get("label"),
                            record.get("related_ioc_uuid"),
                            record.get("related_ioc_label"),
                            record.get("event"),
                            record.get("reason"),
                            record.get("graph_name") or "",
                            record.get("node_uuid") or "",
                        )
                        cursor.execute(update_sql, update_params)
                    affected += cursor.rowcount
    except Exception as exc:  # pragma: no cover - best effort logging
        logger.error("Failed to persist IOC records: %s", exc)
    finally:
        connection.close()

    return affected


def remove_iocs(
    records: Sequence[Dict[str, Optional[str]]],
    table_name: str = "IOCs",
) -> int:
    """Delete IOC rows for the provided graph/node combinations."""

    if not records:
        return 0

    if sql is None:
        logger.error("psycopg2.sql is unavailable; cannot remove IOC records.")
        return 0

    connection = get_postgres_connection()
    if not connection:
        logger.error("Unable to connect to PostgreSQL; IOC removal skipped.")
        return 0

    if not _ensure_iocs_table(connection, table_name):
        connection.close()
        return 0

    removed = 0
    delete_sql = sql.SQL(
        """
        DELETE FROM {table}
        WHERE graph_name = %s AND node_uuid = %s
        """
    ).format(table=sql.Identifier(table_name))

    try:
        with connection:
            with connection.cursor() as cursor:
                for record in records:
                    graph = record.get("graph_name")
                    node_uuid = record.get("node_uuid")
                    if not graph or not node_uuid:
                        continue
                    cursor.execute(delete_sql, (graph, node_uuid))
                    removed += cursor.rowcount
    except Exception as exc:  # pragma: no cover
        logger.error("Failed to remove IOC records: %s", exc)
    finally:
        connection.close()

    return removed


def fetch_iocs(
    table_name: str = "IOCs",
    graph_name: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Load IOC rows for downstream analysis."""

    connection = get_postgres_connection()
    if not connection:
        logger.error("Unable to connect to PostgreSQL; IOC fetch skipped.")
        return []

    if not _ensure_iocs_table(connection, table_name):
        connection.close()
        return []

    rows: List[Dict[str, Any]] = []
    query = (
        f'SELECT graph_name, node_uuid, node_type, label, '
        f'related_ioc_uuid, related_ioc_label, event, reason '
        f'FROM "{table_name}"'
    )
    params: Tuple[Any, ...] = ()
    if graph_name:
        query += " WHERE graph_name = %s"
        params = (graph_name,)

    try:
        cursor_kwargs: Dict[str, Any] = {}
        if RealDictCursor:
            cursor_kwargs["cursor_factory"] = RealDictCursor
        with connection:
            with connection.cursor(**cursor_kwargs) as cursor:
                cursor.execute(query, params)
                records = cursor.fetchall()
                if isinstance(records, list):
                    rows = [dict(record) for record in records]
    except Exception as exc:  # pragma: no cover - best effort logging
        logger.error("Failed to fetch IOC records: %s", exc)
    finally:
        connection.close()

    return rows


def ioc_exists(
    graph_name: str,
    node_uuid: str,
    table_name: str = "IOCs",
) -> bool:
    """Check whether a node already exists in IOC storage."""

    connection = get_postgres_connection()
    if not connection:
        logger.error("Unable to connect to PostgreSQL; IOC existence check skipped.")
        return False

    if not _ensure_iocs_table(connection, table_name):
        connection.close()
        return False

    exists = False
    query = f'SELECT 1 FROM "{table_name}" WHERE graph_name = %s AND node_uuid = %s LIMIT 1'
    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(query, (graph_name, node_uuid))
                exists = cursor.fetchone() is not None
    except Exception as exc:  # pragma: no cover - best effort logging
        logger.error("Failed to check IOC existence: %s", exc)
    finally:
        connection.close()

    return exists


# ------------------------------------------------------------------------------
# Neo4j helper routines
# ------------------------------------------------------------------------------


def merge_directional_edges(
    records: Iterable[Dict[str, Any]],
) -> Tuple[Dict[str, Dict[str, Dict[str, int]]], Dict[str, str], Dict[str, str]]:
    """
    Collapse rows describing edges into frequency buckets keyed by direction,
    edge label, and neighbor UUID.

    Each record should contain:
      - direction: "OUT" or "IN"
      - edge_label: relationship type or operation name
      - neighbor_uuid: identifier of the neighboring node
      - neighbor_label: (optional) friendly label for readability
      - neighbor_type: (optional) type of the neighbor node
    
    Returns:
      - merged: Dict[direction][neighbor_id][edge_label] = count
      - neighbor_names: Dict[neighbor_id] = label
      - neighbor_types: Dict[neighbor_id] = node_type
    """

    merged: Dict[str, Dict[str, Dict[str, int]]] = {
        "out": defaultdict(lambda: defaultdict(int)),
        "in": defaultdict(lambda: defaultdict(int)),
    }
    neighbor_names: Dict[str, str] = {}
    neighbor_types: Dict[str, str] = {}

    for row in records:
        direction = "out" if str(row.get("direction", "OUT")).upper() == "OUT" else "in"
        edge_label = row.get("edge_label") or row.get("operation") or "UNKNOWN"
        neighbor_id = row.get("neighbor_uuid") or row.get("neighbor_id") or row.get("neighbor_label") or "unknown"
        neighbor_label = row.get("neighbor_label") or neighbor_id
        neighbor_type = row.get("neighbor_type") or "unknown"

        merged[direction][neighbor_id][edge_label] += 1
        neighbor_names[neighbor_id] = neighbor_label
        neighbor_types[neighbor_id] = neighbor_type

    return merged, neighbor_names, neighbor_types


def format_directional_edges(
    records: Iterable[Dict[str, Any]],
    max_entries: int = 80,
) -> str:
    """
    Format merged edge patterns in a compact, readable way.
    
    Groups neighbors by identical edge patterns and merges them.
    
    Format examples:
    - EVENT_CLOSE -> file::None * 3 -> EVENT_OPEN
    - EVENT_CLOSE -> {file::None * 3, netflow::128.55.12.73:80} -> EVENT_READ
    """

    def _render_neighbor_group(neighbors_list: List[Tuple[str, int]]) -> str:
        """
        Collapse duplicate neighbor descriptions and render them in insertion order.
        """
        aggregated: OrderedDict[str, int] = OrderedDict()
        for node_display, count in neighbors_list:
            numeric_count = 1
            try:
                numeric_count = int(count)
            except (TypeError, ValueError):
                numeric_count = 1
            if numeric_count < 1:
                numeric_count = 1
            aggregated[node_display] = aggregated.get(node_display, 0) + numeric_count

        node_parts: List[str] = []
        for node_display, total_count in aggregated.items():
            if total_count > 1:
                node_parts.append(f"{node_display} * {total_count}")
            else:
                node_parts.append(node_display)
        return "{" + ", ".join(node_parts) + "}"

    merged, neighbor_names, neighbor_types = merge_directional_edges(records)
    
    # Group by edge pattern: (out_edge, in_edge) -> [(neighbor_info, count), ...]
    edge_pattern_groups = defaultdict(list)
    out_only_patterns = defaultdict(list)
    in_only_patterns = defaultdict(list)
    
    # Process neighbors that have both OUT and IN edges
    for neighbor_id in merged["out"].keys():
        if neighbor_id in merged["in"]:
            out_edges = merged["out"][neighbor_id]
            in_edges = merged["in"][neighbor_id]
            neighbor_label = neighbor_names.get(neighbor_id, neighbor_id)
            neighbor_type = neighbor_types.get(neighbor_id, "unknown")
            
            # Create patterns for each OUT-IN edge pair
            for out_edge, out_count in out_edges.items():
                for in_edge, in_count in in_edges.items():
                    total_count = min(out_count, in_count)
                    pattern_key = (out_edge, in_edge)
                    node_display = f"{neighbor_type}::{neighbor_label}"
                    edge_pattern_groups[pattern_key].append((node_display, total_count))
    
    # Process neighbors with only OUT edges
    for neighbor_id, edges in merged["out"].items():
        if neighbor_id not in merged["in"]:
            neighbor_label = neighbor_names.get(neighbor_id, neighbor_id)
            neighbor_type = neighbor_types.get(neighbor_id, "unknown")
            node_display = f"{neighbor_type}::{neighbor_label}"
            
            for edge_label, count in edges.items():
                out_only_patterns[edge_label].append((node_display, count))
    
    # Process neighbors with only IN edges
    for neighbor_id, edges in merged["in"].items():
        if neighbor_id not in merged["out"]:
            neighbor_label = neighbor_names.get(neighbor_id, neighbor_id)
            neighbor_type = neighbor_types.get(neighbor_id, "unknown")
            node_display = f"{neighbor_type}::{neighbor_label}"
            
            for edge_label, count in edges.items():
                in_only_patterns[edge_label].append((node_display, count))
    
    # Format the output patterns
    patterns = []
    
    # Format bidirectional patterns (OUT and IN)
    for (out_edge, in_edge), neighbors_list in edge_pattern_groups.items():
        if len(neighbors_list) == 1:
            # Single neighbor
            node_display, count = neighbors_list[0]
            count_str = f" * {count}" if count > 1 else ""
            pattern = f"{out_edge} -> {node_display}{count_str} -> {in_edge}"
        else:
            # Multiple neighbors with same edge pattern - group them
            nodes_str = _render_neighbor_group(neighbors_list)
            pattern = f"{out_edge} -> {nodes_str} -> {in_edge}"
        
        patterns.append(pattern)
        if len(patterns) >= max_entries:
            break
    
    # Format OUT-only patterns
    if len(patterns) < max_entries:
        for edge_label, neighbors_list in out_only_patterns.items():
            if len(neighbors_list) == 1:
                node_display, count = neighbors_list[0]
                count_str = f" * {count}" if count > 1 else ""
                pattern = f"{edge_label} -> {node_display}{count_str}"
            else:
                nodes_str = _render_neighbor_group(neighbors_list)
                pattern = f"{edge_label} -> {nodes_str}"
            
            patterns.append(pattern)
            if len(patterns) >= max_entries:
                break
    
    # Format IN-only patterns
    if len(patterns) < max_entries:
        for edge_label, neighbors_list in in_only_patterns.items():
            if len(neighbors_list) == 1:
                node_display, count = neighbors_list[0]
                count_str = f" * {count}" if count > 1 else ""
                pattern = f"{node_display}{count_str} -> {edge_label}"
            else:
                nodes_str = _render_neighbor_group(neighbors_list)
                pattern = f"{nodes_str} -> {edge_label}"
            
            patterns.append(pattern)
            if len(patterns) >= max_entries:
                break
    
    if len(patterns) >= max_entries:
        total_patterns = len(edge_pattern_groups) + len(out_only_patterns) + len(in_only_patterns)
        if total_patterns > len(patterns):
            patterns.append("... (truncated)")
    
    return "\n".join(patterns) if patterns else "No neighbors"


def query_node_by_uuid(
    run_query: RunQueryFn,
    node_uuid: str,
    graph_name: Optional[str] = None,
    neighbor_limit: int = 400,
    neighbor_summary_limit: int = 80,
) -> Tuple[str, List[Dict[str, Any]]]:
    """Return a natural-language snapshot for a specific node."""

    meta = run_query(NODE_METADATA_QUERY, node_uuid=node_uuid, graph_name=graph_name)
    if not meta:
        return f"Node {node_uuid} not found in Neo4j.", [
            {"name": "node_metadata", "query": NODE_METADATA_QUERY, "rows": []}
        ]

    node_meta = meta[0]
    edge_query = f"{NODE_NEIGHBOR_QUERY}\nLIMIT {int(neighbor_limit)}"
    neighbors = run_query(edge_query, node_uuid=node_uuid, graph_name=graph_name)
    summary = format_directional_edges(neighbors, max_entries=neighbor_summary_limit)
    summary_text = "\n".join(
        [
            f"node_uuid: {node_uuid}",
            f"graph_name: {node_meta.get('graph_name')}",
            f"label: {node_meta.get('label')}",
            f"node_type: {node_meta.get('node_type')}",
            "neighbors:",
            summary,
        ]
    )
    queries = [
        {"name": "node_metadata", "query": NODE_METADATA_QUERY, "rows": meta},
        {"name": "node_neighbors", "query": edge_query, "rows": neighbors},
    ]
    return summary_text, queries


def query_temporal_events(
    run_query: RunQueryFn,
    node_uuid: str,
    graph_name: Optional[str] = None,
    limit: int = 50,
) -> Tuple[str, List[Dict[str, Any]]]:
    """Retrieve chronological relationships in a compact format without timestamps."""

    records = run_query(
        TEMPORAL_EVENTS_QUERY,
        node_uuid=node_uuid,
        graph_name=graph_name,
        limit=limit,
    )
    if not records:
        return "No temporal events available.", [
            {"name": "temporal_events", "query": TEMPORAL_EVENTS_QUERY, "rows": []}
        ]
    
    # Use the same formatting logic as directional edges (without timestamps)
    text = format_directional_edges(records, max_entries=limit)
    
    return text, [{"name": "temporal_events", "query": TEMPORAL_EVENTS_QUERY, "rows": records}]


def query_reference_nodes(
    run_query: RunQueryFn,
    label: Optional[str],
    node_type: Optional[str],
    graphs: Sequence[str],
    limit: int = 3,
) -> Tuple[str, List[Dict[str, Any]]]:
    """Fetch benign reference nodes filtered by label + node_type."""

    if not label or not node_type:
        return (
            "Insufficient inputs for reference lookup (label/node_type required).",
            [{"name": "reference_nodes", "query": REFERENCE_NODE_QUERY, "rows": []}],
        )

    records = run_query(
        REFERENCE_NODE_QUERY,
        label=label,
        node_type=node_type,
        graphs=list(graphs),
        limit=limit,
    )
    summary = _summarize_reference_rows(records)
    return summary, [{"name": "reference_nodes", "query": REFERENCE_NODE_QUERY, "rows": records}]


def query_label_neighbors(
    run_query: RunQueryFn,
    label: Optional[str],
    graphs: Sequence[str],
    limit: int = 3,
) -> Tuple[str, List[Dict[str, Any]]]:
    """Fetch benign nodes by label only (used for False Positive comparison)."""

    if not label:
        return (
            "Label missing; cannot fetch homologous nodes.",
            [{"name": "label_neighbors", "query": LABEL_NEIGHBOR_QUERY, "rows": []}],
        )
    records = run_query(
        LABEL_NEIGHBOR_QUERY,
        label=label,
        graphs=list(graphs),
        limit=limit,
    )
    summary = _summarize_reference_rows(records)
    return summary, [{"name": "label_neighbors", "query": LABEL_NEIGHBOR_QUERY, "rows": records}]


def _summarize_reference_rows(
    records: Sequence[Dict[str, Any]],
    edge_summary_limit: int = 60,
) -> str:
    if not records:
        return "No matching benign references."

    grouped: Dict[str, Dict[str, Any]] = {}
    for row in records:
        ref_uuid = row.get("ref_uuid") or row.get("graph_name") or "unknown"
        container = grouped.setdefault(
            ref_uuid,
            {
                "graph_name": row.get("graph_name"),
                "ref_label": row.get("ref_label"),
                "node_type": row.get("ref_node_type"),
                "edges": [],
            },
        )
        container["edges"].append(row)

    lines: List[str] = []
    for data in grouped.values():
        summary = format_directional_edges(data["edges"], max_entries=edge_summary_limit)
        lines.append(
            f"{data['graph_name']}::{data['ref_label']} ({data['node_type']}) => {summary}"
        )
    return "\n".join(lines)


# ------------------------------------------------------------------------------
# FAISS helper
# ------------------------------------------------------------------------------


class FaissNodeSearcher:
    """Lazy FAISS index wrapper for retrieving similar node UUIDs."""

    def __init__(
        self,
        embedding_path_benign: str = "result/node_embeddings.pkl",
        run_query: Optional[RunQueryFn] = None,
    ) -> None:
        self.embedding_path = Path(embedding_path_benign)
        self.run_query = run_query
        self._index = None
        self._matrix = None
        self._uuid_list: List[str] = []
        self._lookup: Dict[str, int] = {}
        self._loaded = False

    def _load(self) -> None:
        if self._loaded:
            return
        self._loaded = True
        if np is None or faiss is None:
            logger.warning("FAISS or NumPy not installed; similarity search disabled.")
            return
        if not self.embedding_path.exists():
            logger.warning("Embedding file %s missing.", self.embedding_path)
            return
        with self.embedding_path.open("rb") as handle:
            data = pickle.load(handle)
        if not isinstance(data, dict) or not data:
            logger.warning("Embedding file %s is empty.", self.embedding_path)
            return
        uuid_list = list(data.keys())
        matrix = np.array([data[uuid] for uuid in uuid_list], dtype=np.float32)
        dimension = matrix.shape[1]
        index = faiss.IndexFlatL2(dimension)
        index.add(matrix)
        self._uuid_list = uuid_list
        self._matrix = matrix
        self._index = index
        self._lookup = {uuid: idx for idx, uuid in enumerate(uuid_list)}

    def _fetch_embedding_from_db(self, node_uuid: str, graph_name: Optional[str] = None) -> Optional[List[float]]:
        """Fetch node embedding from Neo4j database."""
        if self.run_query is None:
            return None
        try:
            query = """
            MATCH (n {node_uuid: $node_uuid})
            WHERE ($graph_name IS NULL OR n.graph_name = $graph_name) AND n.embedding IS NOT NULL
            RETURN n.embedding AS embedding
            LIMIT 1
            """
            results = self.run_query(query, node_uuid=node_uuid, graph_name=graph_name)
            if results and results[0].get("embedding"):
                embedding = results[0]["embedding"]
                if isinstance(embedding, (list, tuple)):
                    return list(embedding)
                logger.warning("Invalid embedding format for node %s", node_uuid)
            else:
                logger.info("No embedding found in Neo4j for node %s", node_uuid)
        except Exception as exc:
            logger.warning("Failed to fetch embedding from Neo4j for node %s: %s", node_uuid, exc)
        return None

    def search_by_uuid(self, node_uuid: str, k: int = 1, graph_name: Optional[str] = None) -> str:
        self._load()
        if self._index is None or self._matrix is None:
            return "FAISS search unavailable (missing dependencies, file, or embeddings)."
        idx = self._lookup.get(node_uuid)
        
        # If node is not in local matrix, try fetching from Neo4j
        if idx is None:
            logger.info("Node %s not in local embedding store, querying Neo4j...", node_uuid)
            embedding = self._fetch_embedding_from_db(node_uuid, graph_name=graph_name)
            if embedding is not None:
                # Use search_by_embedding for nodes fetched from database
                result = self.search_by_embedding(embedding, k=k)
                # Add context that this was fetched from database
                return f"Embedding for {node_uuid} fetched from Neo4j database.\n{result}"
            else:
                return f"Node {node_uuid} missing from both local embedding store and Neo4j database."
        
        # Node found in local matrix, use direct lookup
        neighbors = min(max(k + 1, 1), len(self._uuid_list))
        distances, indices = self._index.search(self._matrix[idx : idx + 1], neighbors)
        pairs = []
        for distance, neighbor_idx in zip(distances[0], indices[0]):
            neighbor_uuid = self._uuid_list[neighbor_idx]
            if neighbor_uuid == node_uuid:
                continue
            pairs.append((neighbor_uuid, float(distance)))
        if not pairs:
            return f"No neighbors returned for {node_uuid}."
        lines = [f"Top similar nodes for {node_uuid} (FAISS L2 distance):"]
        for neighbor_uuid, distance in pairs[:k]:
            lines.append(f"- {neighbor_uuid} -> distance={distance:.4f}")
        return "\n".join(lines)

    def search_by_embedding(self, embedding: Sequence[float], k: int = 1) -> str:
        self._load()
        if self._index is None:
            return "FAISS search unavailable (missing dependencies, file, or embeddings)."
        if np is None:
            return "NumPy not installed; cannot run embedding search."
        vector = np.array([embedding], dtype=np.float32)
        neighbors = min(max(k, 1), len(self._uuid_list))
        distances, indices = self._index.search(vector, neighbors)
        if len(indices) == 0:
            return "Index returned no neighbors."
        lines = ["Top matches for provided embedding:"]
        for distance, idx in zip(distances[0], indices[0]):
            uuid = self._uuid_list[idx]
            lines.append(f"- {uuid} -> distance={float(distance):.4f}")
        return "\n".join(lines)
    
    def get_most_similar_node_uuid(self, node_uuid: str) -> Optional[str]:
        """Get the UUID of the most similar node to the given node."""
        self._load()
        if self._index is None or self._matrix is None:
            return None
        idx = self._lookup.get(node_uuid)
        
        if idx is None:
            # Try fetching from Neo4j
            embedding = self._fetch_embedding_from_db(node_uuid)
            if embedding is not None and np is not None:
                vector = np.array([embedding], dtype=np.float32)
                distances, indices = self._index.search(vector, 1)
                if len(indices) > 0 and len(indices[0]) > 0:
                    return self._uuid_list[indices[0][0]]
            return None
        
        # Search for most similar (excluding itself)
        neighbors = min(2, len(self._uuid_list))
        distances, indices = self._index.search(self._matrix[idx : idx + 1], neighbors)
        
        for neighbor_idx in indices[0]:
            neighbor_uuid = self._uuid_list[neighbor_idx]
            if neighbor_uuid != node_uuid:
                return neighbor_uuid
        return None


__all__ = [
    "BENIGN_REFERENCE_GRAPH_MAP",
    "FaissNodeSearcher",
    "LABEL_NEIGHBOR_QUERY",
    "NODE_METADATA_QUERY",
    "NODE_NEIGHBOR_QUERY",
    "REFERENCE_NODE_QUERY",
    "TEMPORAL_EVENTS_QUERY",
    "format_directional_edges",
    "load_subject_alert_rows",
    "persist_iocs",
    "remove_iocs",
    "fetch_iocs",
    "ioc_exists",
    "merge_directional_edges",
    "query_label_neighbors",
    "query_node_by_uuid",
    "query_reference_nodes",
    "query_temporal_events",
]
