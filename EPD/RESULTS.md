# Experimental Results: Hierarchical EPD vs Original EPD

## Configuration
- Model: GraphSAGE (2 layers, hidden=128, embedding=64)
- Hierarchical params: alpha=0.5, n_clusters=8, warmup=40 epochs, hierarchical=60 epochs, recluster_every=15
- Baseline: 100 epochs original InfoNCE, class_outlier_percent=0.0
- Hierarchical: cluster_outlier_percent=5.0

## Results

### cadets_e3

| Metric | Baseline | Hierarchical | Change |
|--------|----------|-------------|--------|
| TP | 25 | 24 | -1 |
| FP | 3,513 | 2,673 | **-840 (-24%)** |
| FN | 47 | 48 | +1 |
| Recall | 0.3472 | 0.3333 | -1.4% |
| Precision | 0.0071 | 0.0089 | **+25%** |
| F1 | 0.0139 | 0.0173 | **+24%** |

### theia_e3

| Metric | Baseline | Hierarchical | Change |
|--------|----------|-------------|--------|
| TP | 72 | 81 | **+9** |
| FP | 6,707 | 5,740 | **-967 (-14%)** |
| FN | 46 | 37 | **-9** |
| Recall | 0.6102 | 0.6864 | **+7.6%** |
| Precision | 0.0106 | 0.0139 | **+31%** |
| F1 | 0.0209 | 0.0273 | **+31%** |

### theia_e5

| Metric | Baseline | Hierarchical | Change |
|--------|----------|-------------|--------|
| TP | 9 | 3 | -6 |
| FP | 2,491 | 2,149 | **-342 (-14%)** |
| FN | 61 | 67 | +6 |
| Recall | 0.1286 | 0.0429 | -8.6% |
| Precision | 0.0036 | 0.0014 | -61% |
| F1 | 0.0070 | 0.0027 | -61% |

### optc_051

| Metric | Baseline | Hierarchical | Change |
|--------|----------|-------------|--------|
| TP | 79 | 79 | 0 |
| FP | 17,270 | 16,912 | **-358 (-2%)** |
| FN | 35 | 35 | 0 |
| Recall | 0.6930 | 0.6930 | 0% |
| Precision | 0.0046 | 0.0046 | 0% |
| F1 | 0.0090 | 0.0092 | +2% |

Note: 16,715 of 17,031 anomalies are unknown_class (processes unseen in training). Hierarchical tolerance cannot help with these — only 30 nodes were rescued by cluster-level tolerance.

## Summary

| Dataset | FP Change | Recall Change | F1 Change |
|---------|----------|--------------|-----------|
| cadets_e3 | **-24%** | -1.4% | **+24%** |
| theia_e3 | **-14%** | **+7.6%** | **+31%** |
| theia_e5 | -14% | -8.6% | -61% |
| optc_051 | -2% | 0% | +2% |

- **cadets_e3**: FP reduced 24%, F1 improved 24%, Recall stable
- **theia_e3**: FP reduced 14%, F1 improved 31%, Recall improved 7.6%
- **theia_e5**: FP reduced 14%, but Recall dropped significantly (few TPs in baseline)
- **optc_051**: FP reduced 2%, Recall preserved. Limited improvement due to dominant unknown_class anomalies.

## Pending
- cadets_e5: graph construction in progress (275GB database)
- Ablation study: varying alpha (0.3/0.5/0.7/1.0) and n_clusters (4/6/8/12)
