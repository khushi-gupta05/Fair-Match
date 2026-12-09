# Figure captions and interpretation


All figures use the same frozen judged pools. Labels and scores are unchanged; no independent-human-ground-truth claim is made.


- **01_macro_metrics:** All seven requested metrics, with equally weighted jobs. Recall and ideal DCG are pool-relative. A score of 1 in a binary metric is not evidence of perfect graded ranking. Exported as PNG (300 dpi), editable SVG and vector PDF.

- **02_per_job_ndcg:** Paired job-level nDCG. Lines connect the two models on the same judged pool; the axis begins at zero to retain scale context. Exported as PNG (300 dpi), editable SVG and vector PDF.

- **03_job_metric_differences:** Paired differences for all job/metric combinations. RR is per-job reciprocal rank, whose average is MRR. Values are absolute differences, not percentage improvements. Exported as PNG (300 dpi), editable SVG and vector PDF.

- **04_pool_label_composition:** Pool sizes and original graded labels. There are no label-0 judgments; 191 of 197 meet the binary threshold. Seven job pools contain only binary positives, limiting binary metric discrimination. Exported as PNG (300 dpi), editable SVG and vector PDF.

- **05_ranked_relevance:** All judged positions for both models; original labels are shown in each cell. Gray trailing cells are outside a job's pool, never irrelevant/unjudged-as-zero candidates. Exported as PNG (300 dpi), editable SVG and vector PDF.

- **06_paired_bootstrap:** Paired job-bootstrap differences. Resampling does not remove pooling bias or annotation error; no confirmatory significance or broader-population claim is made. Exported as PNG (300 dpi), editable SVG and vector PDF.
