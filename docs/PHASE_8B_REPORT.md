# Phase 8B — completed 7 December 2026

## Annotation validation and provenance

The supplied file was [completed_annotation.csv](../results/readiness/phase8a/completed_annotation.csv), despite the message referring to completed_annotation(1).csv. All 41 IDs match the original template uniquely, job/resume text matches exactly, and all labels are integers 0–3. New distribution: 5 label-1, 31 label-2, 5 label-3, no label-0. The owner explicitly personally reviewed and approved these Gemini-assisted annotations. This is an owner declaration, not independent observation or inter-rater agreement. The derived [validated copy](../results/final/phase8b/validated_annotations.csv) sets every annotator_id to gemini_assisted_human_reviewed; the submitted original remains unchanged.

Merged 197 original judgments with 41 nonoverlapping new judgments by candidate/job keys, preserving old labels. The [merged pool](../results/final/phase8b/merged_judgments.csv) has 238 pairs: 11 label-1, 93 label-2, 134 label-3; 227 binary relevant. Original datasets, annotation files and prior results are unchanged. Text remains in immutable source files and joins through pair keys.

The annotation sheet hid model names, scores, ranks and explicit group columns, but educational information in raw resumes remained visible. This is not school-blinded annotation. Reviewer expectations or school cues may influence relevance judgments; no causal fairness claim or unbiased independent human ground truth is established. Gemini prompt/version and independent annotation reliability are not verified.

## Execution, coverage and protocol

[Experiment runner](../src/fairmatch/final_experiments.py) reuses historical cached lexical/semantic scores, validates all Phase 8A frozen hashes, and checks primary hybrid score parity for all 960 pairs. No embedding inference, training or weight tuning occurred. All 15 configurations (lexical, semantic, primary hybrid and two sensitivity profiles, each with three policies) have complete full-ranking top-5/top-10 judgment coverage across all 12 jobs. No additional sensitivity annotations were needed. See [coverage](../results/final/phase8b/coverage.csv).

Utility is evaluated consistently by reranking within the common 238-pair judged pool. Metrics: P@5/10, pooled R@5/10, full-pool MRR, nDCG@5/10 with gain 2^label−1, binary relevance >=2, macro mean across 12 jobs. This is not full-population Recall, IDCG or MRR. Full top-K coverage does not authorize treating remaining unjudged candidates as irrelevant. Pool-restricted mitigation differs from mitigation of all 80 candidates per job. Full-population group diagnostics therefore appear separately; trade-off plots juxtapose these distinct universes and are not a single-policy causal utility estimate.

Primary weights remain .60/.20/.15/.05; sensitivity profiles are .40/.30/.225/.075 and .80/.10/.075/.025. Unknown components are excluded with active-weight renormalization; no missing-competence penalty was added. No best profile was selected. Paired mitigation-minus-baseline job-bootstrap changes use 10,000 samples, seed 20261206; intervals are descriptive and do not model label uncertainty. Only 12 jobs limit generalization.

## Actual findings

Complete numeric results: [aggregate publication table](../results/final/phase8b/RESULTS_TABLE.md), [per-job utility](../results/final/phase8b/utility_per_job.csv), [paired changes and intervals](../results/final/phase8b/paired_changes.csv), [group metrics](../results/final/phase8b/group_metrics.csv).

| Scorer / policy | P@10 | Pooled R@10 | nDCG@10 | Full group selection-rate gap @10 |
|---|---:|---:|---:|---:|
| Lexical baseline | 1.000000 | .538330 | .984616 | .066384 |
| Lexical equal | .991667 | .533428 | .925044 | .101846 |
| Lexical proportional | .991667 | .533428 | .945036 | .017450 |
| Semantic baseline | .950000 | .510768 | .696336 | .052234 |
| Semantic equal | .941667 | .505350 | .682676 | .101846 |
| Semantic proportional | .925000 | .496522 | .679290 | .017450 |

Primary hybrid and both sensitivity profiles have the same reported utility metrics as semantic for each policy. **None of the 960 pairs has an available scored skills, experience or qualifications component under the frozen conservative extractor.** Consequently hybrid reduces to normalized semantic scoring; weight sensitivity is degenerate, not evidence of robust hybrid superiority. This does not mean candidates have no skills or credentials. Extraction readiness on this dataset is a substantial research limitation; changing it after observing final judgments would require a separately approved new experiment/version, not retrospective tuning.

Lexical has higher observed pooled utility here, but AI-assisted labels, positive-label imbalance, pooling and templated dataset limitations prevent general superiority claims. Relative to each scorer's baseline, both mitigation methods lower pooled nDCG@10 in this expanded pool. Proportional allocation reduces the full-population selection-rate gap; equal allocation increases it despite equalizing selected counts, because availability differs. Neither policy is universally superior across utility, representation and exposure. Historical Phase 3 results used a different pool and must not be directly compared as improvement/regression without this denominator distinction.

## Visual outputs and reproducibility

Two chart families are exported at 300 DPI PNG plus SVG/PDF: [pooled utility](../results/final/phase8b/pooled_utility.png) and the preferred [grouped trade-offs](../results/final/phase8b/tradeoffs_grouped.png). Identical trade-off coordinates are grouped explicitly to avoid obscuring overlap; the initial ungrouped plot is retained as a superseded draft, not recommended for publication. Figures do not show confidence bars; use the separate paired-change interval table for uncertainty rather than interpreting small bar differences as significance.

From the project root in PowerShell, set `$env:PYTHONPATH='src'`, then run `.venv/Scripts/python.exe -B -m fairmatch.final_experiments`. The runner refuses changed tabular outputs; preserve the existing run and use a new destination for a new version. [Figure renderer](../src/fairmatch/final_figures.py) renders publication summaries solely from saved tables, without repeating experiments. [Manifest](../results/final/phase8b/manifest.json) records approval, source hashes, frozen profile weights, bootstrap settings and original output hashes. Supplemental figure/table hashes are recorded separately.

Validation: 2 independent-reference metric tests passed (12.224s), 11 reranking tests passed (0.018s), and no editor diagnostics in the runner. Generation validated annotation IDs/text/labels, exact source joins, 238 unique judgments, frozen inputs and hybrid cache parity. All original run-output hashes were checked after generation. Existing reference tests verify metric implementations, not independent correctness of human judgments. No clean-environment replication was performed; current environment uses existing dependencies. Historical notebook model-revision parity remains unverified.

## Six research objectives

| Objective | Verified status and remaining limit |
|---|---|
| Transformer cosine matching | Cached semantic baseline evaluated; live model revision parity remains unverified. |
| Combined semantic/structured scoring | Implemented, but inactive structured components on this dataset; no empirical benefit established. |
| Evidence-backed explanations | Existing lexical spans/contributions retained; no new independent human explanation validation, no Transformer attribution claim. |
| Reproducible comparison | Fifteen configurations evaluated on one versioned pool with per-job/macro outputs; standalone structured-only baseline unavailable. |
| Utility and group disparities | Pooled utility and full recorded-group diagnostics measured; group legitimacy unverified, no demographic fairness or causal discrimination claim. |
| Transparent reporting | Provenance, frozen inputs, negative sensitivity result, coverage, scripts and limitations recorded. |

Phase 8B is complete within the approved protocol. No paper writing, Phase 9 or cancelled ETE work started. Further methodological changes require explicit approval.