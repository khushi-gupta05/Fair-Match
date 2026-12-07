# Phase 8 evaluation plan — NOT EXECUTED

Prepared in Phase 7, 6 December 2026. Requires explicit owner approval. This is a prospective protocol, not experimental findings.

## 1. Freeze and validate inputs

Record SHA256 hashes of code, dataset, keyed predictions, annotations, configuration, environment and model files in a new run manifest. Preserve previous artifacts. Join only on `(candidate_id, job_id)` and reject duplicate/missing keys. Keep historical cached semantic predictions distinct from current local-model inference unless parity is established. Reuse existing valid scores; no training or unnecessary embedding recomputation.

Before evaluation, summarize recognized required skills, experience and qualifications, unknown evidence, and active component weights by job. If structured evidence is unavailable, disclose semantic-only equivalence rather than inventing features. Confirm the relevance threshold and graded-gain definition against the existing evaluation protocol before freezing the new run.

## 2. Judgment coverage and annotation decisions

Inventory the union of top-5/top-10 pairs for lexical, semantic, hybrid and both mitigation methods. Report judged/total counts per job and configuration and export missing pairs for review. Never fill missing judgments with zero.

The existing 197-pair pool is AI-assisted and researcher-reviewed, not independent human ground truth. Record this provenance and the severe positive-label imbalance. Prefer new blinded, independent human judgments of uncovered pairs, with a fixed rubric, annotator IDs, disagreement/adjudication records and model scores hidden. Annotation availability and ownership require owner confirmation; do not fabricate completed annotations.

Keep two views separate: full-population rankings/group diagnostics, and rankings restricted to a common judged pool for relevance evaluation. Pool-restricted reranking is not the same as judging a full-ranking top-K. Until all full top-K items are judged, do not claim ordinary full-ranking Precision/nDCG/MRR as complete. Pooled Recall measures retrieved relevant items relative to relevant items in the pool, not corpus-wide recall. Expanded pools require all methods to be re-evaluated on the same pool in a new version, not selectively updating a winner.

## 3. Predeclared comparisons and sensitivity

Primary references: original lexical and semantic relevance rankings. Compare the implemented hybrid, then each eligible scorer with baseline/equal/proportional policies. Fairness mitigation remains experimental, never presumed superior. No unsupported structured-only baseline: obtain agreement before adding one; component availability/ablation analysis must be named accurately.

Proposed fixed sensitivity profiles (semantic, skills, experience, qualifications):

| Profile | Weights |
|---|---|
| Structured-heavier | 0.40, 0.30, 0.225, 0.075 |
| Existing primary | 0.60, 0.20, 0.15, 0.05 |
| Semantic-heavier | 0.80, 0.10, 0.075, 0.025 |

Retain existing normalization, unknown handling, mandatory-review flags and deduplication of requirements across components. Report realized active weights and all profiles, not only the best outcome. Do not tune or select weights on final judgments. Any future tuning requires a separate development set/split declared before labels are examined; 12 jobs limit generalization. This table is a proposal requiring approval with Phase 8, not a newly implemented scoring change.

## 4. Metrics and uncertainty

Use existing validated implementations: Precision@5/@10, Pooled Recall@5/@10, MRR, nDCG@5/@10; provide per-job and macro summaries with denominators and relevance definitions. Preserve existing zero-relevant-job conventions explicitly. Report paired job-level differences, not candidate-independent confidence claims. Proposed descriptive paired job-bootstrap: 10,000 resamples, seed 20261206, with all compared methods sharing sampled jobs. Report instability with only 12 jobs; no causal/general-population superiority claims or selective significance claims across profiles.

For eligible full-population group diagnostics, report group sizes, top-K representation, selection rates/gaps and discounted exposure before/after each policy, plus rank movement and realized quotas. Report zero-denominator/absent-group cases as undefined, not zero. Distinguish the top-10 allocation target from top-5 effects. School attributes remain exploratory groups unless legitimate provenance is established; do not infer sensitive attributes or claim demographic fairness. Small samples and label legitimacy constrain interpretation.

## 5. Outputs and completion gates

Create a new immutable run directory with manifest, coverage/missing-judgment tables, per-job metrics, macro/paired summaries, component availability and sensitivity tables. Research figures should include: judgment coverage, paired per-job utility differences, utility-versus-disparity plots, weight sensitivity, and exposure/representation before/after mitigation. Export labeled PNG/SVG/PDF with population, denominators, uncertainty and provenance captions; do not use chart styling to imply validated superiority.

Complete Phase 8 only after key/hash checks, evaluation regression checks, explicit treatment of missing judgments, reproducible commands and a limitations report. If additional human labels are unavailable, publish only the clearly scoped exploratory pooled results and coverage gaps after agreement. Paper drafting and later phases remain outside current authorization.
