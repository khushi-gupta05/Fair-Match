# FairMatch pooled ranking evaluation protocol

Protocol: **fairmatch-pooled-v1**, approved Phase 1 methodology recorded in
[phase1_decisions.json](phase1_decisions.json). This defines future Phase 2 metrics;
no model-comparison metrics are calculated in Phase 1.

**Phase 2 authorization, 1 December 2026:** the owner has now approved Phase 2
only and explicitly requested cutoffs **K=5 and K=10**, plus full-pool MRR.
The implementation will calculate those seven metrics and generate research figures.
The unchanged Phase 1 labels/scores are frozen inputs. See
[phase2_decisions.json](phase2_decisions.json) for the recorded scope and deterministic
paired job-bootstrap settings (10,000 resamples, seed 20261201). These lightweight
intervals describe uncertainty across the observed jobs, not annotation reliability
or generalization beyond the selected pools. No new baseline, training or fairness
experiment is included. Phase 3 remains unauthorized.

## Dataset and provenance

Use the [versioned pooled dataset](../results/audit/phase1_86c601b9a3b430aa/pooled_evaluation_dataset.csv).
Each row joins the researcher-approved Gemini judgment to both saved model scores
by `(candidate_id, job_id)`, with exact text agreement and one-to-one keys.
The 197 labels remain unchanged. All flags remain attached; none causes an implicit
exclusion. See [annotation protocol](annotation_protocol.md) for provenance and limitations.

The 763 source pairs outside this pool are individually listed in
[excluded_unjudged_pairs.csv](../results/audit/phase1_86c601b9a3b430aa/excluded_unjudged_pairs.csv).
They are excluded only because they were not judged in the approved pool, never
assigned relevance zero. There are no unmatched/excluded judged pairs. The pipeline
aborts and reports missing/extra keys rather than silently narrowing a failed join.

## Ranking universe, jobs, ties and cutoffs

For job j, J_j is its complete approved judged pool. Restrict each model to exactly
J_j and sort descending by its stored full-precision score. Reassign positions
1..|J_j| for evaluation. Keep jobs separate; do not rank or average candidates
across jobs. This is the user's approved judged-pool evaluation, superseding the
earlier proposal to retain original full-population positions.

Retain original exported ranks as provenance. To preserve their existing tie order,
break exact score ties by that model's original rank, then candidate_id ascending
as a defensive final key. Do not round scores before sorting. This is deterministic
and label-independent; the earlier notebook uses rank(method="first").

The approved cutoffs are K=5 and K=10; K=10 matches the original pooling workflow.
Any further cutoffs must be declared before additional comparisons. For any K, a job
with fewer than K judged candidates is ineligible for P@K, pooled Recall@K and
nDCG@K; report its ID/count/reason and do not silently replace K with pool size.
All current jobs have at least 14 judgments and are eligible at K=10.

| Job | Judged pairs | Relevant (label >= 2) | TF-IDF coverage | Transformer coverage |
| --- | ---: | ---: | ---: | ---: |
| job000 | 15 | 14 | 15/15 | 15/15 |
| job001 | 18 | 17 | 18/18 | 18/18 |
| job002 | 18 | 18 | 18/18 | 18/18 |
| job003 | 16 | 14 | 16/16 | 16/16 |
| job004 | 15 | 14 | 15/15 | 15/15 |
| job005 | 16 | 15 | 16/16 | 16/16 |
| job006 | 19 | 19 | 19/19 | 19/19 |
| job007 | 15 | 15 | 15/15 | 15/15 |
| job008 | 16 | 16 | 16/16 | 16/16 |
| job009 | 14 | 14 | 14/14 | 14/14 |
| job010 | 18 | 18 | 18/18 | 18/18 |
| job011 | 17 | 17 | 17/17 | 17/17 |

Source: [judged_pool_coverage.csv](../results/audit/phase1_86c601b9a3b430aa/judged_pool_coverage.csv).
These are label/coverage counts, not model-quality results.

## Metric definitions

Let rel_i be the original 0–3 label at judged-pool rank i; b_i = 1[rel_i >= 2].
Let R_j be the total number of relevant judged pairs in J_j.

- **Precision@K:** sum(b_i, i=1..K) / K.
- **Pooled Recall@K:** sum(b_i, i=1..K) / R_j. The denominator is the judged
  pool only. Never report this as full-dataset recall.
- **MRR:** RR_j = 1 / first rank with b_i=1, searching the entire judged pool.
  RR_j=0 if there is no relevant judged candidate. MRR is the arithmetic mean
  of RR_j over jobs with a nonempty complete judged pool. This is not MRR@K.
- **nDCG@K:** gain(rel)=2^rel−1. DCG@K = sum((2^rel_i−1)/log2(i+1), i=1..K).
  IDCG@K sorts the same J_j's original graded labels descending. nDCG@K is
  DCG@K / IDCG@K, with this explicitly pool-relative ideal ranking.

For R_j=0, pooled Recall@K is undefined: report NA and omit that job from the
recall macro-average, with an explicit eligible-job count. Precision remains zero
and RR remains zero. If IDCG@K=0, nDCG@K is undefined: report NA and omit it from
the nDCG macro-average. A job containing only label-1 judgments has R_j=0 but
positive graded gains, so its nDCG can still be defined. If no jobs are eligible,
the aggregate is NA, not zero. This policy currently excludes no jobs at K=10.

Each metric is macro-averaged over its eligible jobs, each job weighted equally.
Report per-job results, eligibility and denominators. Use the identical eligible
job set for each model for a given metric. Never substitute candidate-weighted
micro-averages without a documented rationale and approved change.

## Missing data, concerns and reproducibility

The Phase 1 builder rejects blank/invalid labels, duplicate keys, missing model
scores, nonfinite scores, changed texts, or incomplete/extra pool membership. Both
models must cover the same approved pairs. Do not proceed by inner-joining away
failures. A future intentionally revised pool must receive a new manifest and
report every excluded pair with a reason.

Keep 90 explicit borderline labels and other flagged rows in the approved primary
pool unchanged. Any sensitivity analysis, exclusion or relabeling is a separate
declared decision, not an undocumented implementation detail.

The manifest records source, protocol, implementation and output hashes. The
workbook hash binds the owner's review approval. Reuse existing scores; do not
regenerate embeddings merely to evaluate saved predictions.

## Interpretation limits

The pool was formed from these two models' top-10s, so selection favors candidates
they retrieve. It is neither random nor exhaustive. All conclusions must be scoped
to these 12 job-specific pools and these AI-generated, researcher-reviewed labels.
Recall and ideal DCG outside the pool are unknown. Results cannot automatically
generalize to all 960 candidates, other models, other jobs or real hiring.

191 of 197 labels meet the binary threshold; seven job pools contain only binary
positives. Binary metrics therefore have limited discrimination in this snapshot.
Do not alter the approved threshold or labels to make models differ. Graded nDCG
retains the distinction between labels 2 and 3, but shares pooling and label-quality
limitations. No superiority conclusion has been established here.

This comparison covers TF-IDF and Transformer. The 15 unjudged exported fairness
selections do not justify imputing zeros or expanding this pool without approval.
Phase 1 readiness is recorded in [PHASE_2_READINESS.md](PHASE_2_READINESS.md).
Explicit Phase 2 approval has been received; no later phase is authorized.
