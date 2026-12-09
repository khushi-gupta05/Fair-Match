# Phase 8A: final evaluation readiness

Only readiness preparation is authorized. No final relevance metrics, weight sweeps, new labels, inference, training or paper writing were performed.

## Frozen primary configuration

The [readiness manifest](../results/readiness/phase8a/manifest.json) freezes source/code hashes and primary weights: semantic .60, skills .20, experience .15, qualifications .05. Cached historical semantic scores are reused; current local-model revision equivalence remains unverified. Existing semantic normalization `(cosine+1)/2`, active-weight renormalization, unknown-component omission, mandatory-review flags and requirement deduplication remain unchanged. No test-judgment tuning occurred. Original lexical/semantic baselines remain primary references; experimental allocation is not a hiring policy.

## Coverage and annotation deliverables

[Coverage](../results/readiness/phase8a/coverage.csv) contains all 12 jobs, K=5/10 and nine scorer/policy combinations (216 records). [Rankings](../results/readiness/phase8a/rankings.csv) contains 8,640 ranked entries generated using the existing pipeline without model inference. This is coverage preparation, not utility evaluation.

[Blinded annotation sheet](../results/readiness/phase8a/blinded_annotation.csv) contains only previously unjudged pairs, deduplicated across configurations and cutoffs. Labels, annotator IDs and notes are blank. Opaque IDs and deterministic shuffled order conceal originating scorer, scores, ranks and group columns. Raw resume/job text is preserved: this is model-source blinding, not demographic anonymization. Keep the [PRIVATE key](../results/readiness/phase8a/PRIVATE_annotation_key.csv) with the coordinator and do not send it to annotators. The key identifies each introducing configuration and cutoff, including hybrid and fairness-aware additions.

Use the existing [0–3 rubric](annotation_protocol.md): 0 no meaningful alignment; 1 limited alignment; 2 reasonable alignment with important gaps; 3 strong supported alignment. Assess resume evidence rather than inferred credentials; unknown evidence is not confirmed missing competence. Prefer independent blinded human review, record reviewer/date and adjudication outside the score-free sheet, and validate returned IDs, integer labels, unchanged texts and completeness before merging into a new pool version. No automatic labeling is permitted. Prior labels remain AI-assisted/researcher-approved, not independent ground truth.

## Comparative protocol fixed before evaluation

Use the [Phase 8 plan](PHASE_8_EVALUATION_PLAN.md) with these clarifications: all methods use the same versioned judged pool; binary relevance is >=2 and graded labels remain 0–3 with the existing evaluator's gain definition. Evaluate Precision@5/10, pooled Recall@5/10, MRR and nDCG@5/10 on that common pool. Full-population top-K coverage is a separate diagnostic. Even complete top-K judgments do not establish full-population Recall, ideal DCG or unrestricted MRR; disclose universe and denominator. Never fill unjudged pairs with zero.

Sensitivity profiles are predeclared as (.40,.30,.225,.075), primary (.60,.20,.15,.05), and (.80,.10,.075,.025). These were NOT executed; their newly selected pairs will need a separate coverage check before any full-ranking utility claim. Report all profiles and actual active component weights; do not choose weights using final labels. Retain tied-score ordering and unknown handling. If no structured evidence is available, report semantic-equivalent behavior rather than claim a hybrid benefit. No standalone structured-only scorer currently exists.

Trade-off analysis will compare baseline/equal/proportional policies within each scorer, with per-job utility changes, group sizes, representation, selection-rate gaps, exposure and rank movements. Separate full-population group diagnostics from pooled utility, explicitly noting that reranking in a pool differs from restricting a full ranking. Top-10 allocation does not impose a top-5 quota. Undefined group denominators remain undefined. Proposed paired job bootstrap: 10,000 resamples, seed 20261206; descriptive uncertainty with only 12 jobs, no selective superiority claims. Final evaluation requires Phase 8B approval.

## Provenance and defensible interpretation

Reviewed [data card](data_card.md) and existing phase reports: A maps to binary 1 and B/C/D to 0, but original creator, category meanings, real/synthetic origin, consent and legitimacy remain not verified. Counts, selection and exposure differences can describe these recorded groups; they do not establish demographic fairness, discrimination, qualification or a justified selection policy. No sensitive attributes were inferred. Missing research papers are not technical blockers.

## Six-objective mapping

| Research objective | Planned evidence / limit |
|---|---|
| Transformer cosine matching | Cached semantic baseline with source hashes; historical model revision limitation disclosed. |
| Combined structured/semantic scoring | Fixed hybrid and sensitivity profiles; component availability and conservative extraction limits reported. |
| Evidence-backed explanations | Existing spans/contributions and rank reasons; independent human correctness review still pending. |
| Reproducible model comparisons | Common pool and versioned outputs for lexical/semantic/hybrid plus policies; standalone structured-only comparison absent. |
| Ranking quality and disparities | Scoped pooled metrics and separate exploratory full-population group diagnostics; no demographic-fairness claim. |
| Transparent methodology | Manifest, blank annotation sheet, private key, coverage and limitations retained. |

## Validation and readiness

Seven existing pipeline regression tests passed (6.995 seconds); no editor diagnostics in the new [readiness module](../src/fairmatch/readiness.py). Generation assertions check cached-input hash, 960 unique prediction keys, 197 unique pool keys, pool containment, 12 jobs with 80 ranks each, complete rank permutations, annotation deduplication and blank labels. Existing data/results are read-only; new outputs refuse changed-content overwrites.

Command: `PYTHONPATH=src` then `.venv/Scripts/python.exe -B -m fairmatch.readiness`. No new dependencies. Primary outputs are ready for annotation coordination. Phase 8B readiness is conditional on explicit approval and a decision to obtain missing labels or restrict claims to the existing common judged pool. Sensitivity coverage is pending its authorized execution; independent annotation provenance, group legitimacy and historical model parity remain limitations, not fabricated evidence. STOP after 8A.

## Completed output validation — 7 December 2026

The interrupted generation finished successfully. Resumed work read and validated saved outputs only; ranking generation and earlier seven passing pipeline tests were not repeated. Every input/code and output SHA256 in the manifest matches. Verified 216 coverage records, 8,640 ranking records, 41 unique annotation IDs and 41 blank labels. No broken output was found.

Coverage below is judged selections / total selections aggregated over all 12 jobs, not relevance performance:

| Scorer | Policy | K=5 | K=10 |
|---|---|---|---|
| Lexical | Baseline | 60/60 | 120/120 |
| Lexical | Equal | 60/60 | 99/120 |
| Lexical | Proportional | 60/60 | 112/120 |
| Semantic | Baseline | 60/60 | 120/120 |
| Semantic | Equal | 60/60 | 105/120 |
| Semantic | Proportional | 60/60 | 112/120 |
| Hybrid | Baseline | 60/60 | 120/120 |
| Hybrid | Equal | 60/60 | 105/120 |
| Hybrid | Proportional | 60/60 | 112/120 |

The deduplicated union needs **41 new judgments**, not the sum of missing selections across configurations. Primary hybrid adds no unjudged top-10 pair; mitigation introduces the uncovered pairs. Matching coverage counts do not prove identical rankings or hybrid superiority. Per-job new annotation counts: job000=1, job001=3, job002=1, job003=5, job004=6, job005=4, job006=4, job007=2, job008=4, job009=2, job010=6, job011=3. Completing these sheets would expand the current 197-pair pool to 238 unique pairs, subject to return validation. Sensitivity rankings may require further judgments.

**Phase 8A complete.** Phase 8B is technically ready for an explicitly approved, scoped evaluation, but complete primary top-10 coverage requires the 41 human judgments. Approval and annotation arrangements remain pending. Existing labels are AI-assisted/researcher-reviewed; additional labels do not retroactively make the whole pool independently annotated. No final comparison or paper writing has started.