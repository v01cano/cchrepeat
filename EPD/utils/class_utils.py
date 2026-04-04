"""
class_utils.py - 节点分类相关的公共工具函数

用于 train.py 和 detect.py 的共享函数
"""

from typing import Dict, List, Optional, Sequence, Tuple
import os
import numpy as np


def normalize_label(label: Optional[str]) -> str:
    """标准化节点标签"""
    return "" if label is None else str(label).strip()


def extract_dst_port(label: str) -> Optional[str]:
    """从 netflow 标签中提取目标端口"""
    if "->" not in label:
        return None
    dst = label.split("->")[-1].strip()
    if ":" not in dst:
        return None
    return dst.split(":")[-1].strip()


def extract_src_port(label: str) -> Optional[str]:
    """从 netflow 标签中提取源端口"""
    if '->' not in label:
        return None
    src = label.split('->')[0].strip()
    if ':' not in src:
        return None
    return src.split(':')[-1].strip()


def file_masks(label: str) -> Tuple[Optional[str], Optional[str]]:
    """生成文件路径的目录和文件名掩码"""
    if not label:
        return None, None
    label = label.strip()
    if "/" in label:
        dir_part, base_name = label.rsplit("/", 1)
        dir_mask = f"{dir_part}/*" if dir_part else "/*"
    else:
        dir_mask = None
        base_name = label
    base_mask = f"*/{base_name}" if base_name else None
    return dir_mask, base_mask


def derive_class_key(node_type: Optional[str], raw_label: Optional[str]) -> Optional[str]:
    """
    根据节点类型和标签生成类别键
    
    Args:
        node_type: 节点类型 (subject, netflow, file)
        raw_label: 原始标签
    
    Returns:
        类别键字符串，或 None（如果无法生成）
    """
    node_type_norm = (node_type or "").lower()
    label = normalize_label(raw_label)
    if not node_type_norm or not label:
        return None
    
    if node_type_norm == "subject":
        if label.lower() == "none":
            return None
        return f"subject::{label}"
    
    if node_type_norm == "netflow":
        dst_port = extract_dst_port(label)
        src_port = extract_src_port(label)
        if dst_port and src_port:
            try:
                sp, dp = int(src_port), int(dst_port)
            except ValueError:
                return None
            if sp == -1 or dp < sp:
                return f'netflow::{dst_port}'
            else:
                return f'netflow::{src_port}'
        return None
    
    if node_type_norm == "file":
        if label.startswith("/"):
            file_base = label.split("/")[1]
        else:
            return "none"
        return f'file::{file_base}'
    
    return None


def to_vector(embedding: Sequence[float]) -> np.ndarray:
    """将嵌入向量转换为 numpy 数组"""
    arr = np.asarray(embedding, dtype=np.float32)
    if arr.ndim != 1:
        raise ValueError("Embedding must be a 1-D sequence.")
    return arr
