#!/bin/bash

dataset="${1:-cadets_e3}"
model="GraphSAGE"
# dbsuffix="-$(date +%y%m%d-%H%M)-$model"
dbsuffix="-$(date +%y%m%d)"

if [[ "$1" == "-h" || "$1" == "--help" ]]; then
  echo "Usage: ./run.sh [dataset]"
  echo "Example: ./run.sh cadets_e3"
  exit 0
fi

printf "Starting graph generation for dataset: %s, model name: %s, db-suffix: %s\n" "$dataset" "$model" "$dbsuffix"

python graph_struct.py --dataset $dataset
printf "Graph generation completed.\n"

# Train model and export local embeddings
python contrast.py --dataset "$dataset" --db-suffix="$dbsuffix" --model-name "$model" --export-embeddings

# Build class profiles (train phase) from local cache
python train.py --dataset="$dataset" --db-suffix="$dbsuffix" --model-name="$model" --class-outlier-percent=0.0 --use-local-embeddings
printf "Class profiles built.\n"

# Run anomaly detection (detect phase) from local cache
python detect.py --dataset="$dataset" --db-suffix="$dbsuffix" --model-name="$model" --use-local-embeddings
printf "Anomaly detection completed.\n"

python evaluate.py --dataset="$dataset" --db-suffix="$dbsuffix"
printf "Model training/evaluation completed.\n"

# Sync embeddings to Neo4j (optional, after detection)
python embedding.py \
  --dataset="$dataset" \
  --db-suffix="$dbsuffix" \
  --node-batch-size=10000 \
  --edge-batch-size=10000 \
  --model-name="$model"
printf "graph storage completed.\n"