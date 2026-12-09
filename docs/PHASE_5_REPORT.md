# Phase 5: experimental hybrid scoring and cached pipeline

6 December 2026. Phase 5 implementation delivered with conservative extraction limitations. No Phase 6, Streamlit, final comparative experiments, model training, paper or ETE work performed.

## Methodology

[hybrid.py](../src/fairmatch/hybrid.py) implements a fixed, untuned hypothesis: semantic 0.60, skills 0.20, experience 0.15, qualifications 0.05. Semantic matching remains dominant; skills receive the largest structured allocation; qualification weight is deliberately small because recognition is narrow. These are engineering priors, not empirically justified optimal weights. No final relevance judgments were consulted for weight selection. Future sensitivity analysis needs a separate development protocol.

Cosine is mapped from [-1,1] to [0,1] by (cosine+1)/2; it is not calibrated suitability probability. Unknown structured components are null and omitted; remaining weights are renormalized. Every contribution and active weight is exported. This avoids treating unknown as confirmed absence, but produces evidence-dependent scales and can reward candidates with explicit documentation. Compare only with these limitations disclosed.

Required-skill evidence coverage is reported separately. To avoid penalizing missing evidence, its scoring component is conservatively 1 only when every recognized explicit required skill has support, otherwise unknown. It is **not** a validated graded skill-satisfaction estimator. Mandatory unresolved requirements generate review flags, not rejection or an additional score deduction. Degree/experience requirements are deduplicated by kind/name; a years-qualified skill is assigned to experience only, avoiding its reuse in skill coverage. Repeated inconsistent requirements still need review; no claim of comprehensive requirement resolution is made.

## Six approved objectives

| Objective | Status and evidence |
| --- | --- |
| 1. Evidence-backed experience/qualifications | Partial, implemented restricted extraction: integer years with exact recognized domain, bachelor/master/PhD mentions with source spans. No overlapping-date sums, field equivalence, certification validity, degree hierarchy or independently verified credentials. Negative/optional/alternative/future-oriented clauses excluded conservatively. Sufficient stated years support a component; shorter mentions remain unknown because they may not describe total experience. |
| 2. Hybrid scoring | Implemented experimental semantic plus evidence-conditioned structured components and mandatory review flags. Optional/unspecified skills are not promoted to mandatory requirements. |
| 3. Weighting/normalization/unknown policy | Implemented and disclosed above; no judgment tuning, no unknown-to-failure conversion, no double mandatory penalty. Semantic and lexical evidence may remain correlated; this is not statistical independence. |
| 4. Unified ranking configurations | Implemented [pipeline.py](../src/fairmatch/pipeline.py): lexical, semantic and hybrid, each with baseline/equal/proportional mitigation. Uses saved scores and validated reranker through temporary adapters; original score fields retained. No new embedding inference. |
| 5. Transparent explanations | Actual numeric contributions, required evidence, review flags, baseline/reranked positions and policy reason exported. Lexical explanations remain lexical evidence, not Transformer attribution. Mitigation is distinguished from score changes. |
| 6. Validation | Seven new unit/integration tests exercise arithmetic, unknowns, negation, domain alignment, school-proxy exclusion, saved-order parity and preservation. Full existing suite run; final targeted suite passed 7/7 in 4.020 seconds. |

## Reproducibility and use

Existing venv, no installations. API: `rank_candidates(rows, mode, mitigation)`; schema uses saved prediction fields with unique candidate/job keys. Deterministic ties reuse original model rank and candidate ID. Duplicate pairs, unknown modes, invalid cosine and invalid weights fail.

CLI (prepared; no full-dataset hybrid evaluation executed):

```powershell
$env:PYTHONPATH = 'src'
& '.venv/Scripts/python.exe' -B -m fairmatch.pipeline --mode hybrid --mitigation baseline
```

The CLI validates the frozen cached prediction hash, publishes rankings with code/input/output hashes under a content-addressed results/pipeline run, and refuses different existing output bytes. It computes no evaluation metrics. New resumes require separately validated scoring; cached mode does not pretend to score unseen text semantically. Original model revision pinning and embedding-cache reconstruction remain pending because historic scores do not establish a pinned model provenance.

Tests: `python -B -m unittest discover -s tests -v`; then targeted `-p test_pipeline.py` after the final conservative extraction adjustment. Integration uses one existing 80-candidate job as a smoke fixture, not a new scientific experiment. Existing all-pair evidence and Phase 3 integration regression tests remain in the full suite.

## Files and limitations

Created [hybrid.py](../src/fairmatch/hybrid.py), [pipeline.py](../src/fairmatch/pipeline.py), [test_pipeline.py](../tests/test_pipeline.py) and this report; updated progress/audit status. Previous datasets, scores, experiments and source modules are preserved. No hybrid comparison metrics are claimed.

Structured extraction is narrow, rule-based and not independently human validated. Compound skill domains, decimal/range years, section-level requirements, qualifications with fields/certifications, contradictory duplicate requirements and ambiguous clauses need further work. Exact degree mentions are self-reported lexical evidence, not credential verification. The current dataset's largely unspecified requirements may leave hybrid scoring effectively semantic-only; feature availability must be assessed before any final comparison. Educational categories are not qualification or legitimate demographic labels by assumption; mitigation remains exploratory.

**Phase 6 readiness:** ready for a prototype exposing these implemented cached-score configurations and uncertainty, after explicit approval. Not ready to advertise production qualification assessment or scientifically validated hybrid superiority. No missing paper blocks development. Larger extraction validation and weight sensitivity are remaining research work, not fabricated completed features. Stop before Phase 6.

Final regression outcome: 109/109 tests passed in 40.221 seconds; final targeted seven tests passed after the extraction adjustment. No editor diagnostics in the new scoring/pipeline modules.
