# FairMatch Phase 2 — pooled ranking results

| Metric | TF-IDF | Transformer | Delta (T−TF) | Paired 95% CI |
| --- | --- | --- | --- | --- |
| Precision@5 | 1.000000 | 0.950000 | -0.050000 | [-0.100000, 0.000000] |
| Precision@10 | 1.000000 | 0.950000 | -0.050000 | [-0.091667, -0.016667] |
| Pooled Recall@5 | 0.317891 | 0.300430 | -0.017460 | [-0.035317, 0.000000] |
| Pooled Recall@10 | 0.635781 | 0.601514 | -0.034267 | [-0.062979, -0.011111] |
| MRR | 1.000000 | 0.958333 | -0.041667 | [-0.125000, 0.000000] |
| nDCG@5 | 0.991925 | 0.700441 | -0.291484 | [-0.361409, -0.218322] |
| nDCG@10 | 0.984616 | 0.696336 | -0.288281 | [-0.336990, -0.239938] |

These are macro-averages over eligible job pools, not candidate-weighted means. Intervals are descriptive paired job-bootstrap 95% percentile intervals (10,000 resamples, seed 20261201). They do not model annotation error, selection bias or job-population representativeness; there is no multiple-comparison correction or confirmatory significance claim.

## Data and interpretation limits

197 judged pairs across 12 jobs. Label counts: {'1': 6, '2': 62, '3': 129}. 191 pairs are binary relevant. Judgments were Gemini-generated and subsequently reviewed and approved by the project researcher. They are not independent human ground truth. All flags and labels were retained unchanged. The pool is the two models' saved top-10 union, not a random or exhaustive corpus sample. Recall and ideal DCG refer only to each judged pool. Binary metrics have limited discrimination because seven pools have no binary negatives. Perfect reciprocal rank means a relevant first candidate in this pool, not perfect overall ranking.

Original ranks are retained in ranked_judged_pairs.csv; evaluation uses consecutive pooled positions. Ties use descending score, ascending original rank, then candidate ID. No new model, label, fairness experiment or embedding was generated.

## Per-job results

Reciprocal rank below is RR for one job; its macro-average is MRR.

### TF-IDF

| Job | Judged | Relevant | Precision@5 | Precision@10 | Pooled Recall@5 | Pooled Recall@10 | RR | nDCG@5 | nDCG@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| job000 | 15 | 14 | 1.000000 | 1.000000 | 0.357143 | 0.714286 | 1.000000 | 1.000000 | 1.000000 |
| job001 | 18 | 17 | 1.000000 | 1.000000 | 0.294118 | 0.588235 | 1.000000 | 1.000000 | 0.963645 |
| job002 | 18 | 18 | 1.000000 | 1.000000 | 0.277778 | 0.555556 | 1.000000 | 1.000000 | 1.000000 |
| job003 | 16 | 14 | 1.000000 | 1.000000 | 0.357143 | 0.714286 | 1.000000 | 1.000000 | 0.960325 |
| job004 | 15 | 14 | 1.000000 | 1.000000 | 0.357143 | 0.714286 | 1.000000 | 1.000000 | 1.000000 |
| job005 | 16 | 15 | 1.000000 | 1.000000 | 0.333333 | 0.666667 | 1.000000 | 0.903097 | 0.899257 |
| job006 | 19 | 19 | 1.000000 | 1.000000 | 0.263158 | 0.526316 | 1.000000 | 1.000000 | 1.000000 |
| job007 | 15 | 15 | 1.000000 | 1.000000 | 0.333333 | 0.666667 | 1.000000 | 1.000000 | 0.992169 |
| job008 | 16 | 16 | 1.000000 | 1.000000 | 0.312500 | 0.625000 | 1.000000 | 1.000000 | 1.000000 |
| job009 | 14 | 14 | 1.000000 | 1.000000 | 0.357143 | 0.714286 | 1.000000 | 1.000000 | 1.000000 |
| job010 | 18 | 18 | 1.000000 | 1.000000 | 0.277778 | 0.555556 | 1.000000 | 1.000000 | 1.000000 |
| job011 | 17 | 17 | 1.000000 | 1.000000 | 0.294118 | 0.588235 | 1.000000 | 1.000000 | 1.000000 |

### Transformer

| Job | Judged | Relevant | Precision@5 | Precision@10 | Pooled Recall@5 | Pooled Recall@10 | RR | nDCG@5 | nDCG@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| job000 | 15 | 14 | 1.000000 | 0.900000 | 0.357143 | 0.642857 | 1.000000 | 0.780819 | 0.765375 |
| job001 | 18 | 17 | 1.000000 | 0.900000 | 0.294118 | 0.529412 | 1.000000 | 0.722727 | 0.598497 |
| job002 | 18 | 18 | 1.000000 | 1.000000 | 0.277778 | 0.555556 | 1.000000 | 0.647752 | 0.610480 |
| job003 | 16 | 14 | 0.800000 | 0.800000 | 0.285714 | 0.571429 | 1.000000 | 0.622777 | 0.622389 |
| job004 | 15 | 14 | 0.800000 | 0.900000 | 0.285714 | 0.642857 | 1.000000 | 0.636213 | 0.724252 |
| job005 | 16 | 15 | 0.800000 | 0.900000 | 0.266667 | 0.600000 | 0.500000 | 0.612388 | 0.712112 |
| job006 | 19 | 19 | 1.000000 | 1.000000 | 0.263158 | 0.526316 | 1.000000 | 0.503546 | 0.553254 |
| job007 | 15 | 15 | 1.000000 | 1.000000 | 0.333333 | 0.666667 | 1.000000 | 0.550849 | 0.668534 |
| job008 | 16 | 16 | 1.000000 | 1.000000 | 0.312500 | 0.625000 | 1.000000 | 1.000000 | 0.876924 |
| job009 | 14 | 14 | 1.000000 | 1.000000 | 0.357143 | 0.714286 | 1.000000 | 0.705845 | 0.758408 |
| job010 | 18 | 18 | 1.000000 | 1.000000 | 0.277778 | 0.555556 | 1.000000 | 0.794255 | 0.740089 |
| job011 | 17 | 17 | 1.000000 | 1.000000 | 0.294118 | 0.588235 | 1.000000 | 0.828123 | 0.725712 |

