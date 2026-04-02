import argparse
import sys
import os
import datetime

DATABASE_DEFAULT_CONFIG = {
     "host": 'localhost',  # Host machine where the db is located
     "user": 'postgres',  # Database user
     "password": 'postgres',  # The password to the database user
     "port": '3888',  # The port number for Postgres
}

NEO4J_DEFAULT_CONFIG = {
    "NEO4J_URI": "bolt://127.0.0.1:7687",
    "NEO4J_USER": "neo4j",
    "NEO4J_PASSWORD": "*"
}

DATASET_DEFAULT_CONFIG = {
    "cadets_e3": {
        "train_days": [3, 4, 5, 7, 8, 9, 10],
        "val_days": [2],
        "test_days": [6, 11, 12, 13]
    },
    "clearscope_e3": {
        "train_days": [3, 4, 5, 7, 8, 9, 10],
        "val_days": [2],
        "test_days": [11, 12]
    },
    "theia_e3": {
        "train_days": [2,3,4,5],
        "val_days": [9],
        "test_days": [10,12,13]
    },
    "trace_e3": {
        "train_days": [3,4,5,6,7,8,9,11,12],
        "val_days": [2],
        "test_days": [10,13]
    },
    "cadets_e5": {
        "train_days": [8, 9, 11],
        "val_days": [12],
        "test_days": [16,17]
    },
    "clearscope_e5": {
        "train_days": [8,9],
        "val_days": [11],
        "test_days": [14,15,17]
    },
    "theia_e5": {
        "train_days": [8,9,10],
        "val_days": [11],
        "test_days": [14,15] 
    },
    "optc_201": {
        "train_days": [19, 20, 21],
        "val_days": [22],
        "test_days": [23, 24, 25]
    },
    "optc_501": {
        "train_days": [19, 20, 21],
        "val_days": [22],
        "test_days": [23, 24, 25]
    },
    "optc_051": {
        "train_days": [19, 20, 21],
        "val_days": [22],
        "test_days": [23, 24, 25]
    }
}



# ========== Graph Construction ==========

# include_edge_type = [
#     'EVENT_WRITE', 
#     'EVENT_READ', 
#     'EVENT_EXECUTE', 
#     'EVENT_CLOSE', 
#     'EVENT_OPEN', 
#     'EVENT_SENDTO', 
#     'EVENT_RECVFROM'
# ]  

# INCLUDE_EDGE_TYPE = [
#      'EVENT_EXECUTE',
#      'EVENT_LSEEK',
#      'EVENT_MMAP',
#      'EVENT_OPEN',
#      'EVENT_ACCEPT',
#      'EVENT_READ',
#      'EVENT_RECVFROM',
#      'EVENT_RECVMSG',
#      'EVENT_READ_SOCKET_PARAMS',
#      'EVENT_CHECK_FILE_ATTRIBUTES'
# ]

# INCLUDE_EDGE_TYPE = [
#     "EVENT_ACCEPT",
#     "EVENT_BIND",
#     "EVENT_CHANGE_PRINCIPAL",
#     "EVENT_CLOSE",
#     "EVENT_CONNECT",
#     "EVENT_CREATE_OBJECT",
#     "EVENT_EXECUTE",
#     "EVENT_EXIT",
#     "EVENT_FORK",
#     "EVENT_LINK",
#     "EVENT_LSEEK",
#     "EVENT_MMAP",
#     "EVENT_MODIFY_FILE_ATTRIBUTES",
#     "EVENT_MODIFY_PROCESS",
#     "EVENT_OPEN",
#     "EVENT_READ",
#     "EVENT_RECVFROM",
#     "EVENT_RECVMSG",
#     "EVENT_RENAME",
#     "EVENT_SENDMSG",
#     "EVENT_SENDTO",
#     "EVENT_SIGNAL",
#     "EVENT_TRUNCATE",
#     "EVENT_UNLINK",
#     "EVENT_WRITE",
# ]

INCLUDE_EDGE_TYPE=[
    'EVENT_CLONE',
    'EVENT_OPEN',
    'EVENT_READ',
    'EVENT_WRITE',
    'EVENT_EXECUTE',
    'EVENT_RECVFROM',
    'EVENT_RECVMSG',
    'EVENT_SENDMSG',
    'EVENT_SENDTO',
    'EVENT_CONNECT',
]

INCLUDE_EDGE_TYPE_OPTC=[
    'CREATE',
    'DELETE',
    'MESSAGE',
    'MODIFY',
    'OPEN',
    'READ',
    'RENAME',
    'START',
    'TERMINATE',
    'WRITE'
]

# rel2vec = {
# 'EVENT_WRITE': 1, 
# 'EVENT_READ': 2, 
# 'EVENT_CLOSE': 3, 
# 'EVENT_OPEN': 4, 
# 'EVENT_EXECUTE': 5, 
# 'EVENT_SENDTO': 6, 
# 'EVENT_RECVFROM': 7
# }

# REL2ID = {
#         "EVENT_ACCEPT": 1,
#         "EVENT_BIND": 2,
#         "EVENT_CHANGE_PRINCIPAL": 3,
#         "EVENT_CLOSE": 4,
#         "EVENT_CONNECT": 5,
#         "EVENT_CREATE_OBJECT": 6,
#         "EVENT_EXECUTE": 7,
#         "EVENT_EXIT": 8,
#         "EVENT_FORK": 9,
#         "EVENT_LINK": 10,
#         "EVENT_LSEEK": 11,
#         "EVENT_MMAP": 12,
#         "EVENT_MODIFY_FILE_ATTRIBUTES": 13,
#         "EVENT_MODIFY_PROCESS": 14,
#         "EVENT_OPEN": 15,
#         "EVENT_READ": 16,
#         "EVENT_RECVFROM": 17,
#         "EVENT_RECVMSG": 18,
#         "EVENT_RENAME": 19,
#         "EVENT_SENDMSG": 20,
#         "EVENT_SENDTO": 21,
#         "EVENT_SIGNAL": 22,
#         "EVENT_TRUNCATE": 23,
#         "EVENT_UNLINK": 24,
#         "EVENT_WRITE": 25,
#     }

# REL2ID = {
#         # 1: 'EVENT_CONNECT',
#         'EVENT_CONNECT': 1,
#         # 2: 'EVENT_EXECUTE',
#         'EVENT_EXECUTE': 2,
#         # 3: 'EVENT_OPEN',
#         'EVENT_OPEN': 3,
#         # 4: 'EVENT_READ',
#         'EVENT_READ': 4,
#         # 5: 'EVENT_RECVFROM',
#         'EVENT_RECVFROM': 5,
#         # 6: 'EVENT_RECVMSG',
#         'EVENT_RECVMSG': 6,
#         # 7: 'EVENT_SENDMSG',
#         'EVENT_SENDMSG': 7,
#         # 8: 'EVENT_SENDTO',
#         'EVENT_SENDTO': 8,
#         # 9: 'EVENT_WRITE',
#         'EVENT_WRITE': 9,
#         # 10: 'EVENT_CLONE',
#         'EVENT_CLONE': 10,
#     }

REL2ID={
    'EVENT_CLONE': 1,
    'EVENT_OPEN': 2,
    'EVENT_READ': 3,
    'EVENT_WRITE': 4,
    'EVENT_EXECUTE': 5,
    'EVENT_RECVFROM': 6,
    'EVENT_RECVMSG': 7,
    'EVENT_SENDMSG': 8,
    'EVENT_SENDTO': 9,
    'EVENT_CONNECT': 10,
}

REL2ID_OPTC={
    'CREATE': 1,
    'DELETE': 2,
    'MESSAGE': 3,
    'MODIFY': 4,
    'OPEN': 5,
    'READ': 6,
    'RENAME': 7,
    'START': 8,
    'TERMINATE': 9,
    'WRITE': 10
}

NODETYPE2ID = {'subject': 0, 'netflow': 1, 'file': 2}

DEFAULT_MAX_PAIRS_PER_NODE = 32

def get_runtime_required_args(return_unknown_args=False, args=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--dataset', type=str, help="Name of the dataset, postgre db name.", required=True)

    #  这里注意，如果不传入自定义，defualt为None或=""时main会覆盖一个默认值，请不要再加default内容！
    parser.add_argument("--graph-path", type=str, help="Directory that contains graph_* files.")
    # 这里注意，如果不传入自定义，defualt为None或=""时main会覆盖一个默认值，请不要再加default内容！
    parser.add_argument("--model-path", type=str, help="Path to trained GraphSAGE checkpoint.")
    # .env将会在下几个版本内彻底废弃，请使用NEO4J_DEFAULT_CONFIG代替
    # parser.add_argument("--env-file", default=".env", help="Path to .env file storing Neo4j credentials.")
    parser.add_argument(
        "--batch-size",
        type=int,
        default=None,
        help="Deprecated alias for --node-batch-size. Will override --node-batch-size if provided.",
    )
    parser.add_argument("--node-batch-size", type=int, default=2000, help="Batch size for node insert/upsert operations.")
    parser.add_argument("--edge-batch-size", type=int, default=5000, help="Batch size for relationship writes.")
    # Final args:
    # use_time_feat, use_laplacian_pe, use_w2v, use_out_feat, use_in_feat, use_stat_feat, k_pe
    parser.add_argument("--use-time-feat", action="store_true", help="Include time_feature values in model input.")
    parser.add_argument("--use-laplacian-pe", action="store_true", help="Append Laplacian positional encoding features.")
    parser.add_argument("--use-w2v", dest="use_w2v", action="store_true", help="Include Word2Vec node embeddings.")
    parser.add_argument("--no-use-w2v", dest="use_w2v", action="store_false", help="Exclude Word2Vec node embeddings.")
    parser.add_argument(
        "--use-out-feat",
        dest="use_out_feat",
        action="store_true",
        help="Include outgoing relation statistics (out_feature).",
    )
    parser.add_argument(
        "--no-use-out-feat",
        dest="use_out_feat",
        action="store_false",
        help="Exclude outgoing relation statistics (out_feature).",
    )
    parser.add_argument(
        "--use-in-feat",
        dest="use_in_feat",
        action="store_true",
        help="Include incoming relation statistics (in_feature).",
    )
    parser.add_argument(
        "--no-use-in-feat",
        dest="use_in_feat",
        action="store_false",
        help="Exclude incoming relation statistics (in_feature).",
    )
    parser.add_argument(
        "--use-out-stat",
        dest="use_out_stat",
        action="store_true",
        help="Include outgoing neighbor statistics (out_stat).",
    )
    parser.add_argument(
        "--no-use-out-stat",
        dest="use_out_stat",
        action="store_false",
        help="Exclude outgoing neighbor statistics (out_stat).",
    )
    parser.add_argument(
        "--use-in-stat",
        dest="use_in_stat",
        action="store_true",
        help="Include incoming neighbor statistics (in_stat).",
    )
    parser.add_argument(
        "--no-use-in-stat",
        dest="use_in_stat",
        action="store_false",
        help="Exclude incoming neighbor statistics (in_stat).",
    )
    # Remove stat features for now.
    # parser.add_argument(
    #     "--use-stat-feat",
    #     dest="use_stat_feat",
    #     action="store_true",
    #     help="Include heuristic statistical features (stat_feat).",
    # )
    # parser.add_argument(
    #     "--no-use-stat-feat",
    #     dest="use_stat_feat",
    #     action="store_false",
    #     help="Exclude heuristic statistical features (stat_feat).",
    # )
    parser.set_defaults(
        use_time_feat=True,
        use_laplacian_pe=False,
        use_w2v=False,
        use_out_feat=True,
        use_in_feat=True,
        use_out_stat=True,
        use_in_stat=True,
        use_stat_feat=True,
    )
    parser.add_argument("--k-pe", type=int, default=8, help="Dimension for Laplacian positional encodings.")
    parser.add_argument("--hidden-dim", type=int, default=128, help="Hidden dimension of GNN layers.")
    parser.add_argument("--embedding-dim", type=int, default=64, help="Output embedding dimension.")
    parser.add_argument("--num-layers", type=int, default=2, help="Number of GNN layers.")
    parser.add_argument("--model-name", type=str, default="GraphSAGE", help="Name of the GNN model to use.")
    parser.add_argument("--num-heads", type=int, default=4, help="Number of attention heads (if using GAT model).")
    # # 用来临时增加neo4j库名**后缀**, 区分不同版本库, 不要再直接瞎jb改了好吗？
    parser.add_argument("--db-suffix", type=str, help="Neo4j Database suffix.")

    # Local embedding cache (optional)
    parser.add_argument("--embedding-cache", type=str, default=None, help="Root directory to store/load local node embeddings.")
    parser.add_argument("--use-local-embeddings", action="store_true", help="Load embeddings from local cache instead of Neo4j.")
    parser.add_argument("--export-embeddings", action="store_true", help="Export node embeddings to local cache after contrast training.")

    # Detection section
    # default为None，当不输入时自动会自动给定一个default值，请不要再加default内容！
    parser.add_argument("--profile-days", type=int, nargs="*", default=None, help="Days whose graphs are used to build normal class profiles.")
    parser.add_argument("--detect-days", type=int, nargs="*", default=None, help="Days whose graphs will be evaluated.")
    parser.add_argument("--min-count", type=int, default=1, help="Minimum number of samples required to keep a class profile.")
    parser.add_argument("--class-outlier-percent", type=float, default=0.0, help="Allowed percentage of reference nodes outside a class hypersphere radius.")
    parser.add_argument("--profiles-output", type=str, default=None, help="Directory to save generated class profiles.")
    parser.add_argument("--detection-output", type=str, default=None, help="Directory to save detection results.")
    
    # Hierarchical detection options
    parser.add_argument("--use-hierarchical", action="store_true", help="Enable hierarchical (process-level + cluster-level) detection.")
    parser.add_argument("--n-clusters", type=int, default=None, help="Number of functional clusters for hierarchical detection (auto if None).")
    parser.add_argument("--alpha", type=float, default=0.3, help="Intra-cluster negative downweighting coefficient (0=ignore, 1=original InfoNCE).")
    parser.add_argument("--warmup-epochs", type=int, default=40, help="Number of warm-up epochs with original InfoNCE before hierarchical training.")
    parser.add_argument("--hierarchical-epochs", type=int, default=60, help="Number of epochs for hierarchical contrastive training (Route A).")
    parser.add_argument("--recluster-every", type=int, default=15, help="Re-cluster subject embeddings every T epochs during hierarchical training.")
    parser.add_argument("--cluster-outlier-percent", type=float, default=5.0, help="Allowed outlier percentage for cluster-level profiles.")

    # Demo mode options
    parser.add_argument("--demo-mode", action="store_true", help="Run in demo mode with minimal graphs for quick testing.")
    parser.add_argument("--demo-train-limit", type=int, default=1, help="Number of graphs to use for training in demo mode.")
    parser.add_argument("--demo-test-limit", type=int, default=1, help="Number of graphs to use for testing in demo mode.")

    # # All args in the cfg can be also set in the arg parser from CLI
    # parser = add_cfg_args_to_parser(TASK_ARGS, parser)
     
    try:
        args, unknown_args = parser.parse_known_args(args)
    except:
        parser.print_help()
        sys.exit(1)

    # args.model = "xxx"
    # log cli_args
    now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    with open(os.path.join(get_args_log_path(), f"args_debug_{now}.txt"), "w") as f:
        f.write(str(args))
        f.write("\nUnknown args:\n")
        for arg in unknown_args:
            f.write(f"{arg}\n")
    
    if return_unknown_args:
        return args, unknown_args
    return args

DEFAULT_GRAPH_PATH_PREFIX = "./graphs"
DEFAULT_CONTRAST_MODEL_PATH_PREFIX = "./model"
DEFAULT_W2V_MODEL_PATH_PREFIX = "./model"
DEFAULT_LOG_PATH_PREFIX = "./logs"
DEFAULT_PROFILES_OUTPUT = "./profiles"
DEFAULT_DETECTION_OUTPUT = "./detection_results"
DEFAULT_ARGS_LOG_PATH = "./cli_logs"
DEFAULT_EMBEDDING_CACHE = "./embedding"

def _get_default_graph_path(dataset_name: str) -> str:
    return os.path.join(DEFAULT_GRAPH_PATH_PREFIX, dataset_name)

def _get_default_contrast_model_path(dataset_name: str, model_name: str = "") -> str:
    # f"./model/trained_model_{cli_args.dataset}.pth"
    if model_name and model_name.strip():
        return os.path.join(DEFAULT_CONTRAST_MODEL_PATH_PREFIX, f"trained_model_{model_name}_{dataset_name}.pth")
    else:
        return os.path.join(DEFAULT_CONTRAST_MODEL_PATH_PREFIX, f"trained_model_{dataset_name}.pth")

def _get_default_w2v_model_path(dataset_name: str) -> str:
    return os.path.join(DEFAULT_W2V_MODEL_PATH_PREFIX, f"word2vec_{dataset_name}.model")

def _get_default_log_path(filename: str) -> str:
    return os.path.join(DEFAULT_LOG_PATH_PREFIX, filename)

def get_graph_path(cli_args) -> str:
    if cli_args.graph_path and cli_args.graph_path.strip():
        return cli_args.graph_path
    return _get_default_graph_path(cli_args.dataset)

def get_contrast_model_path(cli_args) -> str:
    if cli_args.model_path and cli_args.model_path.strip():
        return cli_args.model_path
    return _get_default_contrast_model_path(cli_args.dataset, model_name=cli_args.model_name if hasattr(cli_args, "model_name") else "")

def get_w2v_model_path(cli_args) -> str:
    if cli_args.model_path and cli_args.model_path.strip():
        return cli_args.model_path
    return _get_default_w2v_model_path(cli_args.dataset)

def get_log_path(filename: str) -> str:
    return _get_default_log_path(filename)

def get_profiles_output_path(cli_args) -> str:
    if cli_args.profiles_output and cli_args.profiles_output.strip():
        return cli_args.profiles_output
    return DEFAULT_PROFILES_OUTPUT

def get_detection_output_path(cli_args) -> str:
    if cli_args.detection_output and cli_args.detection_output.strip():
        return cli_args.detection_output
    return DEFAULT_DETECTION_OUTPUT

def get_embedding_cache_path(cli_args) -> str:
    root = cli_args.embedding_cache if hasattr(cli_args, "embedding_cache") and cli_args.embedding_cache and cli_args.embedding_cache.strip() else DEFAULT_EMBEDDING_CACHE
    return os.path.join(root, f"{cli_args.dataset}.embedding")

def get_args_log_path() -> str:
    os.makedirs(DEFAULT_ARGS_LOG_PATH, exist_ok=True)
    return DEFAULT_ARGS_LOG_PATH