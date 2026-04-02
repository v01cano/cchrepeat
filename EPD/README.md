# EPD: TheEntity-Profile-based Detection

![1770691745465](image/README/1770691745465.png)

## Overview

EPD is an anomaly detection framework designed for system provenance graphs. It learns node embedding representations through graph neural networks (GNNs) and performs anomaly detection based on class profiles. The system supports multiple datasets (DARPA TC E3/E5, OpTC, etc.) and effectively identifies anomalous behaviors and attack activities in system environments.

### Key Features

- **Graph Neural Network Modeling**: Supports both GraphSAGE and GAT architectures
- **Contrastive Learning**: Constructs positive/negative sample pairs based on node similarity to enhance feature representation
- **Class Profile Detection**: Anomaly detection based on hypersphere centers and radii
- **End-to-End Pipeline**: Complete workflow from data preprocessing to model training to anomaly detection

## System Architecture

```
Data Ingestion (PostgreSQL)
    ↓
Graph Construction (graph_struct.py) 
    ↓
Feature Training (word2vec.py) → Word2Vec Model
    ↓
Contrastive Learning (contrast.py) → GNN Model
    ↓
Embedding Generation (embedding.py) → Neo4j Database
    ↓
Profile Building (train.py) → Class Profiles
    ↓
Anomaly Detection (detect.py) → Detection Results
    ↓
Performance Evaluation (evaluate.py)
```

## Project Structure

```
EPD/
├── config.py              # Configuration file (database, datasets, model parameters)
├── models.py              # GNN model definitions (GraphSAGE, GAT)
│
├── word2vec.py            # Word2Vec training for node label embeddings
├── graph_struct.py        # Provenance graph construction and storage
├── contrast.py            # Contrastive learning for training GNN models
├── embedding.py           # Node embedding generation and Neo4j storage
│
├── train.py               # Class profile building (training phase)
├── detect.py              # Anomaly detection (detection phase)
├── evaluate.py            # Detection result evaluation
│
├── utils/                 # Utility functions
│   ├── neo4j_util.py      # Neo4j database operations
│   ├── class_utils.py     # Class profile utilities
│   └── embedding_util.py  # Embedding processing utilities
│
├── ground_truth/          # Ground truth labels for datasets
│   ├── cadets_e3/
│   ├── theia_e3/
│   └── ...
│
├── graphs/                # Constructed provenance graphs (organized by dataset)
├── model/                 # Trained model files
└── logs/                  # Execution logs
```

## Quick Start

### Requirements

- Python 3.8+
- PostgreSQL (for storing raw provenance data)
- Neo4j (for storing node embeddings and graph structures)
- PyTorch
- DGL (Deep Graph Library)
- Gensim (Word2Vec)

### Configuration

Configure the following in [config.py](config.py):

```python
# PostgreSQL configuration
DATABASE_DEFAULT_CONFIG = {
    "host": "your_host",
    "user": "postgres",
    "password": "your_password",
    "port": "5432",
}

# Neo4j configuration
NEO4J_DEFAULT_CONFIG = {
    "NEO4J_URI": "bolt://127.0.0.1:7687",
    "NEO4J_USER": "neo4j",
    "NEO4J_PASSWORD": "your_password"
}

# Dataset configuration
DATASET_DEFAULT_CONFIG = {
    "cadets_e3": {
        "train_days": [3, 4, 5, 7, 8, 9, 10],  # Days for training
        "val_days": [2],                       # Days for validation
        "test_days": [6, 11, 12, 13]           # Days for detection
    },
    # ... other dataset configurations
}
```

### Run with run.sh

You can run the end-to-end pipeline with the provided script. It accepts an optional dataset name as the first argument.

```bash
bash run.sh
```

Specify a dataset explicitly:

```bash
bash run.sh cadets_e3
```

Make sure `config.py` and your database connections are set before running.

## Complete Workflow

### Step 1: Data Preparation

Import provenance data from DARPA TC or OpTC datasets into PostgreSQL database. Data sources:

- [DARPA TC Dataset](https://github.com/darpa-i2o/Transparent-Computing)
- [PIDSMaker Documentation](https://ubc-provenance.github.io/PIDSMaker/ten-minute-install/)

**Note**: The database name will be used as the `dataset_name` in subsequent steps.

### Step 2: Train Word2Vec Model

Train Word2Vec embeddings for node labels:

```bash
python word2vec.py --dataset <dataset_name> [--use-w2v]
```

**Parameters**:

- `--dataset`: Dataset name (e.g., `cadets_e3`)
- `--use-w2v`: Whether to use Word2Vec features (optional)

**Output**:

- `model/word2vec_<dataset_name>.model`

### Step 3: Construct Provenance Graphs

Read event data from database and construct time-windowed provenance graphs:

```bash
python graph_struct.py --dataset <dataset_name> [--use-w2v]
```

**Functionality**:

- Split data by 24-hour time windows
- Construct nodes (processes, files, sockets) and edges (event types)
- Save each time window as a separate graph file

**Output**:

- `graphs/<dataset_name>/graph_<day>` (DGL format)

### Step 4: Contrastive Learning for GNN

Train graph neural networks using contrastive learning:

```bash
python contrast.py --dataset <dataset_name> \
                   [--model {GraphSAGE,GAT}] \
                   [--use-w2v] \
                   [--num-layers 3] \
                   [--hidden-dim 128]
```

**Parameters**:

- `--model`: GNN model type (default: GraphSAGE)
- `--num-layers`: Number of GNN layers (default: 3)
- `--hidden-dim`: Hidden layer dimension (default: 128)
- `--epochs`: Number of training epochs (default: 100)

**Training Strategy**:

- Build similar node pairs as positive samples
- Randomly sample dissimilar nodes as negative samples
- Optimize node embeddings using contrastive loss

**Output**:

- `model/trained_model_<dataset_name>.pth`

### Step 5: Generate Node Embeddings

Use trained model to generate node embeddings and store in Neo4j:

```bash
python embedding.py --dataset <dataset_name> \
                    --db-suffix "<suffix>" \
                    [--model {GraphSAGE,GAT}] \
                    [--use-w2v]
```

**Parameters**:

- `--db-suffix`: Neo4j database suffix (**required** to avoid data overwrite)

**Functionality**:

- Load trained GNN model
- Generate embedding vectors for all nodes in graphs
- Store node information and embeddings in Neo4j

**Output**:

- Neo4j database: `<dataset_name>_<suffix>`
- Node properties: `node_uuid`, `node_type`, `label`, `embedding`

### Step 6: Build Class Profiles (Training Phase)

Fetch training graph data from Neo4j and build class profiles:

```bash
python train.py --dataset <dataset_name> \
                --db-suffix "<suffix>"
```

**Functionality**:

- Classify nodes by node type and label
- Calculate hypersphere center (mean) and radius for each class
- Save class profiles to local JSON file

**Output**:

- `model/profiles_<dataset_name>_<suffix>.json`
- Contains center vector, radius, sample count, etc. for each class

### Step 7: Anomaly Detection (Detection Phase)

Load class profiles and perform anomaly detection on test graphs:

```bash
python detect.py --dataset <dataset_name> \
                 --db-suffix "<suffix>" \
                 [--top-k 10] \
                 [--neighbor-check]
```

**Parameters**:

- `--top-k`: Number of nearest neighbors for FAISS retrieval (default: 10)
- `--neighbor-check`: Enable neighbor consistency check (optional)

**Detection Logic**:

1. Load pre-trained class profiles
2. Fetch nodes and edges from test graphs in Neo4j
3. For each node:
   - Find the profile of its corresponding class
   - Calculate distance from node to profile center
   - Mark as anomaly if distance exceeds threshold
4. (Optional) Neighbor consistency check: verify if node's neighbors are also anomalous

**Output**:

- `result/<dataset_name>/graph_detection_anomaly.csv`
- Each row contains: `node_uuid`, `node_type`, `label`, `distance`, `threshold`, `result`

### Step 8: Evaluate Detection Results

Compare detection results with ground truth labels and calculate performance metrics:

```bash
python evaluate.py --dataset <dataset_name>
```

**Functionality**:

- Load ground truth labels from `ground_truth/<dataset_name>/`
- Read detection result files
- Calculate confusion matrix and performance metrics

**Output Example**:

```
Confusion Matrix Counts:
TP: 19
FP: 1741
TN: 988697
FN: 53

Performance Metrics:
Accuracy:  0.9982
Precision: 0.0108
Recall:    0.2639
F1-Score:  0.0206
```

## Common Parameters

### Global Parameters

Common parameters supported by all scripts:

```bash
--dataset <name>      # Dataset name
--use-w2v             # Whether to use Word2Vec features
--db-suffix <suffix>  # Neo4j database suffix (required for embedding.py, train.py, detect.py)
```

### Model Parameters

Configurable in [config.py](config.py):

```python
# GNN model configuration
MODEL_NAME = "GraphSAGE"
NUM_LAYERS = 3
HIDDEN_DIM = 128
EMBEDDING_DIM = 128

# Training configuration
EPOCHS = 100
LEARNING_RATE = 0.001
BATCH_SIZE = 32

# Detection configuration
DEFAULT_MAX_PAIRS_PER_NODE = 10  # Maximum number of similarity pairs
```

## Dataset Information

### Supported Datasets

| Dataset   | train_days          | val_days | test_days  |
| --------- | ------------------- | -------- | ---------- |
| cadets_e3 | 3,4,5,7,8,9,10      | 2        | 6,11,12,13 |
| theia_e3  | 2,3,4,5             | 9        | 10,12,13   |
| trace_e3  | 3,4,5,6,7,8,9,11,12 | 2        | 10,13      |
| cadets_e5 | 8,9,11              | 12       | 16,17      |
