"""t-sne_demo.py - t-SNE visualization for selected type::label classes."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable, List, Tuple

import numpy as np
import torch

TOP_KEYS = [
    "subject::sleep",
    "subject::vmstat",
    "subject::top",
    "subject::date",
    "subject::lsof",
    "subject::head",
    "subject::mv",
    "subject::mlock",
    "subject::sshd",
]

KEY_COLORS = {
    "subject::sleep": "#1f77b4",
    "subject::vmstat": "#2ca02c",
    "subject::top": "#8c564b",
    "subject::date": "#e377c2",
    "subject::lsof": "#7f7f7f",
    "subject::head": "#bcbd22",
    "subject::mv": "#17becf",
    "subject::mlock": "#ff7f0e",
    "subject::sshd": "#d62728",
}


def _resolve_paths(base_dir: Path, names: Iterable[str]) -> List[Path]:
    paths: List[Path] = []
    for name in names:
        p = Path(name)
        if p.exists():
            paths.append(p)
            continue
        candidate = base_dir / p.name
        if candidate.exists():
            paths.append(candidate)
            continue
        raise FileNotFoundError(f"Input file not found: {p}")
    return paths


def _extract_vectors(payload: dict) -> Tuple[np.ndarray, List[str]]:
    nodes = payload.get("nodes", [])
    vectors: List[np.ndarray] = []
    labels: List[str] = []
    for node in nodes:
        node_type = (node.get("node_type") or "").strip().lower()
        label = (node.get("label") or "").strip()
        if label.lower() == "none":
            continue
        key = f"{node_type}::{label}"
        if key not in TOP_KEYS:
            continue
        emb = node.get("embedding")
        if emb is None:
            continue
        try:
            vec = np.asarray(emb, dtype=float).reshape(-1)
        except Exception:
            continue
        if vec.size == 0:
            continue
        vectors.append(vec)
        labels.append(key)
    if not vectors:
        raise RuntimeError("No valid embeddings found for selected keys.")
    return np.vstack(vectors), labels


def _load_all(paths: Iterable[Path]) -> Tuple[np.ndarray, List[str]]:
    all_vecs: List[np.ndarray] = []
    all_labels: List[str] = []
    for path in paths:
        payload = torch.load(path, weights_only=False)
        vecs, labels = _extract_vectors(payload)
        all_vecs.append(vecs)
        all_labels.extend(labels)
    return np.vstack(all_vecs), all_labels


def _encode_labels(labels: List[str]) -> Tuple[np.ndarray, List[str]]:
    unique = [k for k in TOP_KEYS if k in set(labels)]
    index = {name: i for i, name in enumerate(unique)}
    return np.array([index[x] for x in labels], dtype=int), unique


def _filter_outliers(
    vectors: np.ndarray,
    labels: List[str],
    threshold: float,
) -> Tuple[np.ndarray, List[str]]:
    if vectors.size == 0:
        return vectors, labels
    center = np.mean(vectors, axis=0, keepdims=True)
    distances = np.linalg.norm(vectors - center, axis=1)
    median = float(np.median(distances))
    mad = float(np.median(np.abs(distances - median)))
    if mad == 0.0:
        return vectors, labels
    modified_z = 0.6745 * (distances - median) / mad
    keep = np.abs(modified_z) <= float(threshold)
    if not np.any(keep):
        return vectors, labels
    filtered_vectors = vectors[keep]
    filtered_labels = [lab for lab, k in zip(labels, keep) if k]
    return filtered_vectors, filtered_labels


def main() -> None:
    parser = argparse.ArgumentParser(description="t-SNE visualization for embedding cache (.pt).")
    parser.add_argument(
        "--base-dir",
        type=str,
        default="/workspace/private-data/ProvAgent-EPD/embedding/cadets_e3.embedding",
        help="Base directory containing graph_*.pt files.",
    )
    parser.add_argument(
        "--inputs",
        type=str,
        nargs="+",
        default=["graph_7.pt"],
        help="List of .pt embedding cache files.",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="tsne_graphs_7.png",
        help="Output image file path.",
    )
    parser.add_argument("--perplexity", type=float, default=400.0)
    parser.add_argument("--learning-rate", type=float, default=30.0)
    parser.add_argument("--n-iter", type=int, default=3000)
    parser.add_argument("--metric", type=str, default="cosine")
    parser.add_argument("--init", type=str, default="random")
    parser.add_argument("--point-size", type=float, default=50.0)
    parser.add_argument("--max-points", type=int, default=10000000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--filter-outliers", action="store_true")
    parser.add_argument("--font-size", type=int, default=16)
    parser.add_argument("--title-size", type=int, default=16)
    parser.add_argument("--tick-size", type=int, default=16)
    parser.add_argument("--legend-size", type=int, default=16)
    parser.add_argument("--legend-x", type=float, default=0.98)
    parser.add_argument("--right-margin", type=float, default=0.92)
    parser.add_argument("--legend-marker-size", type=float, default=6.0)
    parser.add_argument(
        "--outlier-threshold",
        type=float,
        default=3.5,
        help="Modified z-score threshold for distance-based outlier filtering.",
    )
    args, _ = parser.parse_known_args()

    base_dir = Path(args.base_dir)
    paths = _resolve_paths(base_dir, args.inputs)
    vectors, labels = _load_all(paths)

    if vectors.shape[0] > args.max_points:
        rng = np.random.default_rng(args.seed)
        idx = rng.choice(vectors.shape[0], size=args.max_points, replace=False)
        vectors = vectors[idx]
        labels = [labels[i] for i in idx]

    if args.filter_outliers:
        vectors, labels = _filter_outliers(
            vectors,
            labels,
            threshold=float(args.outlier_threshold),
        )

    label_ids, label_names = _encode_labels(labels)

    from sklearn.manifold import TSNE
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    plt.rcParams.update(
        {
            "font.size": int(args.font_size),
            "axes.titlesize": int(args.title_size),
            "axes.labelsize": int(args.font_size),
            "xtick.labelsize": int(args.tick_size),
            "ytick.labelsize": int(args.tick_size),
            "legend.fontsize": int(args.legend_size),
        }
    )

    tsne = TSNE(
        n_components=2,
        perplexity=float(args.perplexity),
        learning_rate=float(args.learning_rate),
        n_iter=int(args.n_iter),
        metric=str(args.metric),
        init=str(args.init),
        random_state=int(args.seed),
    )
    coords = tsne.fit_transform(vectors)

    colors = [KEY_COLORS[name] for name in label_names]
    plt.figure(figsize=(10, 6))
    plt.scatter(
        coords[:, 0],
        coords[:, 1],
        c=[colors[i] for i in label_ids],
        s=float(args.point_size),
        alpha=0.95,
        linewidths=0.4,
        edgecolors="black",
    )
    legend_labels = [name.split("::", 1)[1] for name in label_names]
    legend_handles = [
        Line2D(
            [0],
            [0],
            marker="o",
            linestyle="",
            markersize=float(args.legend_marker_size),
            markerfacecolor=KEY_COLORS[name],
            markeredgecolor="black",
            markeredgewidth=0.6,
            label=label,
        )
        for name, label in zip(label_names, legend_labels)
    ]
    plt.legend(
        handles=legend_handles,
        loc="center left",
        bbox_to_anchor=(float(args.legend_x), 0.5),
        frameon=False,
    )
    plt.title("t-SNE Visualization of node embeddings", fontsize=int(args.title_size))
    plt.tight_layout(rect=(0, 0, float(args.right_margin), 1))
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300)
    print(f"Saved t-SNE plot to: {output_path}")


if __name__ == "__main__":
    main()
