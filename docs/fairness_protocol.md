# Phase 3 fairness protocol

Status: **approved 4 December 2026**. Original relevance ranking remains primary.
School category is not candidate qualification. Equal and proportional allocations
are exploratory mitigation comparisons, neither a default selection policy.
Group provenance and legitimacy remain unverified; no mitigation is presumed superior.
Configuration: [phase3_decisions.json](phase3_decisions.json). No later phase is authorized.

## Scope and definitions

Use the existing predictions and frozen Phase 1/2 evidence. No training, inference,
new labels, paper rewrite, explainability changes or application work. Preserve
all previous artifacts. Paper alignment remains Pending verification, non-blocking.

The data encode category A as `is_top_school=1` and B/C/D as 0. Category meanings,
assignment process and institutional-quality validity are **Pending verification**.
These are dataset-defined educational groups, not inferred protected demographics.
Fairness here means a specified allocation objective, not a claim of fair hiring.

Candidate populations are kept separate:

- **full:** 960 pairs; 80 candidates for each of 12 jobs. Measure group membership,
  selection and exposure. Export missing-judgment coverage. Do not estimate
  full-population relevance utility from partial judgments.
- **judged_pool:** the unchanged 197 pairs (14–19 per job), independently reranked
  within each job. Measure both fairness and utility on exactly that pool.
  Equal/proportional targets use its own group availability. This is conditional
  pool evaluation, not a substitute for evaluating a full-population reranker.

Judgments were Gemini-generated, subsequently reviewed/approved by the researcher.
They are not independent human ground truth. Preserve all labels and uncertainty
flags. Missing labels stay missing; zero is a real label, not a missing-value code.

## Experimental policies and canonical ordering

Approved primary objective: job-relevant ranking, explainability, fairness auditing
and experimental mitigation. Compare equal and proportional allocation separately.
Run both policies on TF-IDF and Transformer scores. No new matching model.

The canonical implementation is `quota-score-order-v1` in
[reranking.py](../src/fairmatch/reranking.py). For a job with N candidates:

1. Sort by descending frozen model score, ascending original model rank, then
   candidate ID. Never use relevance judgments in selection or tie breaking.
2. Set effective selection size to min(10,N). Equal weights are (0.5,0.5),
   including when one group is absent. Proportional weights are (N0/N,N1/N).
3. Convert weighted seats to integer quotas by floor plus largest fractional
   remainder. A tied extra seat goes to the group whose best candidate ranks
   higher; group ID is the final fallback. This rule handles odd K for reuse.
4. Take the highest-scoring candidates within each quota. Fill infeasible seats
   by the best remaining scores. Export requested/achieved counts and deficits.
5. Sort the selected set by the original score ordering, then append every
   unselected candidate in original score order. Return a complete permutation.

This maximizes summed frozen similarity for the feasible fixed counts; it does
not optimize judged relevance. Guarantees apply at **selection cutoff 10** only.
Rank-5 metrics diagnose the first five positions of this same ranking; do not
claim a 50/50 or proportional guarantee at every prefix. Category-level quotas,
merit constraints, stochastic exposure optimization and tuned utility bounds are
not implemented. They require separate research decisions, not silent additions.

Historical comparisons from [the original notebook](../notebooks/01_dataset_analysis.ipynb):

| Variant | Evidence | Order |
| --- | --- | --- |
| Score-ordered equal selection | Cells 17–18, 42, 50 | Per-group selection then combined score sort; historical shortage handling incomplete |
| Alternating selection | Cells 64–65 | Group 0 first, then group 1, alternating; remaining candidates score sorted |
| Saved block order | Cell 75 and saved predictions | Five group-1 candidates followed by five group-0 candidates, deficit fill, remaining score sorted |

Verify the last reconstruction against all saved ranks; use the saved ranks as
authoritative. Compare ordering/exposure on the full population. Do not label
the historical proxy-relevance metrics as results on the approved judgments.

## Metrics and denominators

For diagnostic K in {5,10}, S=min(K,N), Ng available candidates in group g,
and sg selected candidates in group g:

- Availability share = Ng/N.
- Selection share = sg/S (composition of the selected list).
- Selection rate = sg/Ng (chance of selection within the available group).
- Absolute binary selection-share gap = |s1/S − s0/S|.
- Absolute binary selection-rate gap = |s1/N1 − s0/N0|.
- Symmetric selection-rate ratio = min(rate0,rate1)/max(rate0,rate1).
  This is descriptive; no legal threshold or compliance conclusion is attached.
- Position exposure = 1/log2(r+1) at rank r≤K; zero below K. This is an explicit
  attention proxy, not a measured recruiter behavior model.
- Group exposure = sum of position exposure assigned to its candidates.
- Exposure share = group exposure / total exposure.
- Exposure per candidate = group exposure / Ng, including unselected candidates.
- Exposure deviation = |group-1 exposure share − group-1 availability share|.
- Representation deviation = |group-1 selection share − group-1 availability share|.

Absent groups have zero selected counts/shares when S>0, but undefined rates and
per-candidate exposure. Binary rate/share gaps are NA if either group is absent;
availability-based deviation remains defined for a nonempty population.
Empty populations have undefined shares; zero-denominator ratios are NA.
Groups with zero selections but positive availability have a genuine zero rate.
S<K is disclosed as ineligible at the requested K; no silent padded candidates.
All actual jobs have at least 10 candidates. Report A/B/C/D separately as
diagnostics without inventing category meanings or imposing extra quotas.

## Utility and comparison

Reuse [Phase 2 metric functions](../src/fairmatch/evaluation.py) and
[evaluation protocol](EVALUATION_PROTOCOL.md). Report P@5/10, pooled Recall@5/10,
full-pool MRR and nDCG@5/10 (gain 2^label−1; IDCG from the whole judged job pool).
The metric input order is the exact exported order, never resorted for evaluation.
Reuse saved baseline values and verify its ranked candidate IDs against Phase 2.
All group/utility joins use `(candidate_id,job_id)`.

Macro-average per job; absolute differences are taken before aggregation. Report
eligible job counts. Utility changes are paired against the same model's unchanged
baseline. Descriptive 95% percentile intervals use 10,000 paired job resamples,
seed 20261202, and linear interpolation. No statistical significance, causal,
generalization or multiplicity-adjusted claim. Fixed policies are not tuned on
these labels. Twelve jobs, pooled selection, 191/197 binary positives, annotation
uncertainty and unknown data provenance constrain conclusions.

## Reproducibility and completion checks

Verify all frozen Phase 2 inputs, outputs and code hashes before analysis, plus
the Phase 1 snapshot. Record current protocol, decision, notebook and code hashes.
Publish immutable content-addressed outputs under [results/fairness](../results/fairness/).
Export exact ranks, binary/category metrics, denominators, deficits, missing pairs,
per-job/macro utility, paired changes, and PNG/SVG/PDF figures. Inspect figure layouts.
Validate deficits/absence/small K/ties, permutations, hand-calculated exposure,
brute-force quota optimality on small fixtures, baseline parity, export/evaluation
identity, frozen input preservation and output manifest integrity.

Research context: position exposure is motivated by
[Singh and Joachims, *Fairness of Exposure in Rankings*](https://arxiv.org/abs/1802.07281).
This project's deterministic quota heuristic is not their optimization algorithm.
Likewise, [Zehlike et al., *FA*IR*](https://chato.cl/papers/zehlike_2017_fair_top-k_ranking_algorithm.pdf)
studies ranked group constraints; this implementation does not claim its
statistical prefix guarantees. These references motivate distinctions, not a
claim that an established algorithm has been reproduced.
