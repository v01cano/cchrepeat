import os
import random
from datetime import datetime
from collections import defaultdict
from typing import Dict, List, Optional, Set, Tuple

import dgl
import networkx as nx
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from dgl.nn.pytorch.conv import SAGEConv
from tqdm import tqdm
import config
from utils.embedding_util import normalize_label, extract_dst_port, extract_src_port, file_masks, preprocess_node_features
import models

# 接收CLI args参数
cli_args = config.get_runtime_required_args()
DEFAULT_MAX_PAIRS_PER_NODE = config.DEFAULT_MAX_PAIRS_PER_NODE
if "optc" in cli_args.dataset:
    include_edge_type = config.INCLUDE_EDGE_TYPE_OPTC
    rel2vec = config.REL2ID_OPTC
else:
    include_edge_type = config.INCLUDE_EDGE_TYPE
    rel2vec = config.REL2ID

def _build_embedding_cache_payload(
    G_nx: nx.MultiDiGraph,
    embeddings: torch.Tensor,
    graph_name: str,
    metadata: Dict,
) -> Dict:
    emb_cpu = embeddings.detach().cpu()
    nodes = []
    for idx, (node_id, data) in enumerate(G_nx.nodes(data=True)):
        node_uuid = data.get("node_uuid") or str(node_id)
        nodes.append(
            {
                "node_uuid": node_uuid,
                "node_type": data.get("node_type"),
                "label": data.get("label"),
                "embedding": emb_cpu[idx].tolist(),
            }
        )
    return {
        "graph_name": graph_name,
        "nodes": nodes,
        "metadata": metadata,
    }


def export_graph_embeddings(
    model: nn.Module,
    graph_paths: List[str],
    output_dir: str,
    feature_config: Dict,
    device: Optional[torch.device] = None,
) -> None:
    if not graph_paths:
        print("No graphs provided for embedding export.")
        return
    os.makedirs(output_dir, exist_ok=True)
    device = device or next(model.parameters()).device
    model.eval()
    print(f"\nExporting embeddings to: {output_dir}")

    metadata_base = {
        "dataset": cli_args.dataset,
        "model_name": cli_args.model_name,
        "model_path": config.get_contrast_model_path(cli_args),
        "feature_config": feature_config,
        "created_at": datetime.now().isoformat(),
    }

    for idx, graph_path in enumerate(graph_paths, start=1):
        graph_name = os.path.basename(graph_path)
        try:
            G_raw = torch.load(graph_path, weights_only=False)
            mapping = {node: i for i, node in enumerate(G_raw.nodes())}
            G_nx = nx.relabel_nodes(G_raw, mapping, copy=True)

            node_features = preprocess_node_features(
                G_nx,
                use_time_feat=feature_config["use_time_feat"],
                use_w2v=feature_config["use_w2v"],
                use_out_feat=feature_config["use_out_feat"],
                use_in_feat=feature_config["use_in_feat"],
                use_out_stat=feature_config["use_out_stat"],
                use_in_stat=feature_config["use_in_stat"],
                use_laplacian_pe=feature_config["use_laplacian_pe"],
                k_pe=feature_config["k_pe"],
                use_stat_feat=feature_config["use_stat_feat"],
            )
            G_dgl = dgl.from_networkx(G_nx)
            G_dgl.ndata["feat"] = node_features

            graph_gpu = G_dgl.to(device)
            with torch.no_grad():
                embeddings = model(graph_gpu, graph_gpu.ndata["feat"])
                embeddings = F.normalize(embeddings, dim=1)

            metadata = dict(metadata_base)
            metadata["graph_name"] = graph_name
            metadata["num_nodes"] = int(G_nx.number_of_nodes())
            metadata["embedding_dim"] = int(embeddings.shape[1])

            payload = _build_embedding_cache_payload(G_nx, embeddings, graph_name, metadata)
            output_path = os.path.join(output_dir, f"{graph_name}.pt")
            torch.save(payload, output_path)
            print(f"  [{idx}/{len(graph_paths)}] Saved {graph_name} -> {output_path}")

            del graph_gpu, embeddings
            if device.type == "cuda":
                torch.cuda.empty_cache()
        except Exception as exc:
            print(f"  Failed to export {graph_name}: {exc}")


def split_graph_datasets(folder_path: str, train_ratio: float = 0.8, val_ratio: float = 0.1,
                         test_ratio: float = 0.1, seed: int = 42) -> Tuple[List[str], List[str], List[str]]:
    random.seed(seed)
    files = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    random.shuffle(files)
    total = len(files)
    train_end = int(total * train_ratio)
    val_end = train_end + int(total * val_ratio)
    return files[:train_end], files[train_end:val_end], files[val_end:]

def graph_datasets(days: List[int], seed: int = 42) -> List[str]:
    """
    从graph目录加载指定日期的图文件
    图文件直接存储为: graph/graph_3, graph/graph_4, ...
    """
    random.seed(seed)
    files = []
    for day in days:
        graph_file = os.path.join(config.get_graph_path(cli_args), f'graph_{day}')
        # graph_file = os.path.join(graph_parent_path, args.dataset, f'graph_{day}')
        # graph_file = f'graphs/{args.dataset}/graph_{day}'
        if os.path.exists(graph_file):
            files.append(graph_file)
        else:
            print(f"Warning: Graph file not found: {graph_file}")
    random.shuffle(files)
    return files

def preprocess_edge_features(G_nx: nx.MultiDiGraph, rel2vec: Dict[str, int]) -> torch.Tensor:
    edge_features = []
    for _, _, _, data in G_nx.edges(keys=True, data=True):
        one_hot = [0] * len(rel2vec)
        label = data.get('label')
        if label in rel2vec:
            one_hot[rel2vec[label] - 1] = 1
        edge_features.append(one_hot)
    if not edge_features:
        return torch.zeros((0, len(rel2vec)))
    return torch.tensor(edge_features, dtype=torch.float32)

def build_similarity_groups_cmd(
    G_nx: nx.MultiDiGraph,
) -> Dict[str, List[int]]:
    groups: Dict[str, List[int]] = defaultdict(list)
    for node_id, data in tqdm(G_nx.nodes(data=True), desc="Processing nodes", unit="node"):
        node_type = data.get('node_type', '').lower()
        label = normalize_label(data.get('label'))
        if node_type == 'subject':
            if label and label.lower() == 'none':
                continue
            key = f'subject::{label}'
            groups[key].append(node_id)
        elif node_type == 'netflow':
            dst_port = extract_dst_port(label)
            src_port = extract_src_port(label)
            if not dst_port or not src_port or int(src_port) == -1:
                continue
            if int(src_port) < int(dst_port):
                key = f'netflow::{src_port}'
            else:
                key = f'netflow::{dst_port}'
            groups[key].append(node_id)
        elif node_type == 'file':
            if label and label.lower() != 'none':
                # file_name = os.path.basename(label)
                if label.startswith("/"):
                    file_base = label.split("/")[1]
                else:
                    continue
                key = f'file::/{file_base}'
                groups[key].append(node_id)
    return groups

def build_similarity_groups_path(
    G_nx: nx.MultiDiGraph,
) -> Dict[str, List[int]]:
    groups: Dict[str, List[int]] = defaultdict(list)
    for node_id, data in tqdm(G_nx.nodes(data=True), desc="Processing nodes", unit="node"):
        node_type = data.get('node_type', '').lower()
        label = normalize_label(data.get('label'))
        if node_type == 'subject':
            if label and label.lower() == 'none':
                continue
            file_name = os.path.basename(label)
            key = f'subject::{file_name}'
            groups[key].append(node_id)
        elif node_type == 'netflow':
            dst_port = extract_dst_port(label)
            src_port = extract_src_port(label)
            if not dst_port or not src_port or int(src_port) == -1:
                continue
            if int(src_port) < int(dst_port):
                key = f'netflow::{src_port}'
            else:
                key = f'netflow::{dst_port}'
            groups[key].append(node_id)
        elif node_type == 'file':
            if label and label.lower() != 'none':
                # file_name = os.path.basename(label)
                if label.startswith("/"):
                    file_base = label.split("/")[1]
                else:
                    continue
                key = f'file::/{file_base}'
                groups[key].append(node_id)
    return groups

def build_similarity_groups(
    G_nx: nx.MultiDiGraph,
) -> Dict[str, List[int]]:
    if "optc" in cli_args.dataset or "theia" in cli_args.dataset:
        return build_similarity_groups_path(G_nx)
    else:
        return build_similarity_groups_cmd(G_nx)

def build_similarity_pairs(
    G_nx: nx.MultiDiGraph,
    max_pairs_per_node: int = DEFAULT_MAX_PAIRS_PER_NODE,
    seed: Optional[int] = None,
) -> Set[Tuple[int, int]]:
    '''Generate capped positive node pairs based on heuristic grouping.'''
    rng = random.Random(seed)
    groups = build_similarity_groups(G_nx)
    
    pair_set: Set[Tuple[int, int]] = set()
    # for members in groups.values():
    for members in tqdm(groups.values(), desc="Processing groups", unit="group"):
        uniq = list(dict.fromkeys(members))
        if len(uniq) < 2:
            continue
        # rng.shuffle(uniq)
        for idx, anchor in enumerate(uniq):
            candidates = uniq[:idx] + uniq[idx + 1:]
            if not candidates:
                continue
            rng.shuffle(candidates)
            limit = min(max_pairs_per_node, len(candidates))
            for partner in candidates[:limit]:
                if anchor != partner:
                    pair_set.add(tuple(sorted((anchor, partner))))
    return pair_set


def load_and_preprocess_graph(
    graph_path: str,
    use_time_feat: bool,
    use_w2v: bool,
    use_out_feat: bool,
    use_in_feat: bool,
    use_out_stat: bool,
    use_in_stat: bool,
    use_laplacian_pe: bool,
    k_pe: int = 8,
    max_pairs_per_node: int = DEFAULT_MAX_PAIRS_PER_NODE,
    seed: Optional[int] = None,
    use_stat_feat: bool = False,
) -> Dict:
    '''Load a graph, build capped positive pairs, and keep tensors on CPU.'''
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
    node_types = [config.NODETYPE2ID.get(data.get('node_type', '').lower(), -1) for _, data in G_nx.nodes(data=True)]
    labels = torch.tensor(node_types, dtype=torch.long)

    pos_pair_set = build_similarity_pairs(G_nx, max_pairs_per_node=max_pairs_per_node, seed=seed)
    if pos_pair_set:
        pos_pairs = torch.tensor(list(pos_pair_set), dtype=torch.long)
    else:
        pos_pairs = torch.empty((0, 2), dtype=torch.long)

    G_dgl = dgl.from_networkx(G_nx, edge_attrs=None)
    G_dgl.ndata['feat'] = node_features
    G_dgl.ndata['node_type'] = labels

    edge_features = preprocess_edge_features(G_nx, rel2vec)
    if edge_features.numel() > 0 and edge_features.shape[0] == G_dgl.num_edges():
        G_dgl.edata['feat'] = edge_features
    
    # 添加自环（只执行一次，避免训练时重复添加）
    G_dgl = dgl.add_self_loop(G_dgl)

    return {'graph': G_dgl, 'pos_pairs': pos_pairs, 'name': graph_path}


def _sample_negative_indices(
    num_nodes: int,
    anchors: torch.Tensor,
    positives: torch.Tensor,
    negatives_per_pos: int,
) -> torch.Tensor:
    '''Sample negative node indices while avoiding anchors/positives.'''
    device = anchors.device
    neg_indices = torch.randint(0, num_nodes, (anchors.shape[0], negatives_per_pos), device=device)
    invalid_mask = (neg_indices == anchors.unsqueeze(1)) | (neg_indices == positives.unsqueeze(1))
    attempts = 0
    while invalid_mask.any() and attempts < 5:
        resample = torch.randint(0, num_nodes, (int(invalid_mask.sum().item()),), device=device)
        neg_indices[invalid_mask] = resample
        invalid_mask = (neg_indices == anchors.unsqueeze(1)) | (neg_indices == positives.unsqueeze(1))
        attempts += 1
    if invalid_mask.any():
        fallback = (anchors.unsqueeze(1).expand_as(neg_indices)[invalid_mask] + 1) % num_nodes
        neg_indices[invalid_mask] = fallback
    return neg_indices


def info_nce_loss(
    embeddings: torch.Tensor,
    pos_pairs: torch.Tensor,
    temperature: float = 0.2,
    negatives_per_pos: int = 64,
) -> torch.Tensor:
    '''Node-level InfoNCE with sampled negatives per positive pair.'''
    if pos_pairs.numel() == 0:
        return torch.tensor(0.0, device=embeddings.device)
    z = F.normalize(embeddings, dim=1)
    anchors = pos_pairs[:, 0]
    positives = pos_pairs[:, 1]
    anchor_emb = z[anchors]
    pos_emb = z[positives]
    pos_logits = (anchor_emb * pos_emb).sum(dim=1, keepdim=True) / temperature
    neg_indices = _sample_negative_indices(z.shape[0], anchors, positives, negatives_per_pos)
    neg_emb = z[neg_indices.reshape(-1)].view(anchors.shape[0], negatives_per_pos, -1)
    neg_logits = (anchor_emb.unsqueeze(1) * neg_emb).sum(dim=2) / temperature
    logits = torch.cat([pos_logits, neg_logits], dim=1)
    labels = torch.zeros(logits.shape[0], dtype=torch.long, device=embeddings.device)
    return F.cross_entropy(logits, labels)

def train_contrastive(
    model: nn.Module,
    dataset: List[Dict],
    num_epochs: int = 200,
    lr: float = 5e-4,
    temperature: float = 0.2,
    pos_batch_size: int = 2048,
    negatives_per_pos: int = 64,
    device: Optional[torch.device] = None,
) -> None:
    print(f"\n" + "="*70)
    print("Training Configuration:")
    print("="*70)
    print(f"  Epochs: {num_epochs}")
    print(f"  Learning rate: {lr}")
    print(f"  Temperature: {temperature}")
    print(f"  Pos batch size: {pos_batch_size}")
    print(f"  Negatives per pos: {negatives_per_pos}")
    optimizer = optim.Adam(model.parameters(), lr=lr)
    device = device or torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
    for epoch in range(num_epochs):
        random.shuffle(dataset)
        total_loss = 0.0
        steps = 0
        for sample in dataset:
            pos_pairs = sample['pos_pairs']
            if pos_pairs.numel() == 0:
                continue
            graph = sample['graph']
            # 自环已在预处理阶段添加，无需重复添加
            graph_gpu = graph.to(device)
            for start in range(0, pos_pairs.shape[0], pos_batch_size):
                batch_pairs = pos_pairs[start:start + pos_batch_size].to(device)
                optimizer.zero_grad()
                embeddings = model(graph_gpu, graph_gpu.ndata['feat'])
                loss = info_nce_loss(embeddings, batch_pairs, temperature=temperature, negatives_per_pos=negatives_per_pos)
                loss.backward()
                optimizer.step()
                total_loss += loss.item()
                steps += 1
            del graph_gpu
        # 每个epoch结束后清理一次内存（而不是每个图）
        if device.type == 'cuda':
            torch.cuda.empty_cache()
        if steps == 0:
            print(f'Epoch {epoch + 1}/{num_epochs}: skipped (no positive pairs).')
            continue
        if (epoch + 1) % 20 == 0 or epoch == 0:
            print(f'Epoch {epoch + 1}/{num_epochs} - Contrastive loss: {total_loss / steps:.4f}')


def evaluate_similarity(
    model: nn.Module,
    dataset: List[Dict],
    samples_per_graph: int = 1024,
    device: Optional[torch.device] = None,
) -> Tuple[float, float]:
    model.eval()
    device = device or next(model.parameters()).device
    pos_scores, neg_scores = [], []
    with torch.no_grad():
        for sample in dataset:
            pos_pairs = sample['pos_pairs']
            if pos_pairs.numel() == 0:
                continue
            graph_gpu = sample['graph'].to(device)
            embeddings = F.normalize(model(graph_gpu, graph_gpu.ndata['feat']), dim=1)
            num_pairs = min(samples_per_graph, pos_pairs.shape[0])
            idx = torch.randperm(pos_pairs.shape[0])[:num_pairs]
            chosen = pos_pairs[idx].to(device)
            pos_sim = (embeddings[chosen[:, 0]] * embeddings[chosen[:, 1]]).sum(dim=1)
            pos_scores.append(pos_sim.mean().item())
            num_neg = chosen.shape[0]
            if embeddings.shape[0] > 1 and num_neg > 0:
                neg_i = torch.randint(0, embeddings.shape[0], (num_neg,), device=device)
                neg_j = torch.randint(0, embeddings.shape[0], (num_neg,), device=device)
                mask = neg_i != neg_j
                if mask.any():
                    neg_sim = (embeddings[neg_i[mask]] * embeddings[neg_j[mask]]).sum(dim=1)
                    if neg_sim.numel() > 0:
                        neg_scores.append(neg_sim.mean().item())
            del graph_gpu
            if device.type == 'cuda':
                torch.cuda.empty_cache()
    avg_pos = float(np.mean(pos_scores)) if pos_scores else float('nan')
    avg_neg = float(np.mean(neg_scores)) if neg_scores else float('nan')
    print(f'Avg positive cosine similarity: {avg_pos:.4f}')
    print(f'Avg negative cosine similarity: {avg_neg:.4f}')
    model.train()
    return avg_pos, avg_neg


def main(
    mode,
    model_name,
    use_time_feat,
    use_w2v,
    use_out_feat,
    use_in_feat,
    use_out_stat,
    use_in_stat,
    use_laplacian_pe,
    k_pe,
    num_layers,
    num_heads,
    use_stat_feat = False,
):
    """
    主训练函数
    
    参数:
        mode: 'train' 或 'eval'
        model_name: 模型名
        use_time_feat: 是否使用时间间隔特征
        use_w2v: 是否使用Word2Vec特征
        use_out_feat: 是否使用出边统计特征
        use_in_feat: 是否使用入边统计特征
        use_stat_feat: 是否使用节点交互统计特征
        use_laplacian_pe: 是否使用拉普拉斯位置编码
        num_layers: GNN层数
        k_pe: 拉普拉斯PE维度
        num_heads: GAT模型的注意力头数
    """
    device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
    print(f"Device: {device}")
    
    print(f"\n" + "="*70)
    print("Feature Configuration:")
    print("="*70)
    print(f"  Time features: {'Enabled' if use_time_feat else 'Disabled'}")
    print(f"  Word2Vec features: {'Enabled' if use_w2v else 'Disabled'}")
    print(f"  Out-edge stats: {'Enabled' if use_out_feat else 'Disabled'}")
    print(f"  In-edge stats: {'Enabled' if use_in_feat else 'Disabled'}")
    print(f"  Out-neighbor stats: {'Enabled' if use_out_stat else 'Disabled'}")
    print(f"  In-neighbor stats: {'Enabled' if use_in_stat else 'Disabled'}")
    print(f"  Stat features: {'Enabled' if use_stat_feat else 'Disabled'}")
    print(f"  Laplacian PE: {'Enabled' if use_laplacian_pe else 'Disabled'}")
    
    dataset_config = config.DATASET_DEFAULT_CONFIG[cli_args.dataset]
    
    # Demo mode: use limited graphs for quick testing
    if hasattr(cli_args, 'demo_mode') and cli_args.demo_mode:
        print(f"\n" + "="*70)
        print("DEMO MODE ENABLED")
        print("="*70)
        print(f"  Training graphs: {cli_args.demo_train_limit}")
        print(f"  Testing graphs: {cli_args.demo_test_limit}")
        print("="*70)
        
        # Use first few days for demo
        train_days = dataset_config['train_days'][:cli_args.demo_train_limit]
        val_days = dataset_config['val_days'][:cli_args.demo_test_limit] if dataset_config['val_days'] else []
        test_days = dataset_config['test_days'][:cli_args.demo_test_limit] if dataset_config['test_days'] else []
    else:
        train_days = dataset_config['train_days']
        val_days = dataset_config['val_days']
        test_days = dataset_config['test_days']
    
    train_names = graph_datasets(train_days)
    val_names = graph_datasets(val_days)
    test_names = graph_datasets(test_days)
    
    print(f"\nDataset summary:")
    print(f"  Train files: {len(train_names)}")
    print(f"  Val files: {len(val_names)}")
    print(f"  Test files: {len(test_names)}")
    
    if not train_names:
        print("\nNo graph files found!")
        print("Please run struct to generate graph files first.")
        return None

    def _load_subset(paths: List[str], limit: Optional[int]):
        if not paths:
            return []
        subset = paths if limit is None else paths[:limit]
        print(f"\nLoading {len(subset)} graphs...")
        graphs = []
        for p in subset:
            try:
                g = load_and_preprocess_graph(
                    p,
                    use_time_feat=use_time_feat,
                    use_w2v=use_w2v,
                    use_out_feat=use_out_feat,
                    use_in_feat=use_in_feat,
                    use_out_stat=use_out_stat,
                    use_in_stat=use_in_stat,
                    use_laplacian_pe=use_laplacian_pe,
                    k_pe=k_pe,
                    max_pairs_per_node=DEFAULT_MAX_PAIRS_PER_NODE,
                    seed=42,
                    use_stat_feat=use_stat_feat,
                )
                graphs.append(g)
                print(f"  Loaded: {os.path.basename(p)}")
            except Exception as e:
                print(f"  Failed to load {p}: {e}")
        return graphs

    print("\n" + "="*70)
    print(f"[{cli_args.dataset}] Loading training graphs...")
    print("="*70)
    train_graphs = _load_subset(train_names, limit=1000000)
    
    if not train_graphs:
        print("\nNo graphs loaded successfully!")
        return None
    
    val_graphs = _load_subset(val_names, limit=None) if val_names else []

    available_train = [g for g in train_graphs if g['pos_pairs'].numel() > 0]
    if not available_train:
        print('\nNo positive similarity pairs found in training split.')
        print('Please check the build_similarity_pairs function.')
        return None
    
    print(f"\nGraphs with positive pairs: {len(available_train)}/{len(train_graphs)}")

    # 获取特征维度
    in_feats = available_train[0]['graph'].ndata['feat'].shape[1]
    hidden_dim = 128
    embedding_dim = 64
    
    print(f"\n" + "="*70)
    print("Model Configuration:")
    print("="*70)
    print(f"  Model name: {model_name}")
    print(f"  Input features: {in_feats} dims")
    feature_breakdown = []
    if use_time_feat:
        feature_breakdown.append("time=3")
    if use_w2v:
        feature_breakdown.append("w2v=32")
    if use_out_feat:
        feature_breakdown.append(f"out={len(rel2vec)}")
    if use_in_feat:
        feature_breakdown.append(f"in={len(rel2vec)}")
    if use_out_stat:
        feature_breakdown.append(f"out_stat={len(rel2vec)}")
    if use_in_stat:
        feature_breakdown.append(f"in_stat={len(rel2vec)}")
    if use_stat_feat:
        feature_breakdown.append("stat=6")
    if use_laplacian_pe:
        feature_breakdown.append("lap_pe=8")
    if feature_breakdown:
        print(f"    ({' + '.join(feature_breakdown)})")
    print(f"  Hidden size: {hidden_dim}")
    print(f"  Embedding size: {embedding_dim}")
    print(f"  Number of layers: {num_layers}")
    print(f"  Number of heads (if GAT): {num_heads}")
    
    # 创建模型
    model = models.get_model(model_name, in_feats, hidden_dim, embedding_dim, num_layers=num_layers, num_heads=num_heads).to(device)
    total_params = sum(p.numel() for p in model.parameters())
    print(f"  Total parameters: {total_params:,}")
    
    if mode == 'train':
        train_contrastive(
            model,
            available_train,
            num_epochs=100,
            lr=5e-5,
            temperature=0.2,
            pos_batch_size=16384,
            negatives_per_pos=32,
            device=device,
        )
        
        # 保存模型
        model_path = config.get_contrast_model_path(cli_args)
        torch.save(model.state_dict(), model_path)
        print(f'\nModel saved to: {model_path}')

        # 可选：导出本地嵌入缓存
        if getattr(cli_args, "export_embeddings", False):
            graph_paths = list(dict.fromkeys(train_names + val_names + test_names))
            export_graph_embeddings(
                model=model,
                graph_paths=graph_paths,
                output_dir=config.get_embedding_cache_path(cli_args),
                feature_config={
                    "use_time_feat": use_time_feat,
                    "use_w2v": use_w2v,
                    "use_out_feat": use_out_feat,
                    "use_in_feat": use_in_feat,
                    "use_out_stat": use_out_stat,
                    "use_in_stat": use_in_stat,
                    "use_stat_feat": use_stat_feat,
                    "use_laplacian_pe": use_laplacian_pe,
                    "k_pe": k_pe,
                },
                device=device,
            )
        
        # 评估
        if val_graphs:
            print(f"\n" + "="*70)
            print("Validation Evaluation:")
            print("="*70)
            evaluate_similarity(model, val_graphs, samples_per_graph=1024, device=device)
    else:
        # 加载已训练的模型
        model_path = config.get_contrast_model_path(cli_args)
        if os.path.exists(model_path):
            model.load_state_dict(torch.load(model_path))
            model.eval()
            print(f'Model loaded from: {model_path}')
        else:
            print(f'Model file not found: {model_path}')
            return None
    
    return model

if __name__ == '__main__':
    if not os.path.exists(config.get_contrast_model_path(cli_args).rsplit('/', 1)[0]):
        os.makedirs(config.get_contrast_model_path(cli_args).rsplit('/', 1)[0])

    _ = main(
        'train', 
        cli_args.model_name,
        use_time_feat = cli_args.use_time_feat, 
        use_w2v = cli_args.use_w2v,
        use_out_feat = cli_args.use_out_feat, 
        use_in_feat = cli_args.use_in_feat,
        use_out_stat = cli_args.use_out_stat,
        use_in_stat = cli_args.use_in_stat,
        use_laplacian_pe = cli_args.use_laplacian_pe, 
        k_pe = cli_args.k_pe,
        num_layers = cli_args.num_layers,
        use_stat_feat = cli_args.use_stat_feat,
        num_heads = cli_args.num_heads
    )
