import argparse
import random
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple
import os
import time
import re

import dgl
import networkx as nx
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from dgl.nn.pytorch.conv import SAGEConv
from neo4j.exceptions import Neo4jError

from utils.neo4j_util import create_neo4j_driver
from utils.embedding_util import normalize_label, extract_dst_port, file_masks, preprocess_node_features

import config
import models

# ---------------------------------------------------------------------------
# Constants shared with the notebook implementation for consistent features.
# ---------------------------------------------------------------------------


cli_args = config.get_runtime_required_args()
if "optc" in cli_args.dataset:
    include_edge_type = config.INCLUDE_EDGE_TYPE_OPTC
    rel2vec = config.REL2ID_OPTC
else:
    include_edge_type = config.INCLUDE_EDGE_TYPE
    rel2vec = config.REL2ID

# REL2VEC = config.REL2ID
NODETYPE2ID = config.NODETYPE2ID
DEFAULT_MAX_PAIRS_PER_NODE = config.DEFAULT_MAX_PAIRS_PER_NODE
# TODO: 加一个硬neo4j suffix的限制，防止不加后缀瞎写库
# 后面成熟了再去掉
if cli_args.db_suffix is None or len(cli_args.db_suffix.strip()) == 0:
    raise RuntimeError("Neo4j database suffix (--db-suffix) is required to avoid accidental data overwrite.")

# ---------------------------------------------------------------------------
# Graph utilities
# ---------------------------------------------------------------------------
def list_graph_paths(graph_dir: str) -> List[Path]:
    """Collect graph_* files under graph_dir."""

    root = Path(graph_dir)
    if not root.exists():
        raise FileNotFoundError(f"Graph directory '{graph_dir}' does not exist")
    files = sorted(p for p in root.iterdir() if p.is_file() and p.name.startswith("graph_"))
    if not files:
        raise FileNotFoundError(f"No graph files were found under '{graph_dir}'")
    return files


# def build_similarity_pairs(
#     G_nx: nx.MultiDiGraph,
#     max_pairs_per_node: int = DEFAULT_MAX_PAIRS_PER_NODE,
#     seed: Optional[int] = None,
# ) -> List[Tuple[int, int]]:
#     """Reproduce the positive-pair heuristics from the notebook for parity."""

#     rng = random.Random(seed)
#     groups: Dict[str, List[int]] = defaultdict(list)
#     for node_id, data in G_nx.nodes(data=True):
#         node_type = data.get("node_type", "").lower()
#         label = _normalize_label(data.get("label"))
#         if node_type == "subject":
#             if label and label.lower() != "none none":
#                 groups[f"subject::{label}"].append(node_id)
#         elif node_type in ("netflow", "netfolw"):
#             dst_port = _extract_dst_port(label)
#             if dst_port:
#                 groups[f"netflow::{dst_port}"].append(node_id)
#         elif node_type == "file":
#             if label and label.lower() != "none":
#                 dir_mask, base_mask = _file_masks(label)
#                 if dir_mask:
#                     groups[f"file_dir::{dir_mask}"].append(node_id)
#                 if base_mask:
#                     groups[f"file_base::{base_mask}"].append(node_id)

#     pair_set: set[Tuple[int, int]] = set()
#     for members in groups.values():
#         uniq = list(dict.fromkeys(members))
#         if len(uniq) < 2:
#             continue
#         rng.shuffle(uniq)
#         for idx, anchor in enumerate(uniq):
#             candidates = uniq[:idx] + uniq[idx + 1 :]
#             if not candidates:
#                 continue
#             rng.shuffle(candidates)
#             limit = min(max_pairs_per_node, len(candidates))
#             for partner in candidates[:limit]:
#                 if anchor != partner:
#                     pair_set.add(tuple(sorted((anchor, partner))))
#     return list(pair_set)


def load_graph(
    graph_path: Path,
    *,
    use_time_feat: bool,
    use_w2v: bool,
    use_out_feat: bool,
    use_in_feat: bool,
    use_out_stat: bool,
    use_in_stat: bool,
    use_laplacian_pe: bool,
    k_pe: int,
    use_stat_feat: bool
) -> Dict:
    """Load torch graph file and build a DGL graph plus metadata."""

    G_raw = torch.load(graph_path, weights_only=False)
    mapping = {node: idx for idx, node in enumerate(G_raw.nodes())}
    G_nx = nx.relabel_nodes(G_raw, mapping, copy=True)

    node_features = preprocess_node_features(
        G_nx,
        use_time_feat=use_time_feat,
        use_w2v=use_w2v,
        use_out_feat=use_out_feat,
        use_in_feat=use_in_feat,
        use_out_stat=use_out_stat,
        use_in_stat=use_in_stat,
        use_laplacian_pe=use_laplacian_pe,
        k_pe=k_pe,
        use_stat_feat=use_stat_feat,
    )
    labels = torch.tensor(
        [NODETYPE2ID.get(data.get("node_type", "").lower(), -1) for _, data in G_nx.nodes(data=True)],
        dtype=torch.long,
    )

    G_dgl = dgl.from_networkx(G_nx)
    G_dgl.ndata["feat"] = node_features
    G_dgl.ndata["node_type"] = labels

    # pos_pairs = build_similarity_pairs(G_nx)
    return {
        "graph": G_dgl,
        "networkx": G_nx,
        "pos_pairs": [],
    }


def load_graph_nx_only(graph_path: Path) -> nx.MultiDiGraph:
    """Load torch graph file and relabel nodes, returning NetworkX graph only."""
    G_raw = torch.load(graph_path, weights_only=False)
    mapping = {node: idx for idx, node in enumerate(G_raw.nodes())}
    return nx.relabel_nodes(G_raw, mapping, copy=True)


# ---------------------------------------------------------------------------
# Neo4j helpers
# ---------------------------------------------------------------------------
def create_indices(driver, database: str):
    """Create indices on Node labels to speed up lookups."""
    print(f"Ensuring indices exist for database '{database}'...")
    with driver.session(database=database) as session:
        # Composite index for exact node identification (crucial for linking edges)
        session.run("CREATE INDEX node_ident_idx IF NOT EXISTS FOR (n:Node) ON (n.graph_name, n.id)")
        # Index on uuid if needed for other lookups
        session.run("CREATE INDEX node_uuid_idx IF NOT EXISTS FOR (n:Node) ON (n.node_uuid)")


def _serialise_sequence(value: Optional[Sequence]) -> List[float]:
    if value is None:
        return []
    if isinstance(value, torch.Tensor):
        return value.detach().cpu().tolist()
    if isinstance(value, np.ndarray):
        return value.astype(float).tolist()
    if isinstance(value, (list, tuple)):
        return [float(v) for v in value]
    return [float(value)]


def load_cached_embeddings(cache_dir: Path, graph_name: str) -> Dict[str, List[float]]:
    cache_path = cache_dir / f"{graph_name}.pt"
    if not cache_path.exists():
        raise FileNotFoundError(f"Embedding cache not found: {cache_path}")
    payload = torch.load(cache_path, weights_only=False)
    nodes = payload.get("nodes", [])
    cache_map: Dict[str, List[float]] = {}
    for node in nodes:
        node_uuid = node.get("node_uuid")
        if not node_uuid:
            continue
        cache_map[str(node_uuid)] = node.get("embedding", [])
    return cache_map


def build_embeddings_from_cache(G_nx: nx.MultiDiGraph, cache_map: Dict[str, List[float]]) -> torch.Tensor:
    embeddings = []
    for node_id, data in G_nx.nodes(data=True):
        node_uuid = data.get("node_uuid") or str(node_id)
        cached = cache_map.get(str(node_uuid))
        if cached is None or len(cached) == 0:
            raise KeyError(f"Missing embedding for node_uuid={node_uuid}")
        embeddings.append(cached)
    return torch.tensor(embeddings, dtype=torch.float32)


def build_node_payload(G_nx: nx.MultiDiGraph, embeddings: torch.Tensor, graph_name: str) -> List[Dict]:
    nodes_payload = []
    emb_cpu = embeddings.detach().cpu()
    for idx, (node_id, data) in enumerate(G_nx.nodes(data=True)):
        nodes_payload.append(
            {
                "id": str(node_id),
                "graph_name": graph_name,
                "node_uuid": data.get("node_uuid"),
                "node_type": data.get("node_type"),
                "label": data.get("label"),
                "out_feature": _serialise_sequence(data.get("out_feature")),
                "in_feature": _serialise_sequence(data.get("in_feature")),
                "time_feature": _serialise_sequence(data.get("time_feature")),
                "w2v_feature": _serialise_sequence(data.get("w2v_feature")),
                "embedding": emb_cpu[idx].tolist(),
            }
        )
    return nodes_payload


def build_edge_payload(G_nx: nx.MultiDiGraph, graph_name: str) -> List[Dict]:
    edges_payload = []
    for idx, (src, dst, data) in enumerate(G_nx.edges(data=True)):
        event_uuid = data.get("event_uuid")
        fallback_key = f"{src}->{dst}::{data.get('label', 'unknown')}::{data.get('time', idx)}::{idx}"
        edges_payload.append(
            {
                "src": str(src),
                "dst": str(dst),
                "graph_name": graph_name,
                "label": data.get("label"),
                "time": data.get("time"),
                "event_uuid": data.get("event_uuid"),
                "edge_key": event_uuid or fallback_key,
            }
        )
    return edges_payload


def chunked(iterable: Sequence[Dict], size: int) -> Iterable[List[Dict]]:
    for idx in range(0, len(iterable), size):
        yield list(iterable[idx : idx + size])


def database_has_nodes(driver, database: str) -> bool:
    with driver.session(database=database) as session:
        record = session.run("MATCH (n:Node) RETURN n LIMIT 1").single()
        return record is not None


def create_indices(driver, database: str):
    """Create indices on Node labels to speed up lookups."""
    print(f"Ensuring indices exist for database '{database}'...")
    with driver.session(database=database) as session:
        # Composite index for exact node identification (crucial for linking edges)
        session.run("CREATE INDEX node_ident_idx IF NOT EXISTS FOR (n:Node) ON (n.graph_name, n.id)")
        # Index on uuid if needed for other lookups
        session.run("CREATE INDEX node_uuid_idx IF NOT EXISTS FOR (n:Node) ON (n.node_uuid)")


def insert_nodes(driver, database: str, nodes_data: List[Dict], batch_size: int = 2000):
    query = """
        UNWIND $batch AS node
        CREATE (n:Node {
            id: node.id,
            graph_name: node.graph_name,
            node_uuid: node.node_uuid,
            node_type: node.node_type,
            label: node.label,
            out_feature: node.out_feature,
            in_feature: node.in_feature,
            time_feature: node.time_feature,
            w2v_feature: node.w2v_feature,
            embedding: node.embedding
        })
    """
    if not nodes_data:
        return

    def _write(tx, batch):
        tx.run(query, batch=batch)

    with driver.session(database=database) as session:
        for batch in chunked(nodes_data, batch_size):
            session.execute_write(_write, batch)


def upsert_nodes(driver, database: str, nodes_data: List[Dict], batch_size: int = 2000):
    query = """
        UNWIND $batch AS node
        MERGE (n:Node {id: node.id, graph_name: node.graph_name})
        ON CREATE SET
            n.node_uuid = node.node_uuid,
            n.node_type = node.node_type,
            n.label = node.label,
            n.out_feature = node.out_feature,
            n.in_feature = node.in_feature,
            n.time_feature = node.time_feature,
            n.w2v_feature = node.w2v_feature,
            n.embedding = node.embedding
        ON MATCH SET
            n.node_uuid = coalesce(node.node_uuid, n.node_uuid),
            n.node_type = coalesce(node.node_type, n.node_type),
            n.label = coalesce(node.label, n.label),
            n.out_feature = CASE WHEN size(node.out_feature) > 0 THEN node.out_feature ELSE n.out_feature END,
            n.in_feature = CASE WHEN size(node.in_feature) > 0 THEN node.in_feature ELSE n.in_feature END,
            n.time_feature = CASE WHEN size(node.time_feature) > 0 THEN node.time_feature ELSE n.time_feature END,
            n.w2v_feature = CASE WHEN size(node.w2v_feature) > 0 THEN node.w2v_feature ELSE n.w2v_feature END,
            n.embedding = node.embedding
    """
    if not nodes_data:
        return

    def _write(tx, batch):
        tx.run(query, batch=batch)

    with driver.session(database=database) as session:
        for batch in chunked(nodes_data, batch_size):
            session.execute_write(_write, batch)


def update_existing_nodes(driver, database: str, nodes_data: List[Dict], batch_size: int = 2000):
    query = """
        UNWIND $batch AS node
        MATCH (n:Node {id: node.id, graph_name: node.graph_name})
        SET n.node_uuid = coalesce(node.node_uuid, n.node_uuid),
            n.node_type = coalesce(node.node_type, n.node_type),
            n.label = coalesce(node.label, n.label),
            n.out_feature = CASE WHEN size(node.out_feature) > 0 THEN node.out_feature ELSE n.out_feature END,
            n.in_feature = CASE WHEN size(node.in_feature) > 0 THEN node.in_feature ELSE n.in_feature END,
            n.time_feature = CASE WHEN size(node.time_feature) > 0 THEN node.time_feature ELSE n.time_feature END,
            n.w2v_feature = CASE WHEN size(node.w2v_feature) > 0 THEN node.w2v_feature ELSE n.w2v_feature END,
            n.embedding = node.embedding
    """
    if not nodes_data:
        return

    def _write(tx, batch):
        tx.run(query, batch=batch)

    with driver.session(database=database) as session:
        for batch in chunked(nodes_data, batch_size):
            session.execute_write(_write, batch)


def insert_edges(driver, database: str, edges_data: List[Dict], batch_size: int = 5000, merge: bool = False):
    if merge:
        query = """
            UNWIND $batch AS edge
            MATCH (src:Node {id: edge.src, graph_name: edge.graph_name})
            MATCH (dst:Node {id: edge.dst, graph_name: edge.graph_name})
            MERGE (src)-[r:EDGE {edge_key: edge.edge_key, graph_name: edge.graph_name}]->(dst)
            SET r.label = edge.label,
                r.time = edge.time,
                r.event_uuid = edge.event_uuid
        """
    else:
        query = """
            UNWIND $batch AS edge
            MATCH (src:Node {id: edge.src, graph_name: edge.graph_name})
            MATCH (dst:Node {id: edge.dst, graph_name: edge.graph_name})
            CREATE (src)-[r:EDGE {edge_key: edge.edge_key, graph_name: edge.graph_name}]->(dst)
            SET r.label = edge.label,
                r.time = edge.time,
                r.event_uuid = edge.event_uuid
        """
    if not edges_data:
        return

    def _write(tx, batch):
        tx.run(query, batch=batch)

    with driver.session(database=database) as session:
        for batch in chunked(edges_data, batch_size):
            session.execute_write(_write, batch)


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------
def run_pipeline(
    dataset: str,
    model_name: str,
    graph_dir: str,
    model_path: str,
    # env_file: str,
    use_time_feat: bool,
    use_w2v: bool,
    use_out_feat: bool,
    use_in_feat: bool,
    use_out_stat: bool,
    use_in_stat: bool,
    use_stat_feat: bool,
    use_laplacian_pe: bool,
    node_batch_size: int,
    edge_batch_size: int,
    k_pe: int,
    hidden_dim: int,
    embedding_dim: int,
    num_layers: int,
    num_heads: int,
    neo4j_database_suffix: str = "",
):
    graph_paths = list_graph_paths(graph_dir)
    print(f"Found {len(graph_paths)} graph file(s) under {graph_dir}.")

    driver, database_name = create_neo4j_driver(config.NEO4J_DEFAULT_CONFIG, dataset_name=dataset, allow_create=True, db_suffix=neo4j_database_suffix)

    try:
        has_existing_data = database_has_nodes(driver, database_name)
    except Neo4jError as exc:
        driver.close()
        raise RuntimeError(f"Failed to probe Neo4j database '{database_name}': {exc}") from exc
    
    print("Ensuring neo4j database indices are existed...")
    create_indices(driver, database_name)

    print(f"Neo4j database '{database_name}' contains existing data: {has_existing_data}")

    create_indices(driver, database_name)

    print("Embedding source -> local cache")

    feature_config = {
        "use_time_feat": use_time_feat,
        "use_w2v": use_w2v,
        "use_out_feat": use_out_feat,
        "use_in_feat": use_in_feat,
        "use_out_stat": use_out_stat,
        "use_in_stat": use_in_stat,
        "use_stat_feat": use_stat_feat,
        "use_laplacian_pe": use_laplacian_pe,
        "k_pe": k_pe,
    }
    cache_dir = Path(config.get_embedding_cache_path(cli_args))
    if not cache_dir.exists():
        driver.close()
        raise FileNotFoundError(f"Embedding cache directory not found: {cache_dir}")
    print(f"Using cached embeddings from {cache_dir}")

    for idx, graph_path in enumerate(graph_paths, start=1):
        print(f"[{idx}/{len(graph_paths)}] Processing {graph_path.name}")
        G_nx = load_graph_nx_only(graph_path)
        cache_map = load_cached_embeddings(cache_dir, graph_path.name)
        embeddings = build_embeddings_from_cache(G_nx, cache_map)

        graph_name = graph_path.name
        nodes_data = build_node_payload(G_nx, embeddings, graph_name)
        edges_data: List[Dict] = []
        if not has_existing_data:
            edges_data = build_edge_payload(G_nx, graph_name)

        if has_existing_data:
            print("Updating existing nodes in Neo4j (edges remain unchanged)...")
            update_existing_nodes(driver, database_name, nodes_data, batch_size=node_batch_size)
        else:
            print("Inserting new nodes/edges into Neo4j...")
            insert_nodes(driver, database_name, nodes_data, batch_size=node_batch_size)
            insert_edges(driver, database_name, edges_data, batch_size=edge_batch_size, merge=False)

        del embeddings

    driver.close()
    print("Embedding synchronization to Neo4j completed (cache-based).")


if __name__ == "__main__":
    
    node_batch_size = cli_args.node_batch_size
    if cli_args.batch_size is not None:
        node_batch_size = cli_args.batch_size

    run_pipeline(
        dataset=cli_args.dataset,
        model_name=cli_args.model_name,
        graph_dir=config.get_graph_path(cli_args),
        model_path=config.get_contrast_model_path(cli_args),
        use_time_feat=cli_args.use_time_feat,
        use_w2v=cli_args.use_w2v,
        use_out_feat=cli_args.use_out_feat,
        use_in_feat=cli_args.use_in_feat,
        use_out_stat=cli_args.use_out_stat,
        use_in_stat=cli_args.use_in_stat,
        use_stat_feat=cli_args.use_stat_feat,
        use_laplacian_pe=cli_args.use_laplacian_pe,
        node_batch_size=node_batch_size,
        edge_batch_size=cli_args.edge_batch_size,
        k_pe=cli_args.k_pe,
        hidden_dim=cli_args.hidden_dim,
        embedding_dim=cli_args.embedding_dim,
        num_layers=cli_args.num_layers,
        num_heads=cli_args.num_heads,
        neo4j_database_suffix=cli_args.db_suffix,   # 用来临时增加neo4j库名**后缀**, 区分不同版本库, 不要再直接瞎jb改了好吗？
        # 做个表格, suffix=多少, 代码是什么样子的, 效果怎么样, 人脑是记不住的！
    )
