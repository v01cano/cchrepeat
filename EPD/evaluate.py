#!/usr/bin/env python3
"""Evaluate detection results against node-level ground truth."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, Iterable, Set, Tuple

def load_ground_truth(truth_dir: Path) -> Set[str]:
    """Load all anomaly node UUIDs from every CSV in the ground_truth directory."""
    anomalies: Set[str] = set()
    for truth_file in sorted(truth_dir.glob("*.csv")):
        with truth_file.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)
            for row in reader:
                if not row:
                    continue
                node_id = row[0].strip()
                if node_id:
                    anomalies.add(node_id)
    return anomalies


def _normalize_prediction(label: str) -> str:
    """Reduce any label to 'anomaly' or 'normal' for evaluation purposes."""
    normalized = (label or "").strip().lower()
    return "anomaly" if normalized == "anomaly" else "normal"


def _load_predictions(prediction_files: Iterable[Tuple[Path, str]]) -> Dict[str, str]:
    """Aggregate predicted labels from the provided CSV files.
    
    Returns a dict mapping each unique node_uuid to its predicted label.
    Duplicates are automatically removed using node_uuid as the unique identifier.
    """
    predictions: Dict[str, str] = {}
    
    for csv_path, fallback_label in prediction_files:
        if not csv_path.exists():
            raise FileNotFoundError(f"Prediction file not found: {csv_path}")
        
        with csv_path.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            if "node_uuid" not in reader.fieldnames:
                raise ValueError(f"Prediction file missing 'node_uuid' column: {csv_path}")
            result_field = "result" if "result" in reader.fieldnames else "predicted_class"
            
            for row in reader:
                node_uuid = (row.get("node_uuid") or "").strip()
                if not node_uuid:
                    continue
                
                raw_label = row.get(result_field) or fallback_label
                final_label = _normalize_prediction(raw_label)
                
                # Use first occurrence for conflicts (don't overwrite)
                if node_uuid not in predictions:
                    predictions[node_uuid] = final_label
    
    return predictions


def evaluate(normal_path: Path, anomaly_path: Path, truth_dir: Path) -> Counter:
    """Compare predictions with ground-truth labels and return confusion counts.
    
    Uses node_uuid as the unique identifier for deduplication.
    Each unique node is evaluated exactly once.
    """
    anomaly_nodes = load_ground_truth(truth_dir)
    counts = Counter({"TP": 0, "FP": 0, "TN": 0, "FN": 0})

    # Load predictions (already deduplicated by node_uuid)
    predictions = _load_predictions(
        [
            (normal_path, "normal"),
            (anomaly_path, "anomaly"),
        ]
    )

    # Evaluate each unique predicted node
    evaluated_nodes: Set[str] = set()
    for node_uuid, predicted_label in predictions.items():
        evaluated_nodes.add(node_uuid)
        actual_is_anomaly = node_uuid in anomaly_nodes
        predicted_is_anomaly = (predicted_label == "anomaly")
        
        if actual_is_anomaly and predicted_is_anomaly:
            counts["TP"] += 1
        elif actual_is_anomaly and not predicted_is_anomaly:
            counts["FN"] += 1
        elif not actual_is_anomaly and predicted_is_anomaly:
            counts["FP"] += 1
        else:  # not actual_is_anomaly and not predicted_is_anomaly
            counts["TN"] += 1

    # Count missing ground truth nodes as false negatives
    missing_nodes = anomaly_nodes - evaluated_nodes
    counts["FN"] += len(missing_nodes)

    return counts


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evaluate detection results stored in split normal/anomaly CSV files."
    )
    parser.add_argument(
        "--dataset",
        type=str,
        default="cadets-e3",
        help="Dataset name (e.g., cadets-e3)",
    )
    parser.add_argument(
        "--db-suffix",
        type=str,
        default="default",
        help="Database suffix used in detection result filenames",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    
    # Construct file paths based on dataset and db-suffix
    truth_dir = Path("ground_truth") / args.dataset
    normal_predictions = Path(f"detection_results/detection_results_{args.dataset}{args.db_suffix}_normal.csv")
    anomaly_predictions = Path(f"detection_results/detection_results_{args.dataset}{args.db_suffix}_anomaly.csv")
    
    counts = evaluate(normal_predictions, anomaly_predictions, truth_dir)

    # Output confusion matrix
    print("total nodes:", sum(counts.values()))
    for key in ("TP", "FP", "TN", "FN"):
        print(f"{key}: {counts[key]}")
    
    # Calculate and output metrics
    total = sum(counts.values())
    precision = counts["TP"] / (counts["TP"] + counts["FP"]) if (counts["TP"] + counts["FP"]) > 0 else 0.0
    recall = counts["TP"] / (counts["TP"] + counts["FN"]) if (counts["TP"] + counts["FN"]) > 0 else 0.0
    accuracy = (counts["TP"] + counts["TN"]) / total if total > 0 else 0.0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-Score:  {f1:.4f}")

if __name__ == "__main__":
    main()