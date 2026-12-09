# Phase 3 closure ? 4 December 2026

Technical experiments completed. ETE Word update remains blocked: no .doc/.docx report was found in the project root or data/notebooks/results/docs. Please supply the existing report; it has not been replaced with an invented document.

Original relevance ranking remains primary. School category is not qualification. Equal and proportional allocations are separate exploratory mitigation methods, neither a default selection policy. Label provenance and legitimacy could not be established from the available dataset, notebook and documentation; these are exploratory group-based analyses. No superiority or causal discrimination claim is made.

Run: [phase3_cd1ea83243a73979](../results/fairness/phase3_cd1ea83243a73979/). Seven figures were exported in PNG/SVG/PDF and visually inspected. All manifest hashes and 504 exported-order utility values were verified. Phase 4 has not started.

Changed this continuation: phase3_decisions.json, fairness_protocol.md, fairness_evaluation.py (accept approved relevance-baseline objective), fairness_plots.py (remove stray leading character causing SyntaxError), PROJECT_AUDIT.md, PROJECT_PROGRESS.md and this report. Original data and previous runs are preserved. No training, inference, packages or new annotations.

Commands: existing venv Python, -B src/fairmatch/fairness_evaluation.py --write-reports; -B -m unittest discover -s tests -v. Initial evaluation failed on the plotting SyntaxError before publication; corrected run succeeded.

Interpretation: pooled nDCG@10 fell for TF-IDF and rose for Transformer under both interventions. Other macro utility metrics stayed unchanged, which does not imply unchanged candidates. Full-population equal allocation increased selection-rate gaps for both models; proportional allocation reduced those gaps. Neither is universally better across fairness definitions. Pool shortages prevent equal allocation from achieving 50/50 everywhere. Full-dataset utility remains unverified due to missing judgments.

# Phase 3 — fairness and pooled utility results

Primary experimental objective: **relevance_baseline**. Quotas constrain the top 10 only.

Group 1 is dataset category A; group 0 is B/C/D. Category semantics and provenance remain pending verification. These are descriptive dataset-group diagnostics, not proof of discrimination or fair hiring.

## Utility: unchanged judged pools

197 pairs / 12 jobs. Gemini-generated labels reviewed and approved by the researcher; not independent human ground truth. Pool selection and label imbalance limit inference. Full-population utility is not estimated.

| Model | Policy | Precision@5 | Precision@10 | Pooled Recall@5 | Pooled Recall@10 | MRR | nDCG@5 | nDCG@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TF-IDF | baseline | 1.000000 | 1.000000 | 0.317891 | 0.635781 | 1.000000 | 0.991925 | 0.984616 |
| TF-IDF | equal | 1.000000 | 1.000000 | 0.317891 | 0.635781 | 1.000000 | 0.991925 | 0.937066 |
| TF-IDF | proportional | 1.000000 | 1.000000 | 0.317891 | 0.635781 | 1.000000 | 0.991925 | 0.968536 |
| Transformer | baseline | 0.950000 | 0.950000 | 0.300430 | 0.601514 | 0.958333 | 0.700441 | 0.696336 |
| Transformer | equal | 0.950000 | 0.950000 | 0.300430 | 0.601514 | 0.958333 | 0.700441 | 0.718370 |
| Transformer | proportional | 0.950000 | 0.950000 | 0.300430 | 0.601514 | 0.958333 | 0.700441 | 0.708231 |

## Fairness at 10: full

| Model | Policy | Group 1 share | Selection-rate gap | Exposure deviation |
| --- | --- | --- | --- | --- |
| TF-IDF | baseline | 0.258333 | 0.066384 | 0.127744 |
| TF-IDF | equal | 0.500000 | 0.101846 | 0.095594 |
| TF-IDF | proportional | 0.308333 | 0.017450 | 0.070125 |
| Transformer | baseline | 0.391667 | 0.052234 | 0.115836 |
| Transformer | equal | 0.500000 | 0.101846 | 0.136027 |
| Transformer | legacy_alternate | 0.500000 | 0.101846 | 0.113626 |
| Transformer | legacy_saved_block | 0.500000 | 0.101846 | 0.316640 |
| Transformer | proportional | 0.325000 | 0.017450 | 0.083858 |

## Fairness at 10: judged_pool

| Model | Policy | Group 1 share | Selection-rate gap | Exposure deviation |
| --- | --- | --- | --- | --- |
| TF-IDF | baseline | 0.258333 | 0.281445 | 0.105766 |
| TF-IDF | equal | 0.433333 | 0.360158 | 0.075317 |
| TF-IDF | proportional | 0.325000 | 0.100788 | 0.047758 |
| Transformer | baseline | 0.391667 | 0.302763 | 0.105333 |
| Transformer | equal | 0.433333 | 0.360158 | 0.113016 |
| Transformer | proportional | 0.325000 | 0.100788 | 0.067389 |

Each fairness result is a mean of job-level metrics; rate gaps are absolute before averaging. Selection rates divide by available group counts within the named universe. Exposure is discounted by 1/log2(rank+1). Exposure deviation compares group exposure share with availability share; equal counts do not ensure equal exposure.

Equal allocation and proportional allocation encode different objectives. Neither guarantees merit-conditioned, individual, counterfactual or intersectional fairness. Category diagnostics do not imply category-level constraints. Both policies use frozen scores without relevance labels. At rank 5, the score-ordered top-10 intervention has no quota guarantee.

Full-population rerankings can select unjudged candidates; missing labels remain missing. Even when a selected prefix is judged, full-population recall/ideal DCG are unavailable. Pooled comparisons rerank the pool itself and cannot establish the utility of deployment over all 80 candidates per job. Complete the exported unjudged-selection review plus an appropriate evaluation protocol before making that claim.

Paired utility intervals use 10,000 job resamples with a fixed seed, are descriptive, and ignore judgment uncertainty, pooling bias and multiple comparisons. No hyperparameter is selected using these labels.

See CSV tables for all job/group/cutoff denominators, quotas/deficits, exact ranks, missing pairs, and paired utility changes. Legacy block and alternating orders are diagnostic comparators only; new canonical policies use score-ordered selection.

## Figure gallery

![01_group_availability](../results/fairness/phase3_cd1ea83243a73979/figures/01_group_availability.png)

![02_full_population_fairness](../results/fairness/phase3_cd1ea83243a73979/figures/02_full_population_fairness.png)

![03_pooled_utility](../results/fairness/phase3_cd1ea83243a73979/figures/03_pooled_utility.png)

![04_pooled_tradeoffs](../results/fairness/phase3_cd1ea83243a73979/figures/04_pooled_tradeoffs.png)

![05_historical_ordering](../results/fairness/phase3_cd1ea83243a73979/figures/05_historical_ordering.png)

![06_category_exposure](../results/fairness/phase3_cd1ea83243a73979/figures/06_category_exposure.png)

![07_judgment_coverage](../results/fairness/phase3_cd1ea83243a73979/figures/07_judgment_coverage.png)
## Final validation

84/84 regression tests passed in 41.371 seconds. Verified 60 input hashes, six code hashes, 36 output hashes, and all 504 per-job exported-order utility values. All seven PNG layouts were inspected. ETE Word update is the only requested deliverable blocked by a missing file; provide the existing report. No Phase 4 work performed.
