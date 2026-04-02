"""
train.py - 训练阶段：从Neo4j数据库构建类画像并保存到本地文件

职责：
1. 从Neo4j批量获取训练图的节点嵌入
2. 构建类画像（超球面中心和半径）
3. （可选）层次化检测：对类画像聚类，构建功能簇级画像
4. 保存画像到本地JSON文件，供detect.py快速加载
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
        payload = torch.load(cache_path)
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


# ========== 层次化聚类 ==========

def cluster_class_profiles(
    profiles: Dict[str, Dict],
    n_clusters: Optional[int] = None,
) -> Tuple[Dict[str, int], int]:
    """
    仅对subject类画像的质心向量进行层次聚类(Agglomerative Clustering)，发现功能簇。
    file和netflow类不参与聚类。
    返回: (class_to_cluster映射, 实际簇数)  仅包含subject类的映射
    """
    from sklearn.cluster import AgglomerativeClustering
    from sklearn.metrics import silhouette_score

    # 只筛选subject类
    subject_keys = sorted([k for k in profiles.keys() if k.startswith("subject::")])
    if len(subject_keys) <= 2:
        return {k: 0 for k in subject_keys}, 1

    centers = np.array([profiles[k]["center"] for k in subject_keys], dtype=np.float32)

    if n_clusters is None:
        # 层次聚类 + silhouette score自动选最佳簇数
        max_k = min(len(subject_keys) - 1, 20)
        best_k = 2
        best_score = -1.0
        for k in range(2, max_k + 1):
            ac = AgglomerativeClustering(n_clusters=k, linkage='ward')
            labels = ac.fit_predict(centers)
            score = silhouette_score(centers, labels)
            if score > best_score:
                best_score = score
                best_k = k
        n_clusters = best_k
        print(f"Auto-selected {n_clusters} clusters (silhouette={best_score:.4f})")
    else:
        n_clusters = min(n_clusters, len(subject_keys) - 1)

    ac = AgglomerativeClustering(n_clusters=n_clusters, linkage='ward')
    labels = ac.fit_predict(centers)
    class_to_cluster = {k: int(labels[i]) for i, k in enumerate(subject_keys)}
    return class_to_cluster, n_clusters


def build_cluster_profiles(
    class_vectors: Dict[str, List[np.ndarray]],
    class_to_cluster: Dict[str, int],
    outlier_percent: float,
) -> Dict[int, Dict]:
    """
    基于聚类结果构建簇级画像（超球面中心和半径）
    仅处理subject类（class_to_cluster中只包含subject类的映射）
    """
    # 按簇聚合所有subject类的原始向量
    cluster_vecs: Dict[int, List[np.ndarray]] = defaultdict(list)
    cluster_class_keys: Dict[int, List[str]] = defaultdict(list)
    for class_key, cluster_id in class_to_cluster.items():
        if class_key in class_vectors:
            cluster_vecs[cluster_id].extend(class_vectors[class_key])
            cluster_class_keys[cluster_id].append(class_key)

    quantile = 1.0 - max(0.0, min(float(outlier_percent), 100.0)) / 100.0
    quantile = min(max(quantile, 0.0), 1.0)

    cluster_profiles: Dict[int, Dict] = {}
    for cluster_id, vecs in tqdm(cluster_vecs.items(), desc="Building cluster profiles"):
        if not vecs:
            continue
        stacked = np.vstack(vecs)
        center = stacked.mean(axis=0)
        distances = np.linalg.norm(stacked - center, axis=1)
        radius = float(np.quantile(distances, quantile)) if distances.size > 0 else 0.0
        cluster_profiles[cluster_id] = {
            "center": center.astype(float).tolist(),
            "radius": max(radius, 0.0),
            "count": int(stacked.shape[0]),
            "member_classes": sorted(cluster_class_keys[cluster_id]),
        }
    return cluster_profiles


def save_profiles(
    profiles: Dict[str, Dict],
    graph_names: List[str],
    output_path: Path,
    metadata: Dict = None,
    class_to_cluster: Dict[str, int] = None,
    cluster_profiles: Dict = None,
) -> None:
    """保存类画像到JSON文件，可选保存层次化聚类信息"""
    payload = {
        "train_graphs": graph_names,
        "profiles": profiles,
    }
    if metadata:
        payload["metadata"] = metadata
    if class_to_cluster is not None:
        payload["class_to_cluster"] = class_to_cluster
    if cluster_profiles is not None:
        # JSON key 必须是字符串
        payload["cluster_profiles"] = {str(k): v for k, v in cluster_profiles.items()}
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

    # ===== 层次化聚类（可选） =====
    c2c = None
    c_profiles = None
    if cli_args.use_hierarchical:
        print(f"\n{'=' * 60}")
        print(f"Hierarchical Mode - Clustering Class Profiles")
        print(f"{'=' * 60}")
        c2c, actual_k = cluster_class_profiles(profiles, cli_args.n_clusters)
        print(f"Clustered {len(profiles)} classes into {actual_k} functional clusters")

        # 打印每个簇的成员
        from collections import Counter
        cluster_counts = Counter(c2c.values())
        for cid in sorted(cluster_counts.keys()):
            members = [k for k, v in c2c.items() if v == cid]
            print(f"  Cluster {cid} ({len(members)} classes): {members[:5]}{'...' if len(members) > 5 else ''}")

        c_profiles = build_cluster_profiles(
            vectors, c2c, cli_args.cluster_outlier_percent
        )
        print(f"Built {len(c_profiles)} cluster-level profiles")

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
        "hierarchical": bool(cli_args.use_hierarchical),
    }
    if cli_args.use_hierarchical:
        metadata["n_clusters"] = actual_k
        metadata["cluster_outlier_percent"] = cli_args.cluster_outlier_percent

    print(f"Saving class profiles to {profiles_path} ...")
    save_profiles(profiles, train_graphs, profiles_path, metadata,
                  class_to_cluster=c2c, cluster_profiles=c_profiles)

    print(f"{'=' * 60}")
    print(f"Training Complete!")
    print(f"{'=' * 60}")
    print(f"Saved {len(profiles)} class profiles to {profiles_path}")
    if cli_args.use_hierarchical:
        print(f"Includes {len(c_profiles)} cluster-level profiles for hierarchical detection")


if __name__ == "__main__":
    main()
