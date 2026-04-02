"""
detect.py - 检测阶段：加载预训练画像，对目标图进行异常检测

职责：
1. 加载train.py生成的类画像文件
2. 从Neo4j获取目标图的节点和边
3. 执行异常检测（支持邻居一致性检查）
4. 输出检测结果
"""

import csv
import json
import math
import os
import time
import threading
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import faiss
import numpy as np
import psutil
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


# ========== 画像加载 ==========

def load_profiles(profiles_path: Path) -> Tuple[Dict[str, Dict], List[str], Dict]:
    """
    加载预训练的类画像文件
    返回: (profiles, train_graphs, metadata)
    """
    if not profiles_path.exists():
        raise FileNotFoundError(f"Profiles file not found: {profiles_path}")
    
    with profiles_path.open("r", encoding="utf-8") as f:
        payload = json.load(f)
    
    profiles = payload.get("profiles", {})
    train_graphs = payload.get("train_graphs", [])
    metadata = payload.get("metadata", {})
    
    return profiles, train_graphs, metadata


def build_faiss_index(profiles: Dict[str, Dict]) -> Tuple[faiss.IndexFlatL2, List[str]]:
    """从画像构建FAISS索引"""
    if not profiles:
        raise ValueError("No class profiles available to build FAISS index.")
    keys = sorted(profiles.keys())
    centers = np.array([profiles[key]["center"] for key in keys], dtype=np.float32)
    index = faiss.IndexFlatL2(centers.shape[1])
    index.add(centers)
    return index, keys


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
    result: Dict[str, List[Dict]] = defaultdict(list)
    for graph_name in graph_names:
        cache_path = cache_dir / f"{graph_name}.pt"
        if not cache_path.exists():
            print(f"Warning: Embedding cache not found, skipping: {cache_path}")
            continue
        payload = torch.load(cache_path, weights_only=False)
        nodes = payload.get("nodes", [])
        result[graph_name] = nodes
    return result

# ========== 性能监测 ==========

class PerformanceMonitor:
    """监测检测过程的CPU和内存使用情况"""
    
    def __init__(self):
        self.process = psutil.Process()
        self.cpu_count = psutil.cpu_count()  # 获取CPU核心数
        self.monitoring = False
        self.peak_cpu_percent = 0.0
        self.peak_memory_mb = 0.0
        self.monitor_thread = None
    
    def _monitor_loop(self):
        """后台监测循环"""
        while self.monitoring:
            try:
                # CPU使用率（过去1秒的平均值），归一化到0-100%
                cpu = self.process.cpu_percent(interval=0.1) / self.cpu_count
                self.peak_cpu_percent = max(self.peak_cpu_percent, cpu)
                
                # 内存使用（RSS: Resident Set Size）
                mem_info = self.process.memory_info()
                memory_mb = mem_info.rss / (1024 * 1024)
                self.peak_memory_mb = max(self.peak_memory_mb, memory_mb)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                break
            time.sleep(0.1)  # 每100ms采样一次
    
    def start(self):
        """开始监测"""
        self.monitoring = True
        self.peak_cpu_percent = 0.0
        self.peak_memory_mb = 0.0
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def stop(self):
        """停止监测"""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=1.0)
    
    def get_stats(self) -> Dict:
        """获取统计信息"""
        return {
            "peak_cpu_percent": self.peak_cpu_percent,
            "peak_memory_mb": self.peak_memory_mb,
        }

# ========== 检测逻辑 ==========
def classify_nodes(
    nodes: List[Dict],
    index: faiss.IndexFlatL2,
    class_keys: List[str],
    graph_name: str,
    profiles: Dict[str, Dict],
    center_cache: Dict[str, np.ndarray],
) -> List[Dict]:
    """
    分类节点，基于 (distance / radius - 1) 的异常分数判定异常
    """
    results: List[Dict] = []
    if not class_keys:
        return results
    
    for node in nodes:
        embedding = node.get("embedding")
        if not embedding:
            continue
        
        vec = to_vector(embedding)
        node_uuid = node.get("node_uuid") or ""
        actual_class = derive_class_key(node.get("node_type"), node.get("label"))
        
        # 使用FAISS找到最近的类中心
        distances, indices = index.search(vec.reshape(1, -1), 1)
        nearest_idx = int(indices[0][0])
        predicted_class = class_keys[nearest_idx]
        
        # 如果actual_class不在画像中，直接标记为异常（未知类）
        if actual_class and actual_class not in profiles:
            result = "anomaly"
            distance = float("inf")
            radius = float("nan")
            anomaly_score = None
        else:
            # 使用actual_class的画像进行判定
            reference_class = actual_class if actual_class else predicted_class
            profile = profiles.get(reference_class)
            
            if profile and reference_class in center_cache:
                center_vec = center_cache[reference_class]
                distance = float(np.linalg.norm(vec - center_vec))
                radius = float(profile.get("radius", 0.0))
                if radius <= 0:
                    anomaly_score = float("inf")
                else:
                    anomaly_score = distance / radius - 1.0
                result = "anomaly" if anomaly_score > 0 else "normal"
            else:
                distance = float("inf")
                radius = float("nan")
                anomaly_score = None
                result = "anomaly"
        
        results.append({
            "graph_name": graph_name,
            "node_uuid": node_uuid,
            "node_type": node.get("node_type") or "",
            "label": node.get("label") or "",
            # "expected_class": actual_class or "",
            # "predicted_class": predicted_class,
            "distance": distance,
            "radius": radius,
            "anomaly_score": anomaly_score,
            "result": result,
        })
    
    return results


# ========== 结果保存 ==========

def save_results(rows: List[Dict], normal_path: Path, anomaly_path: Path) -> None:
    if not rows:
        print("No detection rows generated; skipping CSV export.")
        return

    fieldnames = [
        "graph_name",
        "node_uuid",
        "node_type",
        "label",
        # "expected_class",
        # "predicted_class",
        "distance",
        "radius",
        "anomaly_score",
        "result",
    ]

    def _export(target_rows: List[Dict], path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            for row in target_rows:
                if row.get("anomaly_score") is None:
                    row = dict(row)
                    row["anomaly_score"] = "NA"
                writer.writerow(row)

    normals = [row for row in rows if row.get("result") == "normal"]
    anomalies = [row for row in rows if row.get("result") == "anomaly"]
    _export(normals, normal_path)
    _export(anomalies, anomaly_path)


# ========== 主函数 ==========

def main() -> None:
    # 确定目标图
    if cli_args.detect_days is not None:
        detect_days = cli_args.detect_days
    else:
        detect_days = config.DATASET_DEFAULT_CONFIG[cli_args.dataset]["test_days"]
    target_graphs = [f"graph_{day}" for day in detect_days]

    print(f"=" * 60)
    print(f"Detection Phase - Anomaly Detection")
    print(f"=" * 60)
    print(f"Dataset: {cli_args.dataset}")
    print(f"DB Suffix: {cli_args.db_suffix}")
    print(f"Target graphs: {', '.join(target_graphs)}")

    # 加载预训练画像
    profiles_path = Path(os.path.join(
        config.get_profiles_output_path(cli_args), 
        f"class_profiles_{cli_args.dataset}{cli_args.db_suffix}.json"
    ))
    
    print(f"Loading profiles from {profiles_path} ...")
    profiles, train_graphs, metadata = load_profiles(profiles_path)
    print(f"Loaded {len(profiles)} class profiles (trained on {len(train_graphs)} graphs)")
    if metadata:
        print(f"Training metadata: min_count={metadata.get('min_count')}, "
              f"outlier_percent={metadata.get('outlier_percent')}")

    # 构建FAISS索引
    print("Building FAISS index from class profiles...")
    index, class_keys = build_faiss_index(profiles)
    center_cache = {key: np.asarray(data["center"], dtype=np.float32) for key, data in profiles.items()}
    print(f"Built FAISS index with {len(class_keys)} class centers (dim={index.d}).")

    if cli_args.use_local_embeddings:
        cache_dir = Path(config.get_embedding_cache_path(cli_args))
        print(f"Using local embedding cache: {cache_dir}")
        print(f"Loading nodes from {len(target_graphs)} target graphs in batch...")
        target_graphs_nodes = load_cached_graph_nodes(cache_dir, target_graphs)
    else:
        driver, database = create_neo4j_driver(
            config.NEO4J_DEFAULT_CONFIG, 
            dataset_name=cli_args.dataset, 
            allow_create=False, 
            db_suffix=cli_args.db_suffix
        )
        print(f"Connected to Neo4j database: {database}")
        try:
            print(f"Fetching nodes from {len(target_graphs)} target graphs in batch...")
            target_graphs_nodes = fetch_multiple_graphs_nodes(driver, database, target_graphs)
        finally:
            driver.close()

    all_detection_rows: List[Dict] = []
    monitor = PerformanceMonitor()
    total_detection_time = 0.0

    for target_graph in tqdm(target_graphs, desc="Detecting anomalies in target graphs"):
        target_nodes = target_graphs_nodes.get(target_graph, [])
        print(f"Processing {len(target_nodes)} nodes from {target_graph}")
        
        monitor.start()
        start_time = time.perf_counter()
        
        detection_rows = classify_nodes(
            target_nodes, index, class_keys, target_graph, 
            profiles, center_cache
        )
        
        detection_time = time.perf_counter() - start_time
        monitor.stop()
        total_detection_time += detection_time
        
        anomaly_count = sum(1 for row in detection_rows if row["result"] != "normal")
        print(f"[{target_graph}] Normal: {len(detection_rows) - anomaly_count}, Anomalies: {anomaly_count}, Time: {detection_time:.2f}s")
        all_detection_rows.extend(detection_rows)
    
    perf_stats = monitor.get_stats()
    
    normal_results_path = Path(os.path.join(
        config.get_detection_output_path(cli_args), 
        f"detection_results_{cli_args.dataset}{cli_args.db_suffix}_normal.csv"
    ))
    anomaly_results_path = Path(os.path.join(
        config.get_detection_output_path(cli_args), 
        f"detection_results_{cli_args.dataset}{cli_args.db_suffix}_anomaly.csv"
    ))
    
    print(f"Saving detection results to {config.get_detection_output_path(cli_args)} ...")
    save_results(all_detection_rows, normal_results_path, anomaly_results_path)
    
    total_anomalies = sum(1 for row in all_detection_rows if row["result"] != "normal")
    print(f"=" * 60)
    print(f"Detection Complete!")
    print(f"=" * 60)
    print(f"Processed {len(target_graphs)} graphs, {len(all_detection_rows)} nodes total.")
    print(f"Normal: {len(all_detection_rows) - total_anomalies}, Anomalies: {total_anomalies}")
    print(f"\nPerformance Statistics:")
    print(f"  Total Detection Time: {total_detection_time:.2f}s")
    print(f"  Average Time per Graph: {total_detection_time / len(target_graphs):.2f}s")
    print(f"  Average Time per Node: {total_detection_time / len(all_detection_rows) * 1000:.2f}ms")
    print(f"  Peak CPU Usage: {perf_stats['peak_cpu_percent']:.1f}%")
    print(f"  Peak Memory Usage: {perf_stats['peak_memory_mb']:.1f} MB")

if __name__ == "__main__":
    main()
