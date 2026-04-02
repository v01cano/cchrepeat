import dgl
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from dgl.nn.pytorch.conv import SAGEConv, GATConv


def get_model(model_name, in_feats: int, hidden_size: int, out_feats: int, num_layers: int, num_heads: int = -1) -> nn.Module:
    if model_name == 'GraphSAGE':
        return GraphSAGEModel(in_feats, hidden_size, out_feats, num_layers)
    elif model_name == "GAT":
        return GATModel(in_feats, hidden_size, out_feats, num_layers, num_heads)
    else:
        raise ValueError(f"Unknown model name: {model_name}")


class GATModel(nn.Module):
    '''Multi-head Graph Attention Network encoder with a linear projection head. '''
    def __init__(self, in_feats: int, hidden_size: int, out_feats: int, num_layers: int, num_heads: int):
        """
        Args:
            in_feats:  输入特征维度
            hidden_size: 隐藏层维度
            out_feats:  输出嵌入维度
            num_layers: GAT层数
            num_heads: 注意力头数
        """
        super().__init__()
        self.num_layers = num_layers
        self.num_heads = num_heads
        self.layers = nn.ModuleList()
        
        # 第一层:  in_feats -> hidden_size (多头)
        self.layers.append(GATConv(in_feats, hidden_size, num_heads=num_heads, activation=F. elu))
        
        # 中间层: (hidden_size * num_heads) -> hidden_size (多头)
        for _ in range(num_layers - 1):
            self.layers. append(GATConv(hidden_size * num_heads, hidden_size, num_heads=num_heads, activation=F. elu))
        
        # 输出投影层: (hidden_size * num_heads) -> out_feats
        self.out_proj = nn.Linear(hidden_size * num_heads, out_feats)

    def forward(self, graph:  dgl.DGLGraph, features: torch.Tensor) -> torch.Tensor:
        h = features
        for i, layer in enumerate(self.layers):
            h = layer(graph, h)
            # GAT返回shape为 (N, num_heads, hidden_size)
            # 将多头结果展平:  (N, num_heads, hidden_size) -> (N, num_heads * hidden_size)
            h = h.flatten(1)
        
        # 投影到最终嵌入空间
        return self.out_proj(h)
    

class GraphSAGEModel(nn.Module):
    '''Mean-aggregator GraphSAGE encoder with a linear projection head.'''
    def __init__(self, in_feats: int, hidden_size: int, out_feats: int, num_layers: int):
        super().__init__()
        self.layers = nn.ModuleList()
        self.layers.append(SAGEConv(in_feats, hidden_size, aggregator_type='mean'))
        for _ in range(num_layers - 1):
            self.layers.append(SAGEConv(hidden_size, hidden_size, aggregator_type='mean'))
        self.out_proj = nn.Linear(hidden_size, out_feats)

    def forward(self, graph: dgl.DGLGraph, features: torch.Tensor) -> torch.Tensor:
        h = features
        for layer in self.layers:
            h = layer(graph, h)
            h = F.relu(h)
        return self.out_proj(h)
