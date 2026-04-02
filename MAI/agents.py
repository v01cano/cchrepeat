"""
Three-phase multi-agent investigation pipeline for subject alerts.

Stage 1 triages alerts via Analyst, Stage 2 expands IOCs via Investigator,
and Stage 3 lets Leader synthesize kill-chain narratives. Prompts reside in
prompt.py.
"""

from __future__ import annotations

import json
import logging
import os
import time
import uuid
from collections import Counter, deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, Future, as_completed, wait
from dataclasses import asdict, dataclass
from pathlib import Path
import threading
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage
from neo4j import GraphDatabase

from prompt import (
    ANALYST_SYSTEM_PROMPT,
    ANALYST_TASK_PROMPT,
    INVESTIGATOR_SYSTEM_PROMPT,
    INVESTIGATOR_TASK_PROMPT,
    LEADER_FINAL_DECISION_PROMPT,
    LEADER_SYSTEM_PROMPT,
    REPORTER_SYSTEM_PROMPT,
    REPORTER_TASK_PROMPT,
)
from util import (
    FaissNodeSearcher,
    NODE_METADATA_QUERY,
    fetch_iocs,
    ioc_exists,
    load_env_file,
    load_subject_alert_rows,
    persist_iocs,
    remove_iocs,
    query_label_neighbors,
    query_node_by_uuid,
    query_reference_nodes,
    query_temporal_events,
)


logger = logging.getLogger(__name__)


# ------------------------------------------------------------------------------
# Generic helpers
# ------------------------------------------------------------------------------
def ensure_list(value: Any) -> List[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value if item]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def ensure_json_dict(content: str) -> Dict[str, Any]:
    # Strip markdown code blocks if present
    text = content.strip()
    if text.startswith("```"):
        # Remove opening fence (```json or ```JSON or just ```)
        lines = text.split("\n", 1)
        if len(lines) > 1:
            text = lines[1]
        # Remove closing fence
        if text.rstrip().endswith("```"):
            text = text.rstrip()[:-3].rstrip()
    
    try:
        parsed = json.loads(text)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        logger.warning("Failed to parse JSON content:\n%s", content)
    return {}


def parse_predicted_class(predicted: str) -> Tuple[Optional[str], Optional[str]]:
    text = (predicted or "").strip()
    if "::" in text:
        node_type, label = text.split("::", 1)
        return node_type.strip() or None, label.strip() or None
    if text:
        return None, text
    return None, None


def format_alert_json(alert: "AlertRecord") -> str:
    """Format alert as compact JSON string."""
    return json.dumps({
        "graph_name": alert.graph_name,
        "node_uuid": alert.node_uuid,
        "node_type": alert.node_type,
        "label": alert.label,
        "predicted_class": alert.predicted_class
    }, ensure_ascii=False, indent=2)


# ------------------------------------------------------------------------------
# Data containers
# ------------------------------------------------------------------------------

@dataclass
class AlertRecord:
    graph_name: str
    node_uuid: str
    node_type: str
    label: str
    predicted_class: str
    result: str
    pretriage_label: str = "REVIEW_NEEDED"

    @classmethod
    def from_row(cls, row: Dict[str, str]) -> "AlertRecord":
        return cls(
            graph_name=row.get("graph_name", "").strip(),
            node_uuid=row.get("node_uuid", "").strip(),
            node_type=row.get("node_type", "").strip(),
            label=row.get("label", "").strip(),
            predicted_class=row.get("predicted_class", "").strip(),
            result=row.get("result", "").strip(),
            pretriage_label=row.get("pretriage_label", "REVIEW_NEEDED").strip() or "REVIEW_NEEDED",
        )

    def to_dict(self) -> Dict[str, str]:
        return asdict(self)

    def to_prompt_dict(self, include_result: bool = True) -> Dict[str, str]:
        data = self.to_dict()
        if not include_result and "result" in data:
            data.pop("result")
        return data

    @property
    def cache_key(self) -> str:
        return f"{self.label.lower()}::{self.predicted_class.lower()}".strip()


@dataclass
class IOCRecord:
    graph_name: str
    node_uuid: str
    node_type: str
    label: str
    confidence: Optional[float] = None
    source: str = "leader"
    event: Optional[str] = None
    reason: Optional[str] = None
    related_ioc_uuid: Optional[str] = None
    related_ioc_label: Optional[str] = None


@dataclass
class AnalystResult:
    alert: AlertRecord
    report: Dict[str, Any]
    stored_ioc: Optional[IOCRecord]
    transcript: Dict[str, Any]
    source: str = "alert"


@dataclass
class InvestigationResult:
    ioc: IOCRecord
    story: Dict[str, Any]
    transcript: Dict[str, Any]
    new_clues: List[Dict[str, Any]]


@dataclass
class LeaderReport:
    graph_name: str
    assessment: Dict[str, Any]
    transcript: Dict[str, Any]


# ------------------------------------------------------------------------------
# Neo4j helpers
# ------------------------------------------------------------------------------


class Neo4jRepository:
    """Thin wrapper around the Neo4j driver with helper formatters."""

    def __init__(
        self,
        uri: Optional[str] = None,
        user: Optional[str] = None,
        password: Optional[str] = None,
        database: Optional[str] = None,
        benign_graphs: Optional[List[str]] = None,
    ) -> None:
        load_env_file()
        self.uri = uri or os.getenv("NEO4J_URI")
        self.user = user or os.getenv("NEO4J_USER")
        self.password = password or os.getenv("NEO4J_PASSWORD")
        self.database = database or os.getenv("NEO4J_DATABASE")
        self.benign_graphs = benign_graphs or []
        self._driver = None
        if GraphDatabase and self.uri and self.user and self.password:
            self._driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))

    @property
    def available(self) -> bool:
        return self._driver is not None

    def close(self) -> None:
        if self._driver:
            self._driver.close()

    def _run(self, query: str, **params: Any) -> List[Dict[str, Any]]:
        if not self._driver:
            return []
        logger.info("Neo4j query:\n%s", query.strip())
        logger.info("Neo4j params: %s", params)
        with self._driver.session(database=self.database) as session:
            result = session.run(query, **params)
            records = [record.data() for record in result]
            logger.info("Neo4j returned %d row(s)", len(records))
            return records

    def get_node_snapshot(self, node_uuid: str, graph_name: Optional[str] = None):
        if not self.available:
            return "Neo4j driver not configured.", [{"name": "node_snapshot", "query": "", "rows": []}]
        summary, queries = query_node_by_uuid(self._run, node_uuid, graph_name=graph_name)
        return summary, queries

    def get_node_metadata(self, node_uuid: str, graph_name: Optional[str] = None) -> Optional[Dict[str, Any]]:
        if not self.available:
            return None
        records = self._run(NODE_METADATA_QUERY, node_uuid=node_uuid, graph_name=graph_name)
        if not records:
            return None
        return records[0]

    def get_label_neighbors(self, label: Optional[str], limit: int = 3):
        if not self.available:
            return "Neo4j driver not configured.", [{"name": "label_neighbors", "query": "", "rows": []}]
        return query_label_neighbors(self._run, label, self.benign_graphs, limit=limit)

    def get_reference_nodes(self, label: Optional[str], node_type: Optional[str], limit: int = 3):
        if not self.available:
            return "Neo4j driver not configured.", [{"name": "reference_nodes", "query": "", "rows": []}]
        return query_reference_nodes(self._run, label, node_type, self.benign_graphs, limit=limit)

    def get_temporal_events(self, node_uuid: str, graph_name: Optional[str] = None, limit: int = 50):
        if not self.available:
            return "Neo4j driver not configured.", [{"name": "temporal_events", "query": "", "rows": []}]
        return query_temporal_events(self._run, node_uuid, graph_name=graph_name, limit=limit)

    def build_false_positive_packet(
        self,
        alert: AlertRecord,
        faiss_summary: str,
    ) -> Dict[str, str]:
        predicted_node_type, predicted_label = parse_predicted_class(alert.predicted_class)
        node_snapshot, node_queries = self.get_node_snapshot(alert.node_uuid, graph_name=alert.graph_name)
        label_snapshot, label_queries = self.get_label_neighbors(alert.label, limit=3)
        
        # Build enhanced FAISS summary with most similar node's behavior
        enhanced_faiss_summary = faiss_summary
        
        query_details = self._format_query_details(node_queries + label_queries)
        return {
            "node_snapshot": node_snapshot,
            "label_neighbors": label_snapshot,
            "faiss_summary": enhanced_faiss_summary,
            "query_details": query_details,
        }

    def build_narrative_packet(self, ioc: IOCRecord) -> Dict[str, str]:
        node_snapshot, node_queries = self.get_node_snapshot(ioc.node_uuid, graph_name=ioc.graph_name)
        temporal_events, temporal_queries = self.get_temporal_events(ioc.node_uuid, graph_name=ioc.graph_name, limit=80)
        query_details = self._format_query_details(node_queries + temporal_queries)
        return {
            "node_snapshot": node_snapshot,
            "temporal_events": temporal_events,
            "query_details": query_details,
        }
    
    def get_neighbor_node_details(self, node_uuid: str, graph_name: Optional[str] = None) -> str:
        """Get detailed information about neighbor nodes for clue discovery."""
        if not self.available:
            return "Neo4j driver not configured."
        
        query = """
        MATCH (n {node_uuid: $node_uuid})-[r]-(m)
        WHERE $graph_name IS NULL OR n.graph_name = $graph_name
        RETURN DISTINCT
            m.node_uuid AS neighbor_uuid,
            m.label AS neighbor_label,
            m.node_type AS neighbor_type,
            m.graph_name AS graph_name
        LIMIT 50
        """
        
        try:
            records = self._run(query, node_uuid=node_uuid, graph_name=graph_name)
            if not records:
                return "No neighbor nodes found."
            
            lines = ["Available neighbor nodes for investigation:"]
            for record in records:
                lines.append(
                    f"- node_uuid: {record.get('neighbor_uuid')}, "
                    f"label: {record.get('neighbor_label')}, "
                    f"type: {record.get('neighbor_type')}"
                )
            return "\n".join(lines)
        except Exception as exc:
            logger.warning("Failed to get neighbor details: %s", exc)
            return f"Failed to retrieve neighbor details: {exc}"

    def build_false_negative_packet(
        self,
        node_uuid: str,
        predicted_label: Optional[str],
        predicted_node_type: Optional[str],
        faiss_summary: str,
        graph_name: Optional[str] = None,
    ) -> Dict[str, str]:
        node_snapshot, node_queries = self.get_node_snapshot(node_uuid, graph_name=graph_name)
        reference_snapshot, reference_queries = self.get_reference_nodes(predicted_label, predicted_node_type)
        temporal_events, temporal_queries = self.get_temporal_events(node_uuid, graph_name=graph_name, limit=80)
        query_details = self._format_query_details(node_queries + reference_queries + temporal_queries)
        return {
            "node_snapshot": node_snapshot,
            "reference_snapshot": reference_snapshot,
            "temporal_events": temporal_events,
            "faiss_summary": faiss_summary,
            "query_details": query_details,
        }

    @staticmethod
    def _format_query_details(entries: Sequence[Dict[str, Any]]) -> str:
        if not entries:
            return "No Neo4j queries executed."
        lines: List[str] = []
        for entry in entries:
            rows = entry.get("rows", [])
            preview = json.dumps(rows[:3], ensure_ascii=False)
            query_name = entry.get("name") or "query"
            query_text = entry.get("query", "").strip()
            lines.append(
                f"Query: {query_name}\n"
                f"{query_text}\n"
                f"Rows preview ({min(3, len(rows))}): {preview}\n"
            )
        return "\n".join(lines)


# ------------------------------------------------------------------------------
# Persistence helpers
# ------------------------------------------------------------------------------


class IOCRecorder:
    """Persist confirmed IOCs to PostgreSQL."""

    def __init__(self, table_name: str = "IOCs") -> None:
        self.table_name = table_name

    def append(self, iocs: Sequence[IOCRecord]) -> str:
        payload = [
            {
                "graph_name": ioc.graph_name,
                "node_uuid": ioc.node_uuid,
                "node_type": ioc.node_type,
                "label": ioc.label,
                "event": ioc.event,
                "reason": ioc.reason,
                "related_ioc_uuid": ioc.related_ioc_uuid,
                "related_ioc_label": ioc.related_ioc_label,
            }
            for ioc in iocs
            if ioc.node_uuid
        ]
        inserted = persist_iocs(payload, table_name=self.table_name)
        if inserted:
            logger.info("Persisted %s IOC rows into %s.", inserted, self.table_name)
            return f"postgresql::{self.table_name}::{inserted}"
        return ""

    def remove(self, iocs: Sequence[IOCRecord]) -> str:
        targets = [
            {
                "graph_name": ioc.graph_name,
                "node_uuid": ioc.node_uuid,
            }
            for ioc in iocs
            if ioc.node_uuid
        ]
        removed = remove_iocs(targets, table_name=self.table_name)
        if removed:
            logger.info("Removed %s IOC rows from %s.", removed, self.table_name)
            return f"postgresql::{self.table_name}::-{removed}"
        return ""

    def fetch_all(self, graph_name: Optional[str] = None) -> List[IOCRecord]:
        rows = fetch_iocs(table_name=self.table_name, graph_name=graph_name)
        records: List[IOCRecord] = []
        for row in rows:
            records.append(
                IOCRecord(
                    graph_name=row.get("graph_name", ""),
                    node_uuid=row.get("node_uuid", ""),
                    node_type=row.get("node_type", ""),
                    label=row.get("label", ""),
                    event=row.get("event"),
                    reason=row.get("reason"),
                    related_ioc_uuid=row.get("related_ioc_uuid"),
                    related_ioc_label=row.get("related_ioc_label"),
                )
            )
        return records

    def exists(self, graph_name: str, node_uuid: str) -> bool:
        return ioc_exists(graph_name, node_uuid, table_name=self.table_name)


# ------------------------------------------------------------------------------
# Agent node implementations
# ------------------------------------------------------------------------------


class BaseLLMAgent:
    def __init__(
        self,
        llm: BaseChatModel,
        max_retries: int = 3,
        retry_backoff: float = 2.0,
    ) -> None:
        self.llm = llm
        self._max_retries = max(1, max_retries)
        self._retry_backoff = max(0.5, retry_backoff)

    def _invoke(self, system_prompt: str, user_prompt: str) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        agent_name = self.__class__.__name__
        llm_id = str(uuid.uuid4())[:8]  # 生成8位唯一标识符
        logger.info("LLM call by %s [ID: %s]", agent_name, llm_id)
        logger.info("LLM request (%s) [ID: %s] - System Prompt:\n%s", agent_name, llm_id, system_prompt)
        logger.info("LLM request (%s) [ID: %s] - User Prompt:\n%s", agent_name, llm_id, user_prompt)
        prompt_messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
        last_error: Optional[Exception] = None
        for attempt in range(1, self._max_retries + 1):
            try:
                response = self.llm.invoke(prompt_messages)
                content = response.content if hasattr(response, "content") else str(response)
                logger.info("LLM response (%s) [ID: %s]:\n%s", agent_name, llm_id, content)
                transcript = self._build_transcript(agent_name, system_prompt, user_prompt, content)
                return ensure_json_dict(content), transcript
            except Exception as exc:  # noqa: BLE001
                last_error = exc
                logger.warning(
                    "LLM invocation failed for %s [ID: %s] (attempt %s/%s): %s",
                    agent_name,
                    llm_id,
                    attempt,
                    self._max_retries,
                    exc,
                )
                if attempt >= self._max_retries:
                    break
                wait_time = self._retry_backoff * attempt
                time.sleep(wait_time)
        error_msg = f"ERROR: {last_error}" if last_error else "ERROR: unknown LLM failure"
        if last_error:
            logger.error(
                "LLM invocation aborted for %s [ID: %s] after %s attempts: %s",
                agent_name,
                llm_id,
                self._max_retries,
                last_error,
            )
        transcript = self._build_transcript(agent_name, system_prompt, user_prompt, error_msg)
        return {}, transcript

    @staticmethod
    def _build_transcript(agent_name: str, system_prompt: str, user_prompt: str, response_text: str) -> Dict[str, Any]:
        return {
            "agent": agent_name,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "response": response_text,
        }


class LeaderNode(BaseLLMAgent):
    '''Leader synthesizes IOC timelines into graph-level stories.'''

    KILL_CHAIN = [
        'Reconnaissance',
        'Weaponization',
        'Delivery',
        'Exploitation',
        'Installation',
        'Command & Control',
        'Actions on Objectives',
    ]

    def __init__(self, llm: BaseChatModel, recorder: IOCRecorder) -> None:
        super().__init__(llm)
        self.recorder = recorder

    def _build_experience_hints(self, graph_name: str, iocs: Sequence[IOCRecord]) -> str:
        lines: List[str] = []
        label_counter = Counter(ioc.label for ioc in iocs if ioc.label)
        duplicate_labels = [f"{label} (x{count})" for label, count in label_counter.items() if count > 1]
        if duplicate_labels:
            lines.append(
                "Repeated IOC labels detected (possible detection false positives): "
                + ", ".join(duplicate_labels)
            )
        else:
            lines.append("No repeated IOC labels observed; still validate recurring benign-looking artifacts.")

        tmp_nodes = [ioc.label for ioc in iocs if ioc.label and "/tmp" in ioc.label]
        if tmp_nodes:
            lines.append("Untrusted /tmp executions: " + ", ".join(tmp_nodes) + " -> treat as high-risk payload staging.")
        else:
            lines.append("No /tmp executions spotted; absence reduces but does not eliminate disk staging risk.")

        combined_text = [
            " ".join(filter(None, (ioc.event, ioc.reason)))
            for ioc in iocs
        ]
        scan_terms = any("scan" in text.lower() for text in combined_text)
        if scan_terms:
            lines.append("Port/host scanning already present; verify whether it enabled lateral movement.")
        else:
            lines.append("No explicit port scanning observed; attacker may still attempt lateral movement later.")

        missing_context = sum(1 for ioc in iocs if not ioc.reason and not ioc.event)
        if missing_context >= max(1, len(iocs) // 2):
            lines.append(
                f"Most IOCs ({missing_context}/{len(iocs)}) lack strong malicious context; "
                "consider whether this graph is largely benign."
            )
        else:
            lines.append(
                f"{len(iocs) - missing_context}/{len(iocs)} IOCs include solid evidence; "
                "still confirm relationships carefully."
            )
        return "\n".join(f"- {entry}" for entry in lines if entry)

    def synthesize_graph(self, graph_name: str, iocs: Sequence[IOCRecord]) -> LeaderReport:
        payload = [
            {
                'node_uuid': ioc.node_uuid,
                'label': ioc.label,
                'node_type': ioc.node_type,
                'event': ioc.event,
                'reason': ioc.reason,
                'related_ioc_uuid': ioc.related_ioc_uuid,
                'related_ioc_label': ioc.related_ioc_label,
            }
            for ioc in iocs
        ]
        user_prompt = LEADER_FINAL_DECISION_PROMPT.format(
            graph_name=graph_name,
            kill_chain=json.dumps(self.KILL_CHAIN, ensure_ascii=False, indent=2),
            ioc_table=json.dumps(payload, ensure_ascii=False, indent=2),
            leader_hints=self._build_experience_hints(graph_name, iocs),
        )
        result, transcript = self._invoke(LEADER_SYSTEM_PROMPT, user_prompt)
        return LeaderReport(graph_name=graph_name, assessment=result, transcript=transcript)


class AnalystNode(BaseLLMAgent):
    '''Analyst validates alerts/clues and persists new IOCs.'''

    def __init__(
        self,
        llm: BaseChatModel,
        neo4j_repo: Neo4jRepository,
        faiss: FaissNodeSearcher,
        recorder: IOCRecorder,
    ) -> None:
        super().__init__(llm)
        self.neo4j = neo4j_repo
        self.faiss = faiss
        self.recorder = recorder

    def analyze_alert(
        self,
        alert: AlertRecord,
        source: str = 'alert',
        extra_context: Optional[Dict[str, Any]] = None,
    ) -> AnalystResult:
        faiss_summary, similar_uuid, similar_label = self._build_enhanced_faiss_summary(alert.node_uuid, alert.graph_name)
        packet = self.neo4j.build_false_positive_packet(alert, faiss_summary)
        reference_snapshot, _ = self.neo4j.get_reference_nodes(alert.label, alert.node_type, limit=3)
        prompt_payload = alert.to_prompt_dict(include_result=False)
        if extra_context:
            prompt_payload.update(extra_context)
        user_prompt = ANALYST_TASK_PROMPT.format(
            alert_json=json.dumps(prompt_payload, ensure_ascii=False, indent=2),
            node_snapshot=packet['node_snapshot'],
            label_neighbors=packet['label_neighbors'],
            faiss_summary=packet['faiss_summary'],
            query_details=packet['query_details'] + f"\n\nReference nodes:\n{reference_snapshot}",
        )
        report, transcript = self._invoke(ANALYST_SYSTEM_PROMPT, user_prompt)
        stored_ioc: Optional[IOCRecord] = None
        if similar_uuid and 'faiss_comparison' in report:
            report['faiss_comparison']['most_similar_node'] = similar_uuid
            report['faiss_comparison']['most_similar_node_label'] = similar_label
        determination = (report.get('determination') or '').upper()
        if determination == 'ANOMALY':
            stored_ioc = IOCRecord(
                graph_name=alert.graph_name,
                node_uuid=alert.node_uuid,
                node_type=alert.node_type or ('file' if '/' in alert.label else 'subject'),
                label=alert.label,
                confidence=report.get('confidence'),
                source=f'analyst::{source}',
            )
            self.recorder.append([stored_ioc])
        return AnalystResult(alert=alert, report=report, stored_ioc=stored_ioc, transcript=transcript, source=source)

    def _build_enhanced_faiss_summary(self, node_uuid: str, graph_name: Optional[str] = None) -> Tuple[str, Optional[str], Optional[str]]:
        if not self.faiss:
            return 'FAISS disabled.', None, None
        basic_summary = self.faiss.search_by_uuid(node_uuid, graph_name=graph_name)
        most_similar_uuid = self.faiss.get_most_similar_node_uuid(node_uuid)
        if not most_similar_uuid:
            return basic_summary, None, None
        similar_snapshot, queries = self.neo4j.get_node_snapshot(most_similar_uuid)
        similar_node_label = None
        if queries and queries[0].get('rows'):
            first = queries[0]['rows'][0]
            similar_node_label = first.get('label')
        enhanced = [
            basic_summary,
            '',
            '=== Most Similar Node Behavior ===',
            similar_snapshot,
        ]
        return '\n'.join(enhanced), most_similar_uuid, similar_node_label

class InvestigatorNode(BaseLLMAgent):
    '''Investigator validates IOC behavior and surfaces new clues.'''

    def __init__(
        self,
        llm: BaseChatModel,
        neo4j_repo: Neo4jRepository,
        recorder: IOCRecorder,
    ) -> None:
        super().__init__(llm)
        self.neo4j = neo4j_repo
        self.recorder = recorder

    def investigate(
        self,
        ioc: IOCRecord,
        leader_guidance: Optional[List[str]] = None,
    ) -> InvestigationResult:
        packet = self.neo4j.build_narrative_packet(ioc)
        neighbor_details = self.neo4j.get_neighbor_node_details(ioc.node_uuid, graph_name=ioc.graph_name)
        guidance = '\n'.join(f'- {item}' for item in (leader_guidance or [])) or 'Use best judgement.'
        user_prompt = INVESTIGATOR_TASK_PROMPT.format(
            ioc_json=json.dumps(asdict(ioc), ensure_ascii=False, indent=2),
            leader_guidance=guidance,
            node_snapshot=packet['node_snapshot'],
            temporal_events=packet['temporal_events'],
            neighbor_details=neighbor_details,
        )
        story, transcript = self._invoke(INVESTIGATOR_SYSTEM_PROMPT, user_prompt)
        reason = story.get('reason')
        related_ioc_uuid = story.get('related_ioc_uuid') or ioc.related_ioc_uuid
        related_ioc_label = story.get('related_ioc_label') or ioc.related_ioc_label
        event = story.get('event')
        if reason or related_ioc_uuid or related_ioc_label or event:
            updated_ioc = IOCRecord(
                graph_name=ioc.graph_name,
                node_uuid=ioc.node_uuid,
                node_type=ioc.node_type,
                label=ioc.label,
                confidence=ioc.confidence,
                source='investigator',
                event=event or ioc.event,
                reason=reason or ioc.reason,
                related_ioc_uuid=related_ioc_uuid,
                related_ioc_label=related_ioc_label,
            )
            self.recorder.append([updated_ioc])
        new_clues = story.get('new_clues', [])
        if not isinstance(new_clues, list):
            new_clues = []
        sanitized_clues: List[Dict[str, Any]] = []
        for clue in new_clues:
            if isinstance(clue, dict):
                normalized = dict(clue)
                normalized.setdefault('graph_name', ioc.graph_name)
                sanitized_clues.append(normalized)
        return InvestigationResult(ioc=ioc, story=story, transcript=transcript, new_clues=sanitized_clues)


class ReporterNode(BaseLLMAgent):
    """Reporter generates final Markdown summaries from investigation data."""

    def compose_report(
        self,
        graph_scope: str,
        leader_reports: Sequence[Dict[str, Any]],
        ioc_catalog: Sequence[Dict[str, Any]],
        analyst_findings: Sequence[Dict[str, Any]],
        investigations: Sequence[Dict[str, Any]],
    ) -> Tuple[str, Dict[str, Any]]:
        user_prompt = REPORTER_TASK_PROMPT.format(
            graph_scope=graph_scope,
            leader_reports=json.dumps(leader_reports, ensure_ascii=False, indent=2),
            ioc_catalog=json.dumps(ioc_catalog, ensure_ascii=False, indent=2),
            analyst_findings=json.dumps(analyst_findings, ensure_ascii=False, indent=2),
            investigations=json.dumps(investigations, ensure_ascii=False, indent=2),
        )
        result, transcript = self._invoke(REPORTER_SYSTEM_PROMPT, user_prompt)
        markdown = result.get("markdown", "")
        return markdown, transcript


class AttackDetectionGraph:
    '''High-level orchestrator for the three-stage investigation pipeline.'''

    def __init__(
        self,
        llm: BaseChatModel,
        csv_path: str = 'result/graph_detection_anomaly.csv',
        output_dir: str = 'result',
        neo4j_repo: Optional[Neo4jRepository] = None,
        source: str = 'auto',
        embedding_path: Optional[str] = None,
        dataset: Optional[str] = None,
    ) -> None:
        load_env_file()
        self.llm = llm
        alerts, csv_summary = load_subject_alerts(csv_path, source=source)
        self.alerts = alerts
        self.csv_summary = csv_summary
        output_root = Path(output_dir)
        output_root.mkdir(parents=True, exist_ok=True)
        self.output_dir = output_root
        self.recorder = IOCRecorder()

        # Get benign reference graphs for the dataset
        from util import BENIGN_REFERENCE_GRAPH_MAP
        dataset_key = (dataset or "").strip().lower()
        benign_graphs = BENIGN_REFERENCE_GRAPH_MAP.get(dataset_key, [])

        self.neo4j = neo4j_repo or Neo4jRepository(benign_graphs=benign_graphs)
        # Use provided embedding_path or default to result/node_embeddings.pkl
        embedding_file = embedding_path or 'result/node_embeddings.pkl'
        self.faiss = FaissNodeSearcher(
            embedding_path_benign=embedding_file,
            run_query=self.neo4j._run if self.neo4j.available else None
        )
        self.analyst = AnalystNode(llm, self.neo4j, self.faiss, self.recorder)
        self.investigator = InvestigatorNode(llm, self.neo4j, self.recorder)
        self.reporter = ReporterNode(llm)
        self.leader = LeaderNode(llm, self.recorder)
        self.analyst_workers = self._get_worker_count("ANALYST_WORKERS", default=1)
        self.investigator_workers = self._get_worker_count("INVESTIGATOR_WORKERS", default=1)
        self._transcript_lock = threading.Lock()
        self.transcripts: List[Dict[str, Any]] = []

    @staticmethod
    def _get_worker_count(env_name: str, default: int = 1) -> int:
        raw = os.getenv(env_name)
        if raw is None or not raw.strip():
            return default
        try:
            value = int(raw)
        except ValueError:
            logger.warning("Invalid %s value '%s'; falling back to %s.", env_name, raw, default)
            return default
        if value <= 0:
            logger.warning("%s must be positive; received %s. Using %s.", env_name, value, default)
            return default
        return value

    def _record_transcript(self, transcript: Optional[Dict[str, Any]]) -> None:
        if transcript:
            with self._transcript_lock:
                self.transcripts.append(transcript)

    def _hydrate_alert_metadata(self, alert: AlertRecord) -> None:
        if not self.neo4j.available:
            return
        metadata = self.neo4j.get_node_metadata(alert.node_uuid, graph_name=alert.graph_name or None)
        if not metadata:
            return
        if not alert.graph_name:
            alert.graph_name = metadata.get('graph_name', alert.graph_name)
        label = metadata.get('label')
        if label:
            alert.label = label
        node_type = metadata.get('node_type')
        if node_type:
            alert.node_type = node_type

    def _analyze_alert(
        self,
        alert: AlertRecord,
        source: str = 'alert',
        extra_context: Optional[Dict[str, Any]] = None,
    ) -> AnalystResult:
        self._hydrate_alert_metadata(alert)
        result = self.analyst.analyze_alert(alert, source=source, extra_context=extra_context)
        self._record_transcript(result.transcript)
        return result

    def _create_clue_alert(self, graph_name: str, node_uuid: str, label: str, node_type: Optional[str]) -> AlertRecord:
        clean_type = node_type or ('file' if '/' in label else 'subject')
        return AlertRecord(
            graph_name=graph_name,
            node_uuid=node_uuid,
            node_type=clean_type,
            label=label,
            predicted_class=f'{clean_type}::{label}',
            result='',
            pretriage_label='CLUE',
        )

    def _investigate_and_process_clues(
        self,
        ioc: IOCRecord,
        guidance: Optional[List[str]] = None,
    ) -> Tuple[InvestigationResult, List[AnalystResult]]:
        investigation = self.investigator.investigate(ioc, leader_guidance=guidance)
        self._record_transcript(investigation.transcript)
        clue_results: List[AnalystResult] = []
        for clue in investigation.new_clues:
            node_uuid = str(clue.get('node_uuid') or '').strip()
            label = str(clue.get('label') or '').strip()
            if not node_uuid or not label:
                continue
            graph_name = str(clue.get('graph_name') or ioc.graph_name or '').strip() or ioc.graph_name
            metadata = self.neo4j.get_node_metadata(node_uuid, graph_name=graph_name)
            if metadata is None:
                if self.neo4j.available:
                    logger.warning("Skipping hallucinated clue node %s/%s (not found in Neo4j).", graph_name, node_uuid)
                    continue
                metadata = {}
            if self.recorder.exists(graph_name, node_uuid):
                continue
            alert_label = metadata.get('label') or label
            alert_type = metadata.get('node_type') or ioc.node_type
            alert = self._create_clue_alert(graph_name, node_uuid, alert_label, alert_type)
            extra_context = {
                'investigator_reason': clue.get('reason'),
                'investigator_graph_name': graph_name,
                'investigator_node_uuid': node_uuid,
            }
            clue_result = self._analyze_alert(alert, source='clue', extra_context=extra_context)
            clue_results.append(clue_result)
        return investigation, clue_results

    def _run_stage_one(self) -> Dict[str, Any]:
        analyst_results: List[AnalystResult] = []
        stored_iocs: List[IOCRecord] = []
        if self.analyst_workers <= 1 or len(self.alerts) <= 1:
            for alert in self.alerts:
                result = self._analyze_alert(alert, source='alert')
                analyst_results.append(result)
                if result.stored_ioc:
                    stored_iocs.append(result.stored_ioc)
        else:
            indexed_results: Dict[int, AnalystResult] = {}
            with ThreadPoolExecutor(max_workers=self.analyst_workers) as executor:
                future_to_idx = {
                    executor.submit(self._analyze_alert, alert, 'alert'): idx
                    for idx, alert in enumerate(self.alerts)
                }
                for future in as_completed(future_to_idx):
                    idx = future_to_idx[future]
                    try:
                        result = future.result()
                        indexed_results[idx] = result
                    except Exception as exc:
                        alert = self.alerts[idx]
                        logger.error("Analyst task failed for %s/%s: %s", alert.graph_name, alert.node_uuid, exc)
            for idx in range(len(self.alerts)):
                result = indexed_results.get(idx)
                if not result:
                    continue
                analyst_results.append(result)
                if result.stored_ioc:
                    stored_iocs.append(result.stored_ioc)
        return {
            'summary': self.csv_summary,
            'results': analyst_results,
            'new_iocs': stored_iocs,
        }

    def _run_stage_two(self) -> Dict[str, Any]:
        investigations: List[InvestigationResult] = []
        clue_results: List[AnalystResult] = []
        newly_confirmed: List[IOCRecord] = []
        processed: Set[str] = set()
        inflight: Set[str] = set()
        queue: deque[IOCRecord] = deque()

        def enqueue(candidate: IOCRecord) -> bool:
            node_uuid = (candidate.node_uuid or "").strip()
            if not node_uuid or node_uuid in inflight or node_uuid in processed:
                return False
            queue.append(candidate)
            inflight.add(node_uuid)
            return True

        for record in self.recorder.fetch_all():
            enqueue(record)

        def handle_clue_batch(items: List[AnalystResult]) -> None:
            for clue_result in items:
                clue_results.append(clue_result)
                stored = clue_result.stored_ioc
                if stored and enqueue(stored):
                    newly_confirmed.append(stored)

        def finalize_investigation(ioc: IOCRecord, investigation: InvestigationResult, clues: List[AnalystResult]) -> None:
            investigations.append(investigation)
            handle_clue_batch(clues)
            uuid = (ioc.node_uuid or "").strip()
            if uuid:
                processed.add(uuid)
                inflight.discard(uuid)

        if self.investigator_workers <= 1:
            while queue:
                ioc = queue.popleft()
                uuid = (ioc.node_uuid or "").strip()
                if not uuid or uuid in processed:
                    inflight.discard(uuid)
                    continue
                try:
                    investigation, clues = self._investigate_and_process_clues(ioc)
                except Exception as exc:
                    logger.error("Investigation failed for %s/%s: %s", ioc.graph_name, uuid, exc)
                    processed.add(uuid)
                    inflight.discard(uuid)
                    continue
                finalize_investigation(ioc, investigation, clues)
        else:
            with ThreadPoolExecutor(max_workers=self.investigator_workers) as executor:
                future_to_ioc: Dict[Future, IOCRecord] = {}

                def submit_available() -> None:
                    while queue and len(future_to_ioc) < self.investigator_workers:
                        candidate = queue.popleft()
                        uuid = (candidate.node_uuid or "").strip()
                        if not uuid or uuid in processed:
                            inflight.discard(uuid)
                            continue
                        future = executor.submit(self._investigate_and_process_clues, candidate)
                        future_to_ioc[future] = candidate

                submit_available()
                while future_to_ioc:
                    done, _ = wait(list(future_to_ioc.keys()), return_when=FIRST_COMPLETED)
                    for future in done:
                        ioc = future_to_ioc.pop(future)
                        uuid = (ioc.node_uuid or "").strip()
                        try:
                            investigation, clues = future.result()
                        except Exception as exc:
                            logger.error("Investigation failed for %s/%s: %s", ioc.graph_name, uuid, exc)
                            processed.add(uuid)
                            inflight.discard(uuid)
                            continue
                        finalize_investigation(ioc, investigation, clues)
                    submit_available()

        return {
            'investigations': investigations,
            'clue_analyses': clue_results,
            'new_iocs': newly_confirmed,
        }

    def _handle_leader_actions(
        self,
        report: LeaderReport,
        graph_iocs: Sequence[IOCRecord],
    ) -> Tuple[List[InvestigationResult], List[AnalystResult]]:
        assessment = report.assessment or {}
        false_iocs = assessment.get('false_iocs') or []
        removal_targets = [
            IOCRecord(graph_name=report.graph_name, node_uuid=uuid, node_type='', label='')
            for uuid in false_iocs
            if uuid
        ]
        if removal_targets:
            self.recorder.remove(removal_targets)
        follow_up_investigations: List[InvestigationResult] = []
        follow_up_clues: List[AnalystResult] = []
        follow_requests = assessment.get('follow_up_requests') or []
        uuid_lookup = {ioc.node_uuid: ioc for ioc in graph_iocs}
        for request in follow_requests:
            node_uuid = request.get('node_uuid')
            if not node_uuid or node_uuid not in uuid_lookup:
                continue
            guidance: List[str] = []
            if request.get('phase'):
                guidance.append(f"Focus on phase: {request['phase']}")
            if request.get('reason'):
                guidance.append(request['reason'])
            investigation, clues = self._investigate_and_process_clues(uuid_lookup[node_uuid], guidance=guidance)
            follow_up_investigations.append(investigation)
            follow_up_clues.extend(clues)
        return follow_up_investigations, follow_up_clues

    def _run_stage_three(self) -> Dict[str, Any]:
        grouped: Dict[str, List[IOCRecord]] = {}
        for ioc in self.recorder.fetch_all():
            if not ioc.graph_name:
                continue
            grouped.setdefault(ioc.graph_name, []).append(ioc)
        reports: List[LeaderReport] = []
        follow_up_investigations: List[InvestigationResult] = []
        follow_up_clues: List[AnalystResult] = []
        for graph_name, iocs in grouped.items():
            report = self.leader.synthesize_graph(graph_name, iocs)
            self._record_transcript(report.transcript)
            reports.append(report)
            extra_investigations, extra_clues = self._handle_leader_actions(report, iocs)
            follow_up_investigations.extend(extra_investigations)
            follow_up_clues.extend(extra_clues)
        final_iocs = self.recorder.fetch_all()
        return {
            'reports': reports,
            'follow_up_investigations': follow_up_investigations,
            'follow_up_clues': follow_up_clues,
            'final_iocs': final_iocs,
        }

    def _suggest_mitigation(self, context: str) -> str:
        ctx = (context or "").lower()
        if "recon" in ctx or "scan" in ctx:
            return "Increase network monitoring, block the scanning source IPs, and review lateral movement attempts."
        if "command" in ctx or "c2" in ctx:
            return "Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol."
        if "exfil" in ctx or "data" in ctx:
            return "Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls."
        if "install" in ctx or "/tmp" in ctx or "execution" in ctx:
            return "Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR)."
        return "Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity."

    def _build_final_markdown(
        self,
        graph_markdowns: Sequence[Dict[str, str]],
        final_iocs: Sequence[IOCRecord],
    ) -> str:
        lines: List[str] = [
            "# Final Attack Summary",
            "",
            "## IOC Catalog",
            "",
            "| Graph | Node UUID | Label | Attack Story | Suggested Defense |",
            "| --- | --- | --- | --- | --- |",
        ]
        for ioc in final_iocs:
            story_text = (ioc.event or ioc.reason or "See graph-specific section").replace("|", "\\|")
            defense = self._suggest_mitigation(f"{ioc.reason or ''} {ioc.event or ''}").replace("|", "\\|")
            label = (ioc.label or "-").replace("|", "\\|")
            lines.append(
                f"| {ioc.graph_name or '-'} | {ioc.node_uuid or '-'} | {label} | {story_text} | {defense} |"
            )
        if len(final_iocs) == 0:
            lines.append("| - | - | - | No confirmed IOCs | Continue monitoring |")
        lines.extend(
            [
                "",
                "## Per-Graph Reports",
                "",
            ]
        )
        for section in sorted(graph_markdowns, key=lambda item: item['graph_name']):
            lines.append(f"### Graph {section['graph_name']}")
            lines.append(section['markdown'])
            lines.append("")
        return "\n".join(lines)

    def _run_stage_four(
        self,
        stage_one: Dict[str, Any],
        stage_two: Dict[str, Any],
        stage_three: Dict[str, Any],
    ) -> Dict[str, Any]:
        leader_reports_raw: List[LeaderReport] = stage_three.get('reports', [])
        final_iocs: List[IOCRecord] = stage_three.get('final_iocs', [])
        if not leader_reports_raw and not final_iocs:
            return {}

        def _summarize_result(result: AnalystResult) -> Dict[str, Any]:
            return {
                'graph_name': result.alert.graph_name,
                'node_uuid': result.alert.node_uuid,
                'label': result.alert.label,
                'source': result.source,
                'determination': result.report.get('determination'),
                'confidence': result.report.get('confidence'),
                'evidence': result.report.get('evidence'),
                'red_flags': result.report.get('red_flags'),
            }

        def _summarize_investigation(result: InvestigationResult) -> Dict[str, Any]:
            return {
                'ioc_uuid': result.ioc.node_uuid,
                'graph_name': result.ioc.graph_name,
                'story': result.story.get('story'),
                'reason': result.story.get('reason'),
                'new_clues': result.story.get('new_clues'),
            }

        graph_payloads: Dict[str, Dict[str, Any]] = {}

        def _slot(graph: Optional[str]) -> Dict[str, Any]:
            key = graph or "unknown_graph"
            return graph_payloads.setdefault(
                key,
                {
                    'leader_report': None,
                    'analyst_findings': [],
                    'investigations': [],
                    'ioc_catalog': [],
                },
            )

        for report in leader_reports_raw:
            _slot(report.graph_name)['leader_report'] = report

        for ioc in final_iocs:
            bucket = _slot(ioc.graph_name)
            bucket['ioc_catalog'].append(
                {
                    'graph_name': ioc.graph_name,
                    'node_uuid': ioc.node_uuid,
                    'label': ioc.label,
                    'event': ioc.event,
                    'reason': ioc.reason,
                    'related_ioc_uuid': ioc.related_ioc_uuid,
                    'related_ioc_label': ioc.related_ioc_label,
                }
            )

        for result in stage_one.get('results', []):
            _slot(result.alert.graph_name)['analyst_findings'].append(_summarize_result(result))
        for result in stage_two.get('clue_analyses', []):
            _slot(result.alert.graph_name)['analyst_findings'].append(_summarize_result(result))
        for result in stage_three.get('follow_up_clues', []):
            _slot(result.alert.graph_name)['analyst_findings'].append(_summarize_result(result))

        for investigation in stage_two.get('investigations', []):
            _slot(investigation.ioc.graph_name)['investigations'].append(_summarize_investigation(investigation))
        for investigation in stage_three.get('follow_up_investigations', []):
            _slot(investigation.ioc.graph_name)['investigations'].append(_summarize_investigation(investigation))

        graph_markdowns: List[Dict[str, str]] = []
        for graph_name in sorted(graph_payloads):
            payload = graph_payloads[graph_name]
            leader_report = payload.get('leader_report')
            if not leader_report:
                continue
            leader_data = [
                {
                    'graph_name': leader_report.graph_name,
                    'assessment': leader_report.assessment,
                }
            ]
            markdown, transcript = self.reporter.compose_report(
                graph_scope=f"Graph {graph_name}",
                leader_reports=leader_data,
                ioc_catalog=payload['ioc_catalog'],
                analyst_findings=payload['analyst_findings'],
                investigations=payload['investigations'],
            )
            self._record_transcript(transcript)
            graph_markdowns.append({'graph_name': graph_name, 'markdown': markdown})

        final_markdown = self._build_final_markdown(graph_markdowns, final_iocs)
        return {'markdown': final_markdown, 'graph_reports': graph_markdowns}

    def run_all(self) -> Dict[str, Any]:
        stage_one = self._run_stage_one()
        stage_two = self._run_stage_two()
        stage_three = self._run_stage_three()
        stage_four = self._run_stage_four(stage_one, stage_two, stage_three)
        return {
            'stage_one': stage_one,
            'stage_two': stage_two,
            'stage_three': stage_three,
            'stage_four': stage_four,
            'transcripts': self.transcripts,
        }

# ------------------------------------------------------------------------------
# CSV loader
# ------------------------------------------------------------------------------


def load_subject_alerts(csv_path: str, source: str = "auto") -> Tuple[List[AlertRecord], str]:
    rows, summary = load_subject_alert_rows(csv_path, source=source)
    alerts = [AlertRecord.from_row(row) for row in rows]
    return alerts, summary


__all__ = [
    "AlertRecord",
    "IOCRecord",
    "AnalystResult",
    "InvestigationResult",
    "LeaderReport",
    "Neo4jRepository",
    "IOCRecorder",
    "LeaderNode",
    "AnalystNode",
    "InvestigatorNode",
    "AttackDetectionGraph",
    "load_subject_alerts",
]
