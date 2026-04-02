"""
train.py - 训练阶段：从Neo4j数据库构建类画像并保存到本地文件

职责：
1. 从Neo4j批量获取训练图的节点嵌入
2. 构建类画像（超球面中心和半径）
3. 保存画像到本地JSON文件，供detect.py快速加载
"""

import json
import os
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import torch
from neo4j import Driver
from tqdm import tqdm

from utils.neo4j_util import create_neo4j_driver
from utils.class_utils import normalize_label, extract_dst_port, extract_src_port, file_masks, derive_class_key, to_vector
import config


cli_args = config.get_runtime_required_args()
if cli_args.db_suffix is None or len(cli_args.db_suffix.strip()) == 0:
    raise RuntimeError("Neo4j database suffix (--db-suffix) is required to avoid accidental data overwrite.")


# 工具函数已迁移到 utils/class_utils.py

# ========== 数据获取 ==========

def fetch_multiple_graphs_nodes(driver: Driver, database: str, graph_names: List[str]) -> Dict[str, List[Dict]]:
    """批量查询多个图的所有节点"""
    query = """
        MATCH (n:Node)
        WHERE n.graph_name IN $graph_names
        RETURN n.graph_name AS graph_name,
               n.node_uuid AS node_uuid,
               n.node_type AS node_type,
               n.label AS label,
               n.embedding AS embedding
    """
    with driver.session(database=database, fetch_size=200000) as session:
        records = session.run(query, graph_names=list(graph_names))
        result: Dict[str, List[Dict]] = defaultdict(list)
        for record in records:
            data = record.data()
            gname = data.pop('graph_name')
            result[gname].append(data)
        return result


def load_cached_graph_nodes(cache_dir: Path, graph_names: List[str]) -> Dict[str, List[Dict]]:
    """从本地缓存加载多个图的节点嵌入"""
    result: Dict[str, List[Dict]] = {}
    for graph_name in graph_names:
        cache_path = cache_dir / f"{graph_name}.pt"
        if not cache_path.exists():
            print(f"Warning: Embedding cache not found, skipping: {cache_path}")
            continue
        payload = torch.load(cache_path, weights_only=False)
        nodes = payload.get("nodes", [])
        result[graph_name] = nodes
    return result


def collect_class_vectors(
    driver: Driver,
    database: str,
    graph_names: Iterable[str],
) -> Tuple[Dict[str, List[np.ndarray]], Dict[str, str], int, Dict[str, Dict[str, List[np.ndarray]]]]:
    """
    收集类向量，同时按图分组以支持时间分布分析
    返回: (vectors, class_types, total_nodes, vectors_by_graph)
    """
    vectors: Dict[str, List[np.ndarray]] = defaultdict(list)
    vectors_by_graph: Dict[str, Dict[str, List[np.ndarray]]] = defaultdict(lambda: defaultdict(list))
    class_types: Dict[str, str] = {}
    total_nodes = 0
    
    graph_names_list = list(graph_names)
    print(f"Fetching nodes from {len(graph_names_list)} graphs in batch...")
    all_graphs_nodes = fetch_multiple_graphs_nodes(driver, database, graph_names_list)
    
    for graph in tqdm(graph_names_list, desc="Collecting class vectors"):
        nodes = all_graphs_nodes.get(graph, [])
        total_nodes += len(nodes)
        for node in nodes:
            embedding = node.get("embedding")
            if not embedding:
                continue
            try:
                vec = to_vector(embedding)
            except ValueError:
                continue
            class_key = derive_class_key(node.get("node_type"), node.get("label"))
            if not class_key:
                continue
            vectors[class_key].append(vec)
            vectors_by_graph[graph][class_key].append(vec)
            class_types.setdefault(class_key, (node.get("node_type") or "").lower())
    return vectors, class_types, total_nodes, vectors_by_graph


def collect_class_vectors_from_cache(
    graph_names: Iterable[str],
    cache_dir: Path,
) -> Tuple[Dict[str, List[np.ndarray]], Dict[str, str], int, Dict[str, Dict[str, List[np.ndarray]]]]:
    """
    从本地缓存收集类向量，同时按图分组
    返回: (vectors, class_types, total_nodes, vectors_by_graph)
    """
    vectors: Dict[str, List[np.ndarray]] = defaultdict(list)
    vectors_by_graph: Dict[str, Dict[str, List[np.ndarray]]] = defaultdict(lambda: defaultdict(list))
    class_types: Dict[str, str] = {}
    total_nodes = 0

    graph_names_list = list(graph_names)
    print(f"Loading cached embeddings for {len(graph_names_list)} graphs...")
    all_graphs_nodes = load_cached_graph_nodes(cache_dir, graph_names_list)

    for graph in tqdm(graph_names_list, desc="Collecting class vectors (cache)"):
        nodes = all_graphs_nodes.get(graph, [])
        total_nodes += len(nodes)
        for node in nodes:
            embedding = node.get("embedding")
            if not embedding:
                continue
            try:
                vec = to_vector(embedding)
            except ValueError:
                continue
            class_key = derive_class_key(node.get("node_type"), node.get("label"))
            if not class_key:
                continue
            vectors[class_key].append(vec)
            vectors_by_graph[graph][class_key].append(vec)
            class_types.setdefault(class_key, (node.get("node_type") or "").lower())
    return vectors, class_types, total_nodes, vectors_by_graph


# ========== 构建画像 ==========

def build_class_profiles(
    class_vectors: Dict[str, List[np.ndarray]],
    class_types: Dict[str, str],
    min_count: int,
    outlier_percent: float,
    vectors_by_graph: Dict[str, Dict[str, List[np.ndarray]]] = None,
) -> Dict[str, Dict]:
    """
    构建类画像，半径仅基于嵌入距离分布
    """
    profiles: Dict[str, Dict] = {}
    allowed_outlier = max(0.0, min(float(outlier_percent), 100.0))
    quantile = 1.0 - allowed_outlier / 100.0
    quantile = min(max(quantile, 0.0), 1.0)
    
    for key, items in tqdm(class_vectors.items(), desc="Building class profiles"):
        if len(items) < min_count:
            continue
        stacked = np.vstack(items)
        center = stacked.mean(axis=0)
        distances = np.linalg.norm(stacked - center, axis=1)
        base_radius = float(np.quantile(distances, quantile)) if distances.size > 0 else 0.0
        
        profiles[key] = {
            "node_type": class_types.get(key, ""),
            "count": int(stacked.shape[0]),
            "center": center.astype(float).tolist(),
            "radius": max(base_radius, 0.0),
            "base_radius": max(base_radius, 0.0),
        }
    return profiles


def save_profiles(profiles: Dict[str, Dict], graph_names: List[str], output_path: Path, metadata: Dict = None) -> None:
    """保存类画像到JSON文件"""
    payload = {
        "train_graphs": graph_names,
        "profiles": profiles,
    }
    if metadata:
        payload["metadata"] = metadata
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    # 确定训练图
    if cli_args.profile_days is not None:
        profile_days = cli_args.profile_days
    else:
        profile_days = config.DATASET_DEFAULT_CONFIG[cli_args.dataset]["train_days"]
    train_graphs = [f"graph_{day}" for day in profile_days]

    print(f"=" * 60)
    print(f"Training Phase - Building Class Profiles")
    print(f"=" * 60)
    print(f"Dataset: {cli_args.dataset}")
    print(f"DB Suffix: {cli_args.db_suffix}")
    print(f"Training graphs: {', '.join(train_graphs)}")
    print(f"Min count: {cli_args.min_count}")
    print(f"Outlier percent: {cli_args.class_outlier_percent}%")

    if cli_args.use_local_embeddings:
        cache_dir = Path(config.get_embedding_cache_path(cli_args))
        print(f"Using local embedding cache: {cache_dir}")
        vectors, class_types, total_nodes, vectors_by_graph = collect_class_vectors_from_cache(
            train_graphs, cache_dir
        )
    else:
        driver, database = create_neo4j_driver(
            config.NEO4J_DEFAULT_CONFIG, 
            dataset_name=cli_args.dataset, 
            allow_create=False, 
            db_suffix=cli_args.db_suffix
        )
        print(f"Connected to Neo4j database: {database}")
        try:
            vectors, class_types, total_nodes, vectors_by_graph = collect_class_vectors(
                driver, database, train_graphs
            )
        finally:
            driver.close()

    print(f"Collected {sum(len(v) for v in vectors.values())} labeled embeddings "
          f"from {len(train_graphs)} graphs ({total_nodes} total nodes seen).")
    
    profiles = build_class_profiles(
        vectors, class_types, 
        cli_args.min_count, 
        cli_args.class_outlier_percent, 
        vectors_by_graph
    )
    
    if not profiles:
        raise RuntimeError("No class profiles were generated from the training graphs.")
    
    profiles_path = Path(os.path.join(
        config.get_profiles_output_path(cli_args), 
        f"class_profiles_{cli_args.dataset}{cli_args.db_suffix}.json"
    ))
    
    metadata = {
        "min_count": cli_args.min_count,
        "outlier_percent": cli_args.class_outlier_percent,
        "dataset": cli_args.dataset,
        "db_suffix": cli_args.db_suffix,
        "use_local_embeddings": bool(cli_args.use_local_embeddings),
        "embedding_cache": config.get_embedding_cache_path(cli_args),
    }
    
    print(f"Saving class profiles to {profiles_path} ...")
    save_profiles(profiles, train_graphs, profiles_path, metadata)
    
    print(f"=" * 60)
    print(f"Training Complete!")
    print(f"=" * 60)
    print(f"Saved {len(profiles)} class profiles to {profiles_path}")
    print(f"Profile file can be used by detect.py with --profiles-input flag")


if __name__ == "__main__":
    main()
