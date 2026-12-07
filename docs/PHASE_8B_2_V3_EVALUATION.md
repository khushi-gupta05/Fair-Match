# Corrected v3 comparative evaluation — 7 December 2026

Completed using frozen scores and amended 285-pair annotations. No extraction/inference/training, weight tuning, label changes or paper writing. [Runner](../src/fairmatch/evaluate_v3.py), [results directory](../results/final/phase8b2_v3_comparison/), [all aggregate metrics](../results/final/phase8b2_v3_comparison/RESULTS.md).

## Basis

Four scorers (lexical, semantic, original hybrid v1, corrected hybrid v3), three policies, 12 jobs and three common judged universes: 285, 254 excluding exactly 31 bulk-only approvals, and historical 238. Each method is restricted to the same job-specific pool before reranking. Labels >=2 are relevant; graded gain is 2^label−1. P@5/10, pooled Recall@5/10, full-pool MRR and nDCG@5/10 reported per job and as unweighted job means. All 12 jobs are eligible throughout. Unknown labels are never zero-imputed. Full ranking coverage is separate from pool-relative utility.

## Main common-285 results

| Scorer/policy | P5 | P10 | Pooled R5 | Pooled R10 | MRR | nDCG5 | nDCG10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lexical baseline | 1 | 1 | .224523 | .449046 | 1 | .991925 | .984616 |
| Semantic/v1 baseline | .95 | .95 | .213110 | .425231 | .958333 | .700441 | .696336 |
| v3 baseline | 1 | 1 | .224523 | .449046 | 1 | .847594 | .824149 |
| v3 equal | 1 | .991667 | .224523 | .445423 | 1 | .847594 | .800998 |
| v3 proportional | 1 | .991667 | .224523 | .445423 | 1 | .847594 | .819883 |

V3 baseline improves nDCG@10 by .127813 relative to semantic/v1 on the SAME pool, but remains .160468 below lexical. Equal/proportional reduce v3 nDCG@10 by .023151/.004266 relative to v3 baseline. These support a scoped benefit from adding partial skill evidence to semantic ranking, not hybrid superiority over lexical or general hiring effectiveness. No statistical-significance claim is made. Original experience/qualification contributions remain unavailable; explanation correctness and demographic fairness are not established by these metrics. This turn does not rerun fairness diagnostics or imply quotas establish fairness.

## Separate logic and pool effects

[Metric differences](../results/final/phase8b2_v3_comparison/metric_differences.csv) exports paired per-job contrasts for v3-minus-v1 at fixed pool, and 285-minus-238/254 at fixed scorer/policy. [Ranking changes](../results/final/phase8b2_v3_comparison/ranking_changes.csv) records each candidate's v1/v3 pool ranks and positions gained at fixed universe. Per-job and full ordered pool tables are saved separately.

Historical 238-pair lexical/semantic/v1 results reproduced to 1e-12. V3 baseline nDCG@10 is .914122 on 238 versus .824149 on 285; that difference reflects changed candidate universe/labels/ideal ordering, NOT a new scoring regression. Baseline lexical nDCG remains .984616 across those pools while pooled Recall@10 decreases from .538330 to .449046 because the judged relevant denominator expanded. Proportional quotas also depend on the chosen pool composition. Do not conflate these effects with implementation changes.

## Bulk-approval sensitivity

Without the 31 bulk-only approvals, pool-restricted v3 nDCG@10 is .866332 baseline, .840314 equal, .847488 proportional, versus .824149/.800998/.819883 on 285. P@10 remains 1/.991667/.991667. This is a universe-inclusion sensitivity, not a causal estimate of annotation bias. The 254 subset still contains AI-generated judgments and is not independent human ground truth.

Saved FULL v3 rankings on the 254 judged subset have only 55/60 judged top-5 selections for each policy, and top-10 coverage 99/120 baseline, 98/120 equal, 97/120 proportional. Therefore subset results are computed ONLY after explicit pool restriction; full-ranking utility with incomplete judgments is not reported. All three primary-v3 policies have complete top-5/top-10 coverage on 285. Coverage for all compared scorers/universes is in [coverage.csv](../results/final/phase8b2_v3_comparison/coverage.csv). Excluded pairs are unjudged in the sensitivity view, never irrelevant. Independent blinded re-review remains necessary to evaluate actual label bias.

## Validation and reproducibility

432 per-job metric vectors checked against independently expressed precision, recall, DCG/IDCG and reciprocal-rank formulas. Deterministic reranking verified against reversed input order for every case. A second lightweight complete run verified byte-identical saved outputs. Historical metric parity passed; frozen input/output hashes checked before and after execution. No editor diagnostics. Manifest records source hashes and checks. These are runtime assertions, not proof of human annotation validity.

Run from root: set PYTHONPATH=src, then `.venv/Scripts/python.exe -B -m fairmatch.evaluate_v3`. Existing saved predictions/v3 scores are reused. The runner refuses changed output bytes. No random sampling was used in this comparison; no new uncertainty intervals or significance tests are claimed.

Annotation limitations: 238 original-provenance judgments, 16 ChatGPT individually reviewed and 31 ChatGPT bulk-approved without confirmed individual review. None is independent human ground truth. Positive-label imbalance, pooling selection, educational-information visibility and lexical evidence preference limit generalization. The same evaluated labels have been visible during earlier diagnostics; rules were not tuned on these outcomes, but an independent future holdout would strengthen confirmation.

STOP: corrected comparison completed and validated. No paper writing or Phase 9.