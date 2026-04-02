# This is the newer version of graph struct
# Made from struct.ipynb
# Author: secrun
# Date: 2026-01-04

import psycopg2
import dgl
import networkx as nx
import torch 
import numpy as np
from datetime import datetime
from tqdm import tqdm
from collections import defaultdict
import os
import logging
import pytz
from gensim.models import Word2Vec
import config

# configuration
HOST = config.DATABASE_DEFAULT_CONFIG['host']
PORT = config.DATABASE_DEFAULT_CONFIG['port']
user = config.DATABASE_DEFAULT_CONFIG['user']
password = config.DATABASE_DEFAULT_CONFIG['password']
cli_args = config.get_runtime_required_args()
dbname = cli_args.dataset
# 修改为24小时的时间窗口 (24 * 60 * 60 * 1e9 纳秒)
time_window_size = 60000000000 * 60 * 24  # 24小时

# graph_path = f'./graphs/{dbname}'
graph_path = config.get_graph_path(cli_args)

# 加载Word2Vec模型（仅当use_w2v为True时）
word2vec_model = None
if cli_args.use_w2v:
    word2vec_model = Word2Vec.load(config.get_w2v_model_path(cli_args))
    print(f"Word2Vec model loaded. Vector size: {word2vec_model.wv.vector_size}")
else:
    print("Word2Vec model not loaded (use_w2v=False)")

# connect to the database
conn = psycopg2.connect(host=HOST, port=PORT, user=user, password=password, dbname=dbname)
cur = conn.cursor()

# ========== batches, log utility ==========

def get_batches(arr, batch_size):  
    for i in range(0, len(arr), batch_size):  
        yield arr[i:i + batch_size]

def log(msg: str, *args):
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    print(f"{timestamp} - {msg}", *args)

def get_logger(name: str, filename: str):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    file_handler = logging.FileHandler(filename)
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    logger.info("")
    logger.info(f"START LOGGING FOR SUBTASK: {name}")
    logger.info("")
    
    log("")
    log(f"START LOGGING FOR SUBTASK: {name}")
    log("")
    
    return logger

# logger = get_logger(name="graph_construction_edge_fused_tw_24h", filename=os.path.join("./result", f"graph_{dbname}.log"))
logger = get_logger(name="graph_construction_edge_fused_tw_24h", filename=config.get_log_path(f"graph_{dbname}.log"))

# ========== create node list ==========
def create_node_list(cur):
    nodeid2msg = {}
    def _safe(v, default="NA"):
        return default if v is None else str(v)
    
    # netflow
    sql = """
        select * from netflow_node_table;
        """
    cur.execute(sql)
    records = cur.fetchall()
    for i in records:
        remote_ip = f"{_safe(i[2])}:{_safe(i[3])}->{_safe(i[4])}:{_safe(i[5])}"
        nodeid2msg[i[-1]] = ("netflow", remote_ip, i[0])

    # subject
    sql = """
    select * from subject_node_table;
    """
    cur.execute(sql)
    records = cur.fetchall()
    if "theia" in dbname or "optc" in dbname:
        for i in records:
            path = str(i[2])
            cmd = str(i[3])
            nodeid2msg[i[-1]] = ('subject', path, i[0])
    else:
        for i in records:
            path = str(i[2])
            cmd = str(i[3])
            nodeid2msg[i[-1]] = ('subject', cmd, i[0])

    # file
    sql = """
    select * from file_node_table;
    """
    cur.execute(sql)
    records = cur.fetchall()
    for i in records:
        path = str(i[2])
        nodeid2msg[i[-1]] = ('file', path, i[0])

    return nodeid2msg #{hash_id:index_id,node_uuid}

nodeid2msg = create_node_list(cur)

# Graph Generation Functions

def datetime_to_ns_time_US(time_str):
    tz = pytz.timezone('US/Eastern')
    dt = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
    dt = tz.localize(dt)
    return int(dt.timestamp() * 1e9)

def ns_time_to_datetime_US(ns):
    tz = pytz.timezone('US/Eastern')  
    dt = pytz.datetime.datetime.fromtimestamp(int(ns) // 1000000000, tz)  
    s = dt.strftime('%Y-%m-%d %H:%M:%S')  
    s += '.' + str(int(int(ns) % 1000000000)).zfill(9)  
    return s

def get_word2vec_embedding(label):
    """
    获取节点标签的Word2Vec嵌入
    如果词不在词汇表中，返回零向量
    如果word2vec_model未加载，返回None
    """
    if word2vec_model is None:
        return None
    
    vector_size = word2vec_model.wv.vector_size
    
    if label in word2vec_model.wv:
        return word2vec_model.wv[label]
    else:
        return np.zeros(vector_size)

# def compute_node_embedding(label, out_feature, in_feature):
#     """
#     计算节点的综合嵌入特征
#     包括：节点标签的Word2Vec嵌入(32维) + 出边统计特征(7维) + 入边统计特征(7维)
#     总维度：32 + 7 + 7 = 46维
#     """
#     # 节点标签的Word2Vec嵌入 (32维)
#     label_emb = get_word2vec_embedding(label)
    
#     # 出边统计特征 (7维) - 直接使用原始频率统计
#     out_feat = np.array(out_feature, dtype=np.float32)
    
#     # 入边统计特征 (7维) - 直接使用原始频率统计
#     in_feat = np.array(in_feature, dtype=np.float32)
    
#     # 拼接：[label_emb(32维) | out_feat(7维) | in_feat(7维)]
#     combined_emb = np.concatenate([label_emb, out_feat, in_feat])
#     return combined_emb

def gen_dgl_graph_24h(cur, day, output_dir):
    """
    生成24小时时间窗口的图
    每个图包含一整天的数据
    """
    if "optc" in dbname:
        time_prefix = '2019-09-'
    elif "e3" in dbname:
        time_prefix = '2018-04-'
    elif "e5" in dbname:
        time_prefix = '2019-05-'
    start_timestamp = datetime_to_ns_time_US(f'{time_prefix}{day} 00:00:00')  
    end_timestamp = datetime_to_ns_time_US(f'{time_prefix}{day+1} 00:00:00')
    
    sql = """  
    select * from event_table  
    where timestamp_rec>='%s' and timestamp_rec<'%s'
    ORDER BY timestamp_rec;  
    """ % (start_timestamp, end_timestamp)  
      
    cur.execute(sql)
    events = cur.fetchall()  
    print(f'2018-04-{day}, events count: {len(events)}')  

    if len(events) == 0:
        log(f"No events found for 2018-04-{day}, skipping...")
        return

    # 构建边列表
    events_list = []
    if "optc" in dbname:
        include_edge_type = config.INCLUDE_EDGE_TYPE_OPTC
        rel2vec = config.REL2ID_OPTC
    else:
        include_edge_type = config.INCLUDE_EDGE_TYPE
        rel2vec = config.REL2ID

    for (src_node, src_index_id, operation, dst_node, dst_index_id, event_uuid, timestamp_rec, _id) in events:
        if operation in include_edge_type:
            event_tuple = (src_node, src_index_id, operation, dst_node, dst_index_id, event_uuid, timestamp_rec, _id)
            events_list.append(event_tuple)
    
    print(f'2018-04-{day}, edge list len: {len(events_list)}')

    if len(events_list) == 0:
        log(f"No valid events for 2018-04-{day}, skipping...")
        return

    # 对于24小时窗口,直接处理整天的数据
    time_interval = f"2018-04-{day:02d}_00:00:00~2018-04-{day+1:02d}_00:00:00"
    log(f"Start creating 24-hour graph for {time_interval}")

    node_info = {}
    edge_info = {}
    
    for (src_node, src_index_id, operation, dst_node, dst_index_id, event_uuid, timestamp_rec, _id) in events_list:
        if src_index_id not in node_info:
            node_type, label, uuid = nodeid2msg[int(src_index_id)]
            node_info[src_index_id] = {
                'uuid': uuid,
                'label': label,
                'node_type': node_type,
            }
        if dst_index_id not in node_info:
            node_type, label, uuid = nodeid2msg[int(dst_index_id)]
            node_info[dst_index_id] = {
                'uuid': uuid,
                'label': label,
                'node_type': node_type,
            }

        if (src_index_id, dst_index_id) not in edge_info:
            edge_info[(src_index_id, dst_index_id)] = []

        edge_info[(src_index_id, dst_index_id)].append((timestamp_rec, operation, event_uuid))

    edge_list = []
    node_features = defaultdict(
        lambda: {
            'out_edges': defaultdict(int),
            'in_edges': defaultdict(int),
            'all_times': [],
            'out_neighbor_edges': defaultdict(lambda: defaultdict(int)),
            'in_neighbor_edges': defaultdict(lambda: defaultdict(int)),
        }
    )
    
    for (src, dst), data in edge_info.items():
        sorted_data = sorted(data, key=lambda x: x[0])
        for timestamp_rec, operation, event_uuid in sorted_data:
            node_features[src]['out_edges'][operation] += 1  # 更新源节点的出边类型频率
            node_features[dst]['in_edges'][operation] += 1   # 更新目标节点的入边类型频率
            node_features[src]['out_neighbor_edges'][dst][operation] += 1
            node_features[dst]['in_neighbor_edges'][src][operation] += 1
            node_features[src]['all_times'].append(timestamp_rec)  # 源节点相关边的时间戳
            node_features[dst]['all_times'].append(timestamp_rec)  # 目标节点相关边的时间戳
        
        operation_list = [entry[1] for entry in sorted_data]
        indices = []
        current_type = None
        current_start_index = None

        for idx, item in enumerate(operation_list):
            if item == current_type:
                continue
            else:
                if current_type is not None and current_start_index is not None:
                    indices.append(current_start_index)
                current_type = item
                current_start_index = idx

        if current_type is not None and current_start_index is not None:
            indices.append(current_start_index)

        for k in indices:
            edge_list.append({
                'src': src,
                'dst': dst,
                'time': sorted_data[k][0],
                'label': sorted_data[k][1],
                'event_uuid': sorted_data[k][2]
            })
    
    time_feature = {}

    def _calc_neighbor_stat(neighbor_edges, rel_keys):
        if not neighbor_edges:
            return [0.0] * len(rel_keys)
        num_neighbors = len(neighbor_edges)
        total = np.zeros(len(rel_keys), dtype=np.float32)
        max_vec = np.zeros(len(rel_keys), dtype=np.float32)
        for _, counts in neighbor_edges.items():
            vec = np.array([counts.get(event, 0) for event in rel_keys], dtype=np.float32)
            total += vec
            max_vec = np.maximum(max_vec, vec)
        avg = total / max(1, num_neighbors)
        stat = np.where(avg > 0, max_vec / avg - 1.0, 0.0)
        return stat.tolist()

    rel_keys = list(rel2vec.keys())

    for node, features in node_features.items():
        # 出边和入边频次特征 (各|REL2ID|维)
        out_feature = [features['out_edges'].get(event, 0) for event in rel_keys]
        in_feature = [features['in_edges'].get(event, 0) for event in rel_keys]

        # 出边和入边邻居统计特征 (各|REL2ID|维)
        out_stat = _calc_neighbor_stat(features['out_neighbor_edges'], rel_keys)
        in_stat = _calc_neighbor_stat(features['in_neighbor_edges'], rel_keys)
        
        # 时间间隔特征
        all_times = features['all_times']
        
        if len(all_times) > 1:
            time_diff = np.diff(sorted(all_times))
            min_time = np.min(time_diff)
            max_time = np.max(time_diff)
            avg_time = np.mean(time_diff)
        else:
            min_time = max_time = avg_time = 0
        time_feature[node] = [min_time, max_time, avg_time]
        
        node_info[node]['out_feature'] = out_feature
        node_info[node]['in_feature'] = in_feature
        node_info[node]['out_stat'] = out_stat
        node_info[node]['in_stat'] = in_stat
        node_info[node]['time_feature'] = time_feature[node]
        
        # 计算Word2Vec嵌入特征
        # w2v_feature = 标签嵌入(32维) + 出边统计(7维) + 入边统计(7维) = 46维
        label = node_info[node]['label']
        # w2v_emb = compute_node_embedding(label, out_feature, in_feature)
        # node_info[node]['w2v_feature'] = w2v_emb.tolist()
        w2v_emb = get_word2vec_embedding(label)
        node_info[node]['w2v_feature'] = w2v_emb.tolist() if w2v_emb is not None else []
    
    logger.info(f"Start creating graph for {time_interval}")
    graph = nx.MultiDiGraph()
    for node, info in node_info.items():
        graph.add_node(
            node,
            node_uuid=info['uuid'],
            node_type=info['node_type'],
            label=info['label'],
            out_feature = info['out_feature'],
            in_feature = info['in_feature'],
            out_stat = info['out_stat'],
            in_stat = info['in_stat'],
            time_feature = info['time_feature'],
            w2v_feature = info['w2v_feature']
        )

    for i, edge in enumerate(edge_list):
        graph.add_edge(
            edge['src'],
            edge['dst'],
            event_uuid=edge['event_uuid'],
            time=edge['time'],
            label=edge['label']
        )

    # date_dir = f"{output_dir}/graph_{day}/"
    date_dir = f"{output_dir}/graph_{day}"
    # os.makedirs(date_dir, exist_ok=True)
    # graph_name = f"{date_dir}/{time_interval}"
    graph_name = date_dir
    logger.info(f"Saving graph for {time_interval}")
    torch.save(graph, graph_name)

    logger.info(f"[{time_interval}] Num of edges: {len(edge_list)}")
    logger.info(f"[{time_interval}] Num of events: {len(events_list)}")
    logger.info(f"[{time_interval}] Num of nodes: {len(node_info.keys())}")
    
    log(f"Completed graph creation for {time_interval}")
    log(f"  - Nodes: {len(node_info.keys())}")
    log(f"  - Edges: {len(edge_list)}")
    log(f"  - Events: {len(events_list)}")

# ====== Execute
if __name__ == '__main__':
    print(f'Processing {cli_args.dataset}')
    if not os.path.exists(graph_path):
        os.makedirs(graph_path)
    dataset_config = config.DATASET_DEFAULT_CONFIG[cli_args.dataset]
    days = dataset_config['train_days'] + dataset_config['test_days'] + dataset_config['val_days']
    if len(days) == 0:
        print('No valid dbname...')
        exit()
    for day in days:
        gen_dgl_graph_24h(cur, day, graph_path)