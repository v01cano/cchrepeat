#!/bin/bash

dataset="${1:-cadets_e3}"
model="GraphSAGE"
dbsuffix="-h-$(date +%y%m%d)"

if [[ "$1" == "-h" || "$1" == "--help" ]]; then
  echo "Usage: ./run_hierarchical.sh [dataset]"
  echo "Example: ./run_hierarchical.sh cadets_e3"
  echo ""
  echo "Three-stage hierarchical training pipeline:"
  echo "  Stage 0: Warm-up with original InfoNCE (40 epochs)"
  echo "  Stage 1: Functional cluster discovery via agglomerative clustering"
  echo "  Stage 2: Hierarchical contrastive training with Route A weighted InfoNCE (60 epochs)"
  echo "  Detection: Instance-level → Cluster-level two-stage anomaly detection"
  exit 0
fi

printf "=== Hierarchical EPD Pipeline (Route A) ===\n"
printf "Dataset: %s, Model: %s, DB suffix: %s\n\n" "$dataset" "$model" "$dbsuffix"

# Step 1: Graph generation (same as original)
printf "[Step 1/5] Generating graphs...\n"
python graph_struct.py --dataset "$dataset"
printf "Graph generation completed.\n\n"

# Step 2: Hierarchical contrastive learning
#   Stage 0: Warm-up (40 epochs original InfoNCE)
#   Stage 1: Cluster discovery
#   Stage 2: Hierarchical training (60 epochs, Route A, alpha=0.3)
printf "[Step 2/5] Hierarchical contrastive learning...\n"
python contrast.py \
  --dataset "$dataset" \
  --db-suffix="$dbsuffix" \
  --model-name "$model" \
  --export-embeddings \
  --use-hierarchical \
  --warmup-epochs 40 \
  --hierarchical-epochs 60 \
  --alpha 0.3 \
  --recluster-every 15
printf "Contrastive learning completed.\n\n"

# Step 3: Build class profiles + cluster profiles
printf "[Step 3/5] Building hierarchical class profiles...\n"
python train.py \
  --dataset="$dataset" \
  --db-suffix="$dbsuffix" \
  --model-name="$model" \
  --class-outlier-percent=0.0 \
  --cluster-outlier-percent=5.0 \
  --use-local-embeddings \
  --use-hierarchical
printf "Hierarchical profiles built.\n\n"

# Step 4: Two-level anomaly detection
printf "[Step 4/5] Running hierarchical anomaly detection...\n"
python detect.py \
  --dataset="$dataset" \
  --db-suffix="$dbsuffix" \
  --model-name="$model" \
  --use-local-embeddings \
  --use-hierarchical
printf "Anomaly detection completed.\n\n"

# Step 5: Evaluate
printf "[Step 5/5] Evaluating results...\n"
python evaluate.py --dataset="$dataset" --db-suffix="$dbsuffix"
printf "Evaluation completed.\n"
