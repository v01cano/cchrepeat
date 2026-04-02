from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from sklearn.preprocessing import MinMaxScaler
import networkx as nx
import numpy as np
import torch


# From contrast.py
def normalize_label(label: Optional[str]) -> str:
    return '' if label is None else str(label).strip()


# From contrast.py
def extract_dst_port(label: str) -> Optional[str]:
    if '->' not in label:
        return None
    dst = label.split('->')[-1].strip()
    if ':' not in dst:
        return None
    return dst.split(':')[-1].strip()

# From contrast.py
def extract_src_port(label: str) -> Optional[str]:
    if '->' not in label:
        return None
    src = label.split('->')[0].strip()
    if ':' not in src:
        return None
    return src.split(':')[-1].strip()

# From contrast.py (abandon)
def file_masks(label: str) -> Tuple[Optional[str], Optional[str]]:
    if not label:
        return None, None
    label = label.strip()
    if '/' in label:
        dir_part, base_name = label.rsplit('/', 1)
        dir_mask = f"{dir_part}/*" if dir_part else '/*'
    else:
        dir_mask = None
        base_name = label
    base_mask = f"*/{base_name}" if base_name else None
    return dir_mask, base_mask


def _l2_normalize_rows(arr: np.ndarray) -> np.ndarray:
    """Row-wise L2 normalization that safely handles zero vectors."""
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return arr / norms


# From contrast.py
def compute_laplacian_positional_encoding(G_nx: nx.MultiDiGraph, k: int = 8) -> np.ndarray:
    import scipy.sparse as sp
    from scipy.sparse.linalg import eigsh

    adj_matrix = nx.adjacency_matrix(G_nx)
    n = adj_matrix.shape[0]
    degrees = np.array(adj_matrix.sum(axis=1)).flatten()
    degrees[degrees == 0] = 1
    D_inv_sqrt = sp.diags(1.0 / np.sqrt(degrees))
    identity = sp.identity(n)
    normalized_laplacian = identity - D_inv_sqrt @ adj_matrix @ D_inv_sqrt
    try:
        k_actual = min(max(k + 1, 2), max(n - 1, 2))
        if k_actual < 2:
            return np.zeros((n, k))
        eigenvalues, eigenvectors = eigsh(normalized_laplacian, k=k_actual, which='SM')
        idx = eigenvalues.argsort()
        eigenvectors = eigenvectors[:, idx]
        laplacian_pe = eigenvectors[:, 1:k + 1]
        if laplacian_pe.shape[1] < k:
            pad = np.zeros((n, k - laplacian_pe.shape[1]))
            laplacian_pe = np.concatenate([laplacian_pe, pad], axis=1)
    except Exception as exc:
        print(f"Warning: Laplacian PE fallback zeros ({exc})")
        laplacian_pe = np.zeros((n, k))
    return laplacian_pe


# From embed_v5.1.py
def preprocess_node_features(
    G_nx: nx.MultiDiGraph,
    use_time_feat: bool,
    use_w2v: bool,
    use_out_feat: bool,
    use_in_feat: bool,
    use_out_stat: bool,
    use_in_stat: bool,
    use_laplacian_pe: bool,
    k_pe: int = 8,
    use_stat_feat: bool = False,
) -> torch.Tensor:
    """Generate node feature tensor from graph attributes."""

    nodes_with_data = list(G_nx.nodes(data=True))
    if not nodes_with_data:
        raise ValueError("Graph contains no nodes; unable to build features.")

    feature_list: List[np.ndarray] = []
    dim_info: List[str] = []
    first_node_data = nodes_with_data[0][1] if nodes_with_data else {}

    if use_time_feat:
        if first_node_data and "time_feature" in first_node_data:
            time_features = np.array(
                [data["time_feature"] for _, data in nodes_with_data],
                dtype=np.float32,
            )
            scaler = MinMaxScaler()
            time_features = scaler.fit_transform(time_features)
            feature_list.append(time_features)
            dim_info.append(f"time={time_features.shape[1]}")
        else:
            print("Warning: time_feature not found on nodes; skipping time features.")

    if use_w2v:
        if first_node_data and "w2v_feature" in first_node_data:
            w2v_features = np.array(
                [data["w2v_feature"] for _, data in nodes_with_data],
                dtype=np.float32,
            )
            feature_list.append(w2v_features)
            dim_info.append(f"w2v={w2v_features.shape[1]}")
        else:
            print("Warning: w2v_feature not found on nodes; skipping Word2Vec features.")

    if use_out_feat:
        if first_node_data and "out_feature" in first_node_data:
            out_features = np.array(
                [data["out_feature"] for _, data in nodes_with_data],
                dtype=np.float32,
            )
            out_features = _l2_normalize_rows(out_features)
            feature_list.append(out_features)
            dim_info.append(f"out={out_features.shape[1]}")
            if use_out_stat and "out_stat" in first_node_data:
                out_stat_features = np.array(
                    [data.get("out_stat", []) for _, data in nodes_with_data],
                    dtype=np.float32,
                )
                if out_stat_features.size > 0:
                    out_stat_features = _l2_normalize_rows(out_stat_features)
                    feature_list.append(out_stat_features)
                    dim_info.append(f"out_stat={out_stat_features.shape[1]}")
        else:
            print("Warning: out_feature not found on nodes; skipping outgoing stats.")

    if use_in_feat:
        if first_node_data and "in_feature" in first_node_data:
            in_features = np.array(
                [data["in_feature"] for _, data in nodes_with_data],
                dtype=np.float32,
            )
            in_features = _l2_normalize_rows(in_features)
            feature_list.append(in_features)
            dim_info.append(f"in={in_features.shape[1]}")
            if use_in_stat and "in_stat" in first_node_data:
                in_stat_features = np.array(
                    [data.get("in_stat", []) for _, data in nodes_with_data],
                    dtype=np.float32,
                )
                if in_stat_features.size > 0:
                    in_stat_features = _l2_normalize_rows(in_stat_features)
                    feature_list.append(in_stat_features)
                    dim_info.append(f"in_stat={in_stat_features.shape[1]}")
        else:
            print("Warning: in_feature not found on nodes; skipping incoming stats.")
    

    if use_laplacian_pe:
        lap = compute_laplacian_positional_encoding(G_nx, k=k_pe)
        feature_list.append(lap)
        dim_info.append(f"lap_pe={k_pe}")

    if use_stat_feat:
        if first_node_data and "stat_feature" in first_node_data:
            stat_features = np.array(
                [data["stat_feature"] for _, data in nodes_with_data],
                dtype=np.float32,
            )
            stat_features = _l2_normalize_rows(stat_features)
            feature_list.append(stat_features)
            dim_info.append(f"stat={stat_features.shape[1]}")
        else:
            print("Warning: stat_feature not found on nodes; skipping statistical features.")
    
    if not feature_list:
        raise ValueError("No usable node features were found. Enable at least one valid feature block.")

    feats = np.concatenate(feature_list, axis=1)
    if dim_info:
        print(f"Built node features: {feats.shape[1]} dims ({' + '.join(dim_info)})")
    return torch.tensor(feats, dtype=torch.float32)

