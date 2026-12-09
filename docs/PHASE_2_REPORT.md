# FairMatch Phase 2 — ranking evaluation completed

Completed 2 December 2026. **Phase 2 only; Phase 3 is not authorized.**
The previous execution stopped at an automatic-approval service usage limit before
tests ran. It did not corrupt the saved implementation. This continuation executed
the previously unrun tests/evaluation and verified the generated results.

## Scope and verified results

TF-IDF and pretrained MiniLM Transformer saved scores were evaluated on identical
job-specific judged pools: 197 pairs, 12 jobs, 14–19 judgments per job. The binary
threshold is relevance >=2; nDCG uses gain 2^rel−1 and IDCG over the entire judged
pool. Both K=5 and K=10 were approved before execution. MRR searches the full pool.
Original ranks remain in the exported ranking table; metric positions are within
the approved pool. Scores, labels, uncertain cases and original files are unchanged.

| Metric | TF-IDF | Transformer | Transformer − TF-IDF | Paired 95% bootstrap interval |
| --- | ---: | ---: | ---: | --- |
| Precision@5 | 1.000000 | 0.950000 | -0.050000 | [-0.100000, 0.000000] |
| Precision@10 | 1.000000 | 0.950000 | -0.050000 | [-0.091667, -0.016667] |
| Pooled Recall@5 | 0.317891 | 0.300430 | -0.017460 | [-0.035317, 0.000000] |
| Pooled Recall@10 | 0.635781 | 0.601514 | -0.034267 | [-0.062979, -0.011111] |
| MRR | 1.000000 | 0.958333 | -0.041667 | [-0.125000, 0.000000] |
| nDCG@5 | 0.991925 | 0.700441 | -0.291484 | [-0.361409, -0.218322] |
| nDCG@10 | 0.984616 | 0.696336 | -0.288281 | [-0.336990, -0.239938] |

Every metric uses all 12 jobs, equally weighted. Values are rounded only for display;
tables retain full precision. Intervals use 10,000 paired job resamples, seed
20261201, with linear-interpolated percentile bounds. They describe this small
observed sample and omit annotation uncertainty and pooling bias. No corrected
multiple-testing or confirmatory significance claim is made.

TF-IDF has higher macro values for all seven metrics. It wins nDCG@10 on all 12
jobs, and nDCG@5 on 11 jobs with one tie. This is a measured result for this pool,
not proof that TF-IDF is universally preferable to Transformer models.

## Output files

Immutable run: [phase2_a580d1bf1b3458d1/](../results/ranking/phase2_a580d1bf1b3458d1/).

- [RESULTS.md](../results/ranking/phase2_a580d1bf1b3458d1/RESULTS.md): macro and full per-job tables with limitations.
- [per_job_metrics.csv](../results/ranking/phase2_a580d1bf1b3458d1/per_job_metrics.csv): 24 job/model rows, all seven metrics and eligibility reasons.
- [macro_metrics.csv](../results/ranking/phase2_a580d1bf1b3458d1/macro_metrics.csv): 14 model/metric means, intervals and eligible job IDs.
- [paired_comparison.csv](../results/ranking/phase2_a580d1bf1b3458d1/paired_comparison.csv): seven paired macro differences, intervals and win/tie/loss counts.
- [per_job_differences.csv](../results/ranking/phase2_a580d1bf1b3458d1/per_job_differences.csv): 84 paired job/metric differences.
- [ranked_judged_pairs.csv](../results/ranking/phase2_a580d1bf1b3458d1/ranked_judged_pairs.csv): 394 model/pair records with original and pooled positions, scores, labels and flags.
- [summary.json](../results/ranking/phase2_a580d1bf1b3458d1/summary.json) and [manifest.json](../results/ranking/phase2_a580d1bf1b3458d1/manifest.json): machine-readable results, input/code/output hashes, versions and phase boundary.
- [FIGURE_CAPTIONS.md](../results/ranking/phase2_a580d1bf1b3458d1/FIGURE_CAPTIONS.md): descriptions and interpretation guidance for all six figures.

## Research figure gallery

Each figure is available as **300-dpi PNG, editable SVG and vector PDF**. All six
PNG layouts were visually inspected for labels, legends, clipping and value consistency.
Use SVG/PDF for paper layout where possible; keep the pooled-evaluation and
annotation-provenance disclosures in the final paper/caption.

### 1. All seven metrics

![Macro metrics](../results/ranking/phase2_a580d1bf1b3458d1/figures/01_macro_metrics.png)

[SVG](../results/ranking/phase2_a580d1bf1b3458d1/figures/01_macro_metrics.svg) · [PDF](../results/ranking/phase2_a580d1bf1b3458d1/figures/01_macro_metrics.pdf)

### 2. Paired nDCG by job

![Per-job nDCG](../results/ranking/phase2_a580d1bf1b3458d1/figures/02_per_job_ndcg.png)

[SVG](../results/ranking/phase2_a580d1bf1b3458d1/figures/02_per_job_ndcg.svg) · [PDF](../results/ranking/phase2_a580d1bf1b3458d1/figures/02_per_job_ndcg.pdf)

### 3. All job-level differences

![Job metric differences](../results/ranking/phase2_a580d1bf1b3458d1/figures/03_job_metric_differences.png)

[SVG](../results/ranking/phase2_a580d1bf1b3458d1/figures/03_job_metric_differences.svg) · [PDF](../results/ranking/phase2_a580d1bf1b3458d1/figures/03_job_metric_differences.pdf)

### 4. Pool size and label composition

![Label composition](../results/ranking/phase2_a580d1bf1b3458d1/figures/04_pool_label_composition.png)

[SVG](../results/ranking/phase2_a580d1bf1b3458d1/figures/04_pool_label_composition.svg) · [PDF](../results/ranking/phase2_a580d1bf1b3458d1/figures/04_pool_label_composition.pdf)

### 5. Labels at every judged-pool rank

![Ranked relevance](../results/ranking/phase2_a580d1bf1b3458d1/figures/05_ranked_relevance.png)

[SVG](../results/ranking/phase2_a580d1bf1b3458d1/figures/05_ranked_relevance.svg) · [PDF](../results/ranking/phase2_a580d1bf1b3458d1/figures/05_ranked_relevance.pdf)

### 6. Paired bootstrap intervals

![Paired bootstrap differences](../results/ranking/phase2_a580d1bf1b3458d1/figures/06_paired_bootstrap.png)

[SVG](../results/ranking/phase2_a580d1bf1b3458d1/figures/06_paired_bootstrap.svg) · [PDF](../results/ranking/phase2_a580d1bf1b3458d1/figures/06_paired_bootstrap.pdf)

## Validation and reproducibility

Existing environment: Python 3.14.6, Matplotlib 3.11.2, NumPy 2.5.3. Independent
nDCG checks used the existing scikit-learn 1.9.1. No packages were installed.

From the project root in PowerShell:

```powershell
$env:PYTHONIOENCODING = 'utf-8'
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -v
& '.venv/Scripts/python.exe' -B src/fairmatch/evaluation.py --write-reports
```

The all-test command initially passed 53 tests (38 earlier tests plus 15 evaluation
tests). The two subsequently added independent-reference tests both passed in a
focused run: **55 tests passed in total, no failures or skips in this environment**.
Reference command: `-B -m unittest discover -s tests -p test_evaluation_reference.py -v`.

Known-answer tests cover the best label outside top K, exponential IDCG, RR beyond
rank ten, zero relevant judgments versus zero graded gain, short/empty pools,
invalid data, deterministic ties, macro versus candidate-weighted aggregation,
paired bootstrap behavior and tampered snapshots. Independent NumPy/sklearn
calculations agree for all 168 job/model metric values to 12 decimal places,
including 48 nDCG values. Percentile interpolation also matches NumPy.

Independent manifest verification passed for **27 input files, 26 output payloads
and three code files**, with zero hash mismatches. The manifest is the 27th output
file (it does not hash itself). Publication reuse was checked using saved bytes:
the existing run was accepted unchanged without recomputing metrics or figures.
Editor diagnostics reported no errors in modified/new Python components.

The run rejects altered frozen inputs. Original source data, annotations, Phase 1
reports and model predictions remain unchanged. File outputs are versioned rather
than overwritten. The bootstrap is lightweight saved-score analysis, not model training.

## Limitations and remaining work

Labels are Gemini-generated and researcher-reviewed, not independently collected
human ground truth. All 107 flags across 96 pairs remain unresolved and retained.
The 197 pairs were selected from these two models' top-10s; no full-corpus recall or
generalization claim follows. Only six labels are binary negative, and seven jobs
have only binary positives. Precision/MRR saturation must not be described as perfect
matching. Graded nDCG distinguishes label 2 from label 3, but shares label-quality limits.

The labels' emphasis on skill evidence and repeated dataset language could help
explain the lexical baseline's advantage; this is a hypothesis, not a causal finding
tested in Phase 2. No scores or judgments were adjusted to favor either model.
Original model revision, annotation prompt, dataset origin/license and educational
category meanings remain unverified. Research-paper alignment is pending and
non-blocking. Future scope must be separately approved; no fairness analysis,
new model, application feature or paper rewrite was performed here.

**Completion criteria met:** requested metrics computed with tested definitions;
same labels/pools used for both models; positions/coverage preserved and reported;
known-answer and independent checks pass; uncertainty and limitations disclosed;
visible, exportable results generated. Stop for owner review before any Phase 3 work.
