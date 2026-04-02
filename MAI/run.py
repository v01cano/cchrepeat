"""
Command-line entry point for the three-phase multi-agent investigation pipeline.

Phase 1 triages alerts via Analyst, Phase 2 expands IOCs with Investigator,
and Phase 3 lets Leader build kill-chain narratives from the IOC table.
"""

from __future__ import annotations

import argparse
import json
import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel

import util
from agents import (
    AlertRecord,
    AnalystResult,
    AttackDetectionGraph,
    InvestigationResult,
    IOCRecord,
    LeaderReport,
)
load_dotenv()

def _serialize_ioc(ioc: Optional[IOCRecord]) -> Optional[Dict[str, Any]]:
    if not ioc:
        return None
    return {
        "graph_name": ioc.graph_name,
        "node_uuid": ioc.node_uuid,
        "node_type": ioc.node_type,
        "label": ioc.label,
        "confidence": ioc.confidence,
        "source": ioc.source,
        "event": ioc.event,
        "reason": ioc.reason,
        "related_ioc_uuid": ioc.related_ioc_uuid,
        "related_ioc_label": ioc.related_ioc_label,
    }


def _serialize_analyst_result(result: AnalystResult) -> Dict[str, Any]:
    return {
        "alert": result.alert.to_dict(),
        "source": result.source,
        "report": result.report,
        "stored_ioc": _serialize_ioc(result.stored_ioc),
    }


def _serialize_investigation(result: InvestigationResult) -> Dict[str, Any]:
    return {
        "ioc": _serialize_ioc(result.ioc),
        "story": result.story,
        "new_clues": result.new_clues,
    }


def _write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)


def _build_llm() -> BaseChatModel:
    """
    Instantiate the chat model used by all agents.
    Replace the placeholder values (*) with real endpoint details before running.
    """
    base_url = os.getenv("LLM_BASE_URL")
    api_key = os.getenv("LLM_API_KEY")
    model_name = os.getenv("LLM_MODEL_NAME")

    missing = [field for field in (base_url, api_key, model_name) if field == "*"]
    if missing:
        raise RuntimeError(
            "LLM credentials are not configured. "
            "Set LLM_BASE_URL, LLM_API_KEY, and LLM_MODEL_NAME environment variables."
        )

    proxy_enabled = os.getenv("LLM_PROXY_ENABLED", "false").strip().lower() in {"1", "true", "yes"}
    http_client = None
    if proxy_enabled:
        proxy_url = (os.getenv("LLM_PROXY_URL") or "").strip()
        if not proxy_url:
            raise RuntimeError("LLM_PROXY_ENABLED is true but LLM_PROXY_URL is missing.")
        try:
            import httpx
        except ImportError as exc:  # pragma: no cover
            raise RuntimeError(
                "httpx is required for proxy support. Install it with 'pip install httpx'."
            ) from exc
        http_client = httpx.Client(proxy=proxy_url)

    return ChatOpenAI(
        base_url=base_url,
        api_key=api_key,
        model=model_name,
        temperature=0.0,
        http_client=http_client,
    )

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the LangGraph multi-agent attack investigation pipeline."
    )
    parser.add_argument(
        "--dataset",
        required=True,
        help="Dataset name (e.g., 'cadets_e3').",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit the number of subject alerts processed (for testing).",
    )
    parser.add_argument(
        "--source",
        choices=["auto", "postgres", "csv"],
        default="auto",
        help="Data source for alerts: 'auto' (try PostgreSQL, fallback to CSV), 'postgres' (PostgreSQL only), or 'csv' (CSV only).",
    )
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()

    # Build paths based on dataset
    dataset_dir = Path("result") / args.dataset
    csv_path = dataset_dir / "graph_detection_anomaly.csv"
    embedding_path = dataset_dir / "node_embeddings.pkl"

    # Get model name for report directory
    model_name = os.getenv("LLM_MODEL_NAME", "_")
    report_dir = dataset_dir / f"report_{model_name}"

    # Configure logging to dataset directory
    log_file = dataset_dir / f"logging_{model_name}.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO"),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        filename=str(log_file),
        filemode="a",
    )

    # Configure database names based on dataset
    # Neo4j database format: cadets-e3, theia-e3 (with hyphens)
    neo4j_database = args.dataset.replace("_", "-")
    os.environ["NEO4J_DATABASE"] = neo4j_database

    # PostgreSQL database format: memory_cadets_e3, memory_theia_e3 (with underscores)
    pg_database = f"memory_{args.dataset}"
    os.environ["pg_database"] = pg_database

    logging.info(f"Configured databases for dataset '{args.dataset}': NEO4J_DATABASE={neo4j_database}, pg_database={pg_database}")

    llm = _build_llm()
    try:
        resp = llm.invoke([{"role": "user", "content": "hello, testing LLM connectivity."}])
        print("LLM API call succeeded, response:")
        print(resp)
    except Exception as e:
        print("LLM API call failed:", e)

    graph = AttackDetectionGraph(
        llm=llm,
        csv_path=str(csv_path),
        output_dir=str(report_dir),
        source=args.source,
        embedding_path=str(embedding_path),
        dataset=args.dataset
    )

    if args.limit is not None and args.limit >= 0:
        graph.alerts = graph.alerts[: args.limit]

    if not graph.alerts:
        print(f"No subject alerts found from {args.source} source. Nothing to process.")
        return

    source_desc = {
        "auto": "PostgreSQL",
        "postgres": "PostgreSQL",
        "csv": f"CSV file ({csv_path})"
    }.get(args.source, args.source)
    print(f"Processing {len(graph.alerts)} subject alerts from {source_desc}...")
    pipeline_result = graph.run_all()
    
    # debug_conversations goes to result/{dataset}/
    debug_dir = dataset_dir / "debug_conversations"
    debug_dir.mkdir(parents=True, exist_ok=True)
    
    # reports go to result/{dataset}/report_{model}/
    report_dir.mkdir(parents=True, exist_ok=True)

    stage_one = pipeline_result.get("stage_one", {})
    stage_two = pipeline_result.get("stage_two", {})
    stage_three = pipeline_result.get("stage_three", {})
    stage_four = pipeline_result.get("stage_four", {})
    transcripts = pipeline_result.get("transcripts", [])

    # Save transcripts once
    _write_json(debug_dir / "pipeline_transcripts.json", {"transcripts": transcripts})

    stage_one_payload = {
        "summary": stage_one.get("summary"),
        "alerts": [_serialize_analyst_result(result) for result in stage_one.get("results", [])],
        "new_iocs": [_serialize_ioc(ioc) for ioc in stage_one.get("new_iocs", [])],
    }
    _write_json(report_dir / "stage_one_alerts.json", stage_one_payload)

    stage_two_payload = {
        "investigations": [
            _serialize_investigation(result) for result in stage_two.get("investigations", [])
        ],
        "clue_analyses": [
            _serialize_analyst_result(result) for result in stage_two.get("clue_analyses", [])
        ],
        "new_iocs": [_serialize_ioc(ioc) for ioc in stage_two.get("new_iocs", [])],
    }
    _write_json(report_dir / "stage_two_investigations.json", stage_two_payload)

    final_iocs = stage_three.get("final_iocs", [])
    iocs_by_graph: Dict[str, List[Dict[str, Any]]] = {}
    for ioc in final_iocs:
        serialized = _serialize_ioc(ioc)
        if serialized and serialized["graph_name"]:
            iocs_by_graph.setdefault(serialized["graph_name"], []).append(serialized)

    follow_up_investigations = stage_three.get("follow_up_investigations", [])
    follow_up_clues = stage_three.get("follow_up_clues", [])

    report_files: List[Path] = []
    for report in stage_three.get("reports", []):
        graph_name = report.graph_name or "unknown_graph"
        leader_payload = {
            "graph_name": graph_name,
            "assessment": report.assessment,
            "final_iocs": iocs_by_graph.get(graph_name, []),
            "follow_up_investigations": [
                _serialize_investigation(item)
                for item in follow_up_investigations
                if item.ioc.graph_name == graph_name
            ],
            "follow_up_clues": [
                _serialize_analyst_result(item)
                for item in follow_up_clues
                if item.alert.graph_name == graph_name
            ],
        }
        file_path = report_dir / f"{graph_name}_leader.json"
        _write_json(file_path, leader_payload)
        report_files.append(file_path)

    print(f"Stage 1: processed {len(stage_one.get('results', []))} alerts, "
          f"{len(stage_one.get('new_iocs', []))} new IOCs.")
    print(f"Stage 2: investigated {len(stage_two.get('investigations', []))} IOCs, "
          f"{len(stage_two.get('new_iocs', []))} additional IOCs from clues.")
    print(f"Stage 3: generated {len(stage_three.get('reports', []))} leader reports.")
    # Save per-graph text reports first to shrink reporter context for final aggregation.
    for graph_report in stage_four.get("graph_reports", []) or []:
        graph_name = graph_report.get("graph_name") or "unknown_graph"
        graph_path = report_dir / f"{graph_name}_report.md"
        graph_path.write_text(graph_report.get("markdown", ""), encoding="utf-8")

    final_markdown = stage_four.get("markdown")
    if final_markdown:
        final_path = report_dir / "report_final.md"
        final_path.write_text(final_markdown, encoding="utf-8")
        print(f"Stage 4: reporter summary saved to {final_path}")
    print(f"Transcripts saved to {debug_dir / 'pipeline_transcripts.json'}")
    if report_files:
        print("Leader reports:")
        for path in report_files:
            print(f"  - {path}")


if __name__ == "__main__":
    main()
