# Current status: selectable v3 app integration validated — 7 December 2026

[Integration report, launch commands and manual checklist](docs/APP_V3_INTEGRATION.md). Separate adapter routes only hybrid_v3 to frozen v3; lexical default and legacy modes unchanged. UI/downloads identify selected scorer and distinguish unavailable/unsupported evidence. All 135 tests passed in 59.167s, including 960-pair/three-policy frozen parity and real offline AppTest. Hash audit: 346/348 manifest entries matched; two historical Phase 1 decision-file hash discrepancies, untouched in this task, documented explicitly. All checked frozen research outputs and 10 model files intact. README/user guide/demo updated. No research experiments, scoring changes, paper writing or unrelated features. Native-browser/clean-machine acceptance remains pending.

# Current status: focused application readiness audit complete — 7 December 2026

[Audit, launch/test commands and browser checklist](docs/FINAL_APP_READINESS.md). App uses frozen v1 by explicit import; selectable v3 integration is feasible via a separate adapter without changing default/scoring/frozen code, but NOT implemented. pip check passed; temporary headless loopback startup returned HTTP 200; 6 real-offline AppTest/regression checks passed in 11.498s; 92 frozen hash entries verified. No completed research experiment repeated, dependencies installed, optional feature or scoring change. Native-browser and clean-machine validation remain unperformed. Await authorization before app integration; no paper writing.

# Current status: Phase 8 closed; Phase 9 handover delivered — 7 December 2026

Original roadmap checked. Completed the remaining final-v3 group diagnostics and paired uncertainty from saved outputs only: 72 group rows, 63 intervals, 12 jobs/10,000 resamples/seed 20261206. [Claims matrix](docs/claims_evidence_matrix.md) closes evidence-to-claim documentation. Phase 8 formally closed within amended technical scope; manuscript/IPR reconciliation remains explicitly pending and nonblocking.

Phase 9 documentation/demo package delivered: [README](README.md), [setup/user guide](docs/setup_user_guide.md), [architecture](docs/architecture.md), [demo and failure walkthrough](docs/demo_script.md), [final checklist](docs/final_checklist.md). Five application smoke tests passed in 3.663s; local links and closure-output counts validated; frozen Phase 8B/v3/pool output hashes preserved. App remains v1; evaluated batch research method is v3, clearly distinguished. Clean-machine and native-browser/audience acceptance testing remain unverified, not claimed complete. No weights/models/ranking algorithms changed, no optional features, paper writing, slide deck or archive. Stop after handover; further work requires explicit scope.

# Current status: corrected v3 comparative evaluation complete — 7 December 2026

[Evaluation report](docs/PHASE_8B_2_V3_EVALUATION.md); [versioned results](results/final/phase8b2_v3_comparison/). Evaluated lexical/semantic/v1/v3 across baseline/equal/proportional and common 285/254/238 pools. V3 baseline nDCG@10=.824149 versus semantic/v1=.696336 and lexical=.984616 on 285. Mitigation lowers v3 pooled nDCG. Bulk-exclusion sensitivity raises pool-restricted v3 nDCG but introduces full-ranking coverage gaps; no zero imputation or causal bias claim. 432 metric-vector checks, historical parity, deterministic input permutation and byte-identical rerun passed. Frozen artifacts preserved, no model inference/training/weight tuning. STOP before paper writing or Phase 9. Earlier entries are historical.

# Current status: amended protocol and 285-pair pool frozen — 7 December 2026

Explicit owner amendment permits disclosed bulk-approved AI labels. [Amendment and planned sensitivity analysis](docs/ANNOTATION_PROTOCOL_AMENDMENT_V2.md). [Versioned pool](results/evaluation_pools/expanded_285_v2/judgments.csv): 238 original-provenance + 16 ChatGPT individually reviewed + 31 ChatGPT bulk-approved, no confirmed individual review. All 285 unique, valid and prediction-aligned; labels 0/1/2/3=0/12/134/139. All 72 coverage checks passed for saved v3 baseline/equal/proportional top-5/top-10. Previous protocol/pool and experimental results preserved; hashes frozen. Proposed 285-versus-254 subset analysis is a plan only, never zero-imputes unjudged pairs. No comparative experiments, paper writing or Phase 9. STOP after validation/freezing. Earlier statuses are historical.

# Current status: all 47 approval records validated; protocol merge gate pending — 7 December 2026

31 remaining ChatGPT annotations validated as bulk-owner-approved, not individually manually reviewed. Combined with 16 individual reviews: 47 unique nonoverlapping additional pairs; labels 0/1/2/3 = 0/1/41/5. Original proposed scores/notes/provenance preserved in [combined approval records](results/diagnostics/phase8b2_partial_v3/combined_47_approval_records.csv). Existing protocol does not explicitly permit bulk-only approval in place of personal review: conditional 285-pair merge not performed. Individually review 31 or explicitly amend protocol for disclosed bulk approval. Frozen pool remains 238. No experiments, paper writing or Phase 9. See [correction report](docs/PHASE_8B_2_PARTIAL_EVIDENCE.md). Earlier statuses are historical.

# Current status: 16 priority judgments approved; 31 pending — 7 December 2026

Imported and validated the owner-approved priority CSV. P0003/P0017/P0036 corrected from 3 to 2; remaining 13 approved unchanged. Final distribution: 1 low, 13 moderate, 2 high. Proposed scores, original ChatGPT provenance and subsequent owner-review metadata preserved in [validated records](results/diagnostics/phase8b2_partial_v3/priority_16_validated_final.csv). Generated [remaining 31 review sheet](results/diagnostics/phase8b2_partial_v3/remaining_31_review.csv). See [correction report](docs/PHASE_8B_2_PARTIAL_EVIDENCE.md). No merge or experiments; approved frozen evaluation pool remains 238. All 47 must be reviewed/approved before comparative experiments; no paper writing or Phase 9. Earlier entries are historical.

# Current status: ChatGPT v3 annotations awaiting human review — 7 December 2026

Owner clarified that all 47 new annotations were generated with ChatGPT and have NOT been manually reviewed or approved. They are neither Gemini-assisted nor independent human judgments. Original CSV preserved; derived [pending annotations](results/diagnostics/phase8b2_partial_v3/chatgpt_unreviewed_annotations.csv) retain proposed labels separately from blank human-review fields. [Priority review sheet](results/diagnostics/phase8b2_partial_v3/manual_review_priority_16.csv) contains exactly the 16 rows explicitly marked MANUAL REVIEW in the supplied notes. All 47 still require review/approval, not only those 16. [Provenance record](results/diagnostics/phase8b2_partial_v3/annotation_provenance.json) binds this declaration to the source hash. Approved evaluation pool remains 238; no merge or comparative experiments. Owner explicitly requires review and approval before experiments. Previous validation established structural correctness only, not label validity or approval.

# Current status: v3 annotation submission validated — 7 December 2026

Validated all 47 completed rows against the blinded template: unique matching IDs, unchanged job/resume text, valid 0–3 labels and no overlap with the previous 238 pairs. Label counts: 0=0, 1=1, 2=38, 3=8. All annotator_id fields are blank; batch provenance needs clarification before a provenance-recorded merge. Expected expanded pool: 285 unique pairs. [Validation record](results/diagnostics/phase8b2_partial_v3/completed_validation.json). No original files modified, no merge or comparative experiments performed. Earlier entries below are historical.

# Current status: Phase 8B.2 partial-evidence extension complete — 7 December 2026

See [v3 correction report](docs/PHASE_8B_2_PARTIAL_EVIDENCE.md). Fixed job-level assessability and partial positive-evidence aggregation implemented separately; skills available 960/960, experience/qualifications 0/960. Unsupported communication is visible but excluded consistently for every candidate; no extra absence penalty. Frozen weights/model/app/results preserved. Six regression tests passed; all-pair contribution/range/denominator checks and frozen-result hashes passed. Corrected rankings introduce **47 unjudged pairs**; blank blinded annotation sheet prepared. No comparative relevance metrics, label-based tuning, model inference, paper writing or Phase 9. STOP pending owner review and approval.

# Current status: Phase 8B.2 complete — 7 December 2026

Separate contextual requirement extractor implemented; frozen pipeline/app/results preserved. See [Phase 8B.2 report](docs/PHASE_8B_2_REPORT.md) and [versioned diagnostics](results/diagnostics/phase8b2/). Expected requirements recognized in all 12 jobs, but scored structured availability remains 0/960: all-or-unknown aggregation is blocked by unsupported communication evidence in every resume. No scoring redesign or weight tuning. Corrected ranking coverage complete, zero additional annotations. Six regression tests passed; frozen Phase 8B hashes verified. Actual local model limit is 256 with right truncation; 129 resumes exceed it, historical effect unverified. Original lexical top-10 has higher skill-evidence coverage in every job; causal explanations remain qualified. No corrected comparative utility experiments, paper writing or Phase 9. Await explicit approval for further work.

# Current status: Phase 8B.1 diagnostic audit complete — 7 December 2026

See [diagnostic report](docs/PHASE_8B_1_DIAGNOSTIC.md). Required-word filtering, not absence of skill mentions, leaves zero recognized job requirements in all 12 jobs and zero active structured components across 960 pairs. Hybrid is normalized cosine, preserving semantic ranking. Independent saved-order/DCG reconstruction reproduced lexical nDCG@10=0.9846163332527077. Current local tokenizer counts show 129 resumes above 256 tokens; historical truncation and causal performance impact remain unverified. Six-objective gaps and evidence-supported follow-ups documented. No frozen results/configurations/annotations changed, no model inference or tuning, no paper writing or Phase 9. Diagnostic script added for reproducibility. Earlier statuses below are historical.

# Current status: Phase 8B complete — 7 December 2026

Validated 41 owner-approved Gemini-assisted annotations; wrote annotator_id=gemini_assisted_human_reviewed to a derived copy and merged 238 unique judgments without altering originals. All 15 configurations have complete top-5/top-10 coverage. Evaluated common-pool utility, fixed-weight sensitivity and separate full-population group diagnostics using cached scores. See [Phase 8B report](docs/PHASE_8B_REPORT.md), [tables and figures](results/final/phase8b/), and [experiment runner](src/fairmatch/final_experiments.py).

Key negative finding: structured scoring components unavailable on all 960 pairs, so hybrid/sensitivity utility equals semantic. Lexical pooled nDCG@10=.984616 versus semantic/hybrid=.696336. Mitigation lowers pooled nDCG@10; proportional allocation reduces full-population selection-rate gaps while equal allocation increases them. These are exploratory findings, not demographic fairness or universal superiority. Thirteen targeted reference/reranking tests passed; input/output hashes verified. No model inference/training or final-label tuning. **STOP: Phase 9 and paper writing require explicit approval.** Earlier entries are historical.

# Current status: Phase 8B authorized; annotation gate pending — 7 December 2026

Readiness check confirmed all 41 additional annotation labels remain blank. Affected full-population mitigation utility experiments are paused per owner instruction. Scope decision requested: complete these judgments or use explicitly scoped existing-pool evaluation. See [Phase 8B readiness report](docs/PHASE_8B_REPORT.md). No final experiments started; Phase 8B is not complete. Earlier status entries below are historical.

# Current status: Phase 8A complete — 7 December 2026

See [Phase 8A report](docs/PHASE_8A_REPORT.md) for methodology, coverage and readiness. Only coverage preparation was executed; **Phase 8B has not started and requires explicit approval**.

- Reused cached predictions for all 12 jobs, three scorers and baseline/equal/proportional policies. Frozen primary hybrid weights: .60/.20/.15/.05, with code/input/output hashes.
- All configurations: top-5 judgments 60/60. Baseline top-10: 120/120 for each scorer. Equal top-10: lexical 99/120, semantic/hybrid 105/120. Proportional top-10: 112/120 each.
- Prepared 41 deduplicated blank annotations, blinded to model source/scores/ranks, with a separate coordinator-only key. No automatic labels. Completing them would give 238 unique judged pairs; sensitivity coverage remains to be checked later.
- Seven pipeline tests passed in the original execution. Resume validation verified all manifest hashes, 216 coverage records, 8,640 rankings and 41 unique blank annotation rows, without rerunning generation/tests.
- Group provenance remains unverified: only exploratory recorded-group diagnostics are defensible. Existing annotation provenance and historical model parity limits remain disclosed. No final relevance/fairness comparison, weight sweep, model inference or paper writing was performed.
- Files added: [readiness module](src/fairmatch/readiness.py), [report](docs/PHASE_8A_REPORT.md), and [readiness outputs](results/readiness/phase8a/). Existing experimental results preserved.

Earlier status entries below are historical.

# Current status: Phase 7 complete — 6 December 2026

Phase 7 testing and reproducibility completed for the research prototype. **Phase 8 is not started and requires explicit approval.** See [Phase 7 report](docs/PHASE_7_REPORT.md) and the prospective [Phase 8 evaluation plan](docs/PHASE_8_EVALUATION_PLAN.md).

- Fixed duplicate/invalid resume and group-label boundary validation, and rejection of unavailable semantic placeholders in semantic/hybrid ranking.
- Full regression suite: 120 tests passed in 68.762 seconds. Targeted rerun after adding cache assertion: 6 passed in 21.942 seconds. Real local-model Streamlit AppTest exercised lexical, semantic, hybrid and equal mitigation offline; the model loaded exactly once across reruns.
- Dependency check: no broken requirements. All 10 recorded model file hashes matched. No editor diagnostics in modified source/test files.
- Datasets, annotations, historical scores and experiment results preserved. No final experiments, training, dependency installation, paper or ETE work in Phase 7.
- Remaining limits: native browser upload/download not verified; independent human annotation/explanation validation and school-label legitimacy unresolved; clean-machine rebuild, public deployment security and concurrent-user testing not established. Hybrid final evaluation remains pending Phase 8 approval.

Earlier entries below are historical and superseded where they describe current phase authorization or offline-inference status.

## Phase 6 application — 6 December 2026

Streamlit research prototype implemented using the existing pipeline. See [Phase 6 report](docs/PHASE_6_REPORT.md) for features, parser/UI tests, required dependencies and limitations. Local semantic execution and complete browser upload workflow remain unverified. No previous experiments or scores changed; Phase 7 requires explicit approval.
## Phase 5 implementation — 6 December 2026

Experimental evidence-conditioned hybrid scoring and cached lexical/semantic/hybrid pipeline delivered. See [Phase 5 report](docs/PHASE_5_REPORT.md) for methodology, objective alignment, tests and limitations. Seven new targeted tests passed; original artifacts preserved. No final comparative experiments run. Phase 6 prototype readiness is conditional on disclosed extraction limits and explicit owner approval; Phase 6 not started. Earlier entries below are historical.
## Phase 4 technical completion

All feasible Phase 4 tasks completed; 102 tests passed and 4,628 saved-rank explanations checked. See [completion report](docs/PHASE_4_COMPLETION.md) for the 12-job semantic review, objective-wise gaps and conditional Phase 5 readiness. Independent human semantic validation remains pending; no hybrid scoring implemented. Phase 5 requires explicit approval. Earlier milestone entries are historical.
# Current status: Phase 4 milestone, 4 December 2026

ETE Word report task cancelled by owner. Phase 4 lexical evidence implementation and 960-pair evidence export are available. 95 regression tests passed; 11 explanation tests passed after the final sentence-boundary fix. See [Phase 4 report](docs/PHASE_4_REPORT.md) for completed work, limitations and remaining independent semantic/rank-change validation. Phase 4 is not yet complete; Phase 5 is not authorized. Older entries below are historical.
# Current status ? 4 December 2026

Phase 3 technical experiments completed with relevance ranking primary and both allocation methods exploratory. Seven figures and verified results: [Phase 3 report](docs/PHASE_3_REPORT.md). ETE Word update awaits the missing existing report. Group-label legitimacy remains unverified; full-population utility is not claimed. Phase 4 is not authorized. Earlier status entries below are historical and superseded.

# FairMatch project progress

## Current milestone: Phase 3 implementation validated — 2 December 2026

**Phase 3 authorized, partially complete. Phase 4 not started.** See
[Phase 3 report](docs/PHASE_3_REPORT.md) for the task checklist, files, checks and exact
resume point. The primary fairness objective/comparison choice is awaiting the
owner's response to the question asked during this turn. The audit explicitly lists
this research decision as a dependency; unavailable papers are not a blocker.

Completed: [fairness metrics](src/fairmatch/fairness.py),
[parameterized reranking](src/fairmatch/reranking.py),
[evaluation pipeline](src/fairmatch/fairness_evaluation.py),
[seven figure exporters](src/fairmatch/fairness_plots.py),
[protocol](docs/fairness_protocol.md), [decision record](docs/phase3_decisions.json),
and 29 new tests. Full suite 83/83 passed (12.604s); subsequently added plotting
test passed separately, giving 84 distinct passing tests. PNG/SVG/PDF smoke tests
used synthetic data in memory and did not publish research figures.

Verified 57 frozen paths, joined 197/197 judged pairs to group fields, and reproduced
all 12 historical full saved rankings. Full group counts are 641/319 (0/1); pooled
counts are 134/63. Historical saved block order gives group 1 half the top-10 seats
but 0.6489315753318465 of discounted exposure in every job. Original artifacts and
Phase 2 implementation/results remain unchanged.

Pending: owner choice of equal allocation as primary with proportional comparator,
or the reverse; then one Phase 3 real-data run, actual output/manifest verification,
visual inspection of seven paper figures, and final results report. Do not set the
decision flag without the response. Full-population utility remains unavailable
with partial judgments; the prepared experiment reports utility only within the
fully judged pools and exports full-population coverage gaps separately.

Resume with [PHASE_3_REPORT.md](docs/PHASE_3_REPORT.md); do not repeat Phase 0–2.

---

## Historical milestone: Phase 2 completed — 2 December 2026

**Phase 2 complete; Phase 3 not started and not authorized.** Owner approval covered
TF-IDF/Transformer evaluation at K=5/10, full-pool MRR and research figures.
The prior turn saved the implementation but stopped before testing when automatic
approval review hit a usage limit. The resumed run found no broken code; it completed
the pending tests, evaluation, figure inspection and reproducibility checks.

### Completed tasks and files

- [evaluation.py](src/fairmatch/evaluation.py): new metric module and CLI; frozen
  input validation, same-pool per-job rankings, raw-rank preservation, macro results,
  paired bootstrap intervals and immutable output publication.
- [evaluation_plots.py](src/fairmatch/evaluation_plots.py): six figures exported in
  PNG/SVG/PDF, with explicit pool/provenance captions.
- [test_evaluation.py](tests/test_evaluation.py): 15 known-answer, invalid-input,
  eligibility, pairing, tie-order and frozen-snapshot tests.
- [test_evaluation_reference.py](tests/test_evaluation_reference.py): two independent
  NumPy/sklearn tests, checking all 168 actual job/model metric values and percentiles.
- [phase2_decisions.json](docs/phase2_decisions.json): approved models/cutoffs,
  label/gain/tie policies, bootstrap settings and phase boundary.
- [EVALUATION_PROTOCOL.md](docs/EVALUATION_PROTOCOL.md): Phase 2 approval and K=5/10
  recorded before evaluation; no change to frozen judgments or prediction inputs.
- [PHASE_2_REPORT.md](docs/PHASE_2_REPORT.md): final results, six-figure gallery,
  interpretation, commands, checks, limitations and completion criteria.
- [PROJECT_AUDIT.md](PROJECT_AUDIT.md), [PHASE_2_READINESS.md](docs/PHASE_2_READINESS.md)
  and this log: current status added while preserving historical phase records.

### Outputs and results

Run: [phase2_a580d1bf1b3458d1/](results/ranking/phase2_a580d1bf1b3458d1/).
There are 27 files: five CSV tables, results Markdown, summary JSON, figure captions,
18 figure exports (six each of PNG/SVG/PDF), and manifest JSON. No prior results overwritten.

| Metric | TF-IDF | Transformer |
| --- | ---: | ---: |
| Precision@5 | 1.000000 | 0.950000 |
| Precision@10 | 1.000000 | 0.950000 |
| Pooled Recall@5 | 0.317891 | 0.300430 |
| Pooled Recall@10 | 0.635781 | 0.601514 |
| MRR | 1.000000 | 0.958333 |
| nDCG@5 | 0.991925 | 0.700441 |
| nDCG@10 | 0.984616 | 0.696336 |

Each macro metric includes all 12 jobs. TF-IDF wins nDCG@10 on 12 jobs and nDCG@5
on 11 with one tie. These are pooled, AI-assisted-label results, not universal model
superiority or full-corpus recall. All 197 labels and their uncertainty flags remain unchanged.

### Tests, commands and outputs

Existing project venv: Python 3.14.6; Matplotlib 3.11.2; NumPy 2.5.3;
scikit-learn 1.9.1 for independent verification. No installation or model inference.

```powershell
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -v
$env:PYTHONIOENCODING = 'utf-8'
& '.venv/Scripts/python.exe' -B src/fairmatch/evaluation.py --write-reports
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -p test_evaluation_reference.py -v
```

- Initial resumed suite: **53/53 passed**, exit 0, 3.130s reported by unittest.
- Actual evaluation/export: exit 0; all seven requested metrics visibly printed.
- Additional independent-reference suite: **2/2 passed**, exit 0, 29.360s including
  cold library import; all 168 values agree to 12 decimal places. Total 55 passing tests.
- All six PNG layouts visually inspected; readable titles/axes/legends/values and
  clear distinction between pool padding and relevance zero. SVG/PDF exports saved.
- Independent hash checks: 27 inputs, 26 output payloads and three code files;
  zero mismatches. Saved-byte publication reuse passed without rerunning experiments.
- No editor diagnostics in new Python components. Original data, labels, scores,
  Phase 1 snapshots and legacy notebook/results remain preserved.

### Remaining concerns and resume point

No incomplete technical Phase 2 task remains. Review the final report and figures.
Annotation flags, 12-job sample size, pooling/label imbalance, unknown provenance and
original model-run reproducibility remain disclosed research limitations. Paper
alignment is Pending verification, non-blocking. No extra baselines, relabeling,
fairness experiments, application changes, model training or paper rewrite occurred.
Wait for explicit approval before Phase 3. Do not repeat completed Phase 2 calculations.

---

## Historical milestone: Phase 1 technical closure

### Phase 1 technical closure — 1 December 2026 (historical)

**Phase 1 technical work: Completed. Phase 2 technical readiness: READY.
Phase 2 execution: awaiting explicit owner approval.** No ranking/fairness experiment
has been performed. The owner's workflow correction supersedes the paper-availability
gate in the historical records below. Development follows existing implementation,
dataset, objectives and documented requirements. Document alignment is **Pending
verification**, non-blocking; final papers must reflect implementation and verified results.

### Tasks and remaining actions

| Task | Status | Evidence or action |
| --- | --- | --- |
| Dataset and annotation validation | Completed | 960 source pairs, 12 jobs; 197 judged pairs; zero duplicate/missing/extra keys and missing/invalid judgments |
| Annotation provenance/rubric | Completed | Owner-declared Gemini generation and researcher review; labels remain 0–3 with no conversion |
| Uncertainty screening/logging | Completed | 107 flags across 96 pairs retained; no fabricated resolutions |
| Prediction consistency/coverage | Completed | Both models cover all 960 pairs and all 197 judgments; required text/score/rank checks pass |
| Reproducible pooled dataset/exclusions | Completed | All 763 unjudged pairs reported; no zero imputation; immutable outputs verified |
| Metric definitions/readiness/tests | Completed | Per-job protocol documented; 38 tests pass; technical readiness and execution authority separated |
| Research-document comparison | Incomplete — non-blocking | Documents absent; Pending verification, compare later when available |
| Further human adjudication | Incomplete — non-blocking | Reviewer resolutions not supplied; owner-approved labels retained with flags; add dated review rationale separately if desired |
| Blocked technical tasks | None | All technical Phase 1 tasks possible with available files completed |

See [PHASE_2_READINESS.md](docs/PHASE_2_READINESS.md) for the complete concern register,
evidence, rationale and next step. The next required action is explicit Phase 2
approval, not receipt of research papers. Phase 2 itself has not been started.

### Files modified and created for this correction

- [pooled_dataset.py](src/fairmatch/pooled_dataset.py): replace the paper gate with
  coverage-based technical readiness; preserve concerns and Pending verification;
  explicitly report execution unauthorized.
- [data_validation.py](src/fairmatch/data_validation.py): manifest now reflects the
  validated summary instead of hardcoding incomplete status; execution remains unauthorized.
- [test_pooled_dataset.py](tests/test_pooled_dataset.py): readiness/manifest regression
  assertions and empty/insufficient/incomplete coverage checks.
- [phase1_decisions.json](docs/phase1_decisions.json): record corrected development
  basis and non-blocking document status; unchanged annotation approval and rubric.
- [PHASE_2_READINESS.md](docs/PHASE_2_READINESS.md): final READY decision, individual
  task statuses, all known Phase 1 limitations, and approval boundary.
- [RESEARCH_ALIGNMENT.md](docs/RESEARCH_ALIGNMENT.md): deferred comparison and
  implementation-led paper policy; no invented document details.
- [annotation_protocol.md](docs/annotation_protocol.md): corrected development authority.
- [EVALUATION_PROTOCOL.md](docs/EVALUATION_PROTOCOL.md) and
  [phase1_validation.md](docs/phase1_validation.md): current snapshot links and readiness semantics.
- [PROJECT_AUDIT.md](PROJECT_AUDIT.md) and this progress file: prominent correction
  superseding historical gates while retaining prior evidence.
- New immutable [phase1_86c601b9a3b430aa/](results/audit/phase1_86c601b9a3b430aa/):
  pooled dataset, review log, coverage, exclusions, inventory, validation summary
  and manifest. Prior snapshots and the existing review-log copy remain unchanged.

### Validation and commands

Existing interpreter: Python 3.14.6. Commands run from project root:

```powershell
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -m unittest discover -s tests -p test_pooled_dataset.py -q
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -m unittest discover -s tests -v
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B src/fairmatch/pooled_dataset.py --write-reports
```

The first regression run reproduced two obsolete behaviors: the summary blocked on
papers and the manifest hardcoded incomplete status. After fixes, **38/38 tests
passed**, exit 0, 2.314 seconds reported by unittest. The actual publisher exited 0
and returned READY with no technical blockers, Phase 1 complete, and Phase 2
execution unauthorized. Editor diagnostics on modified Python files report no errors.

Independent SHA-256 checks verified 18 current inputs, six report payloads and two
pipeline sources with zero mismatches. All eight original inputs still match the
earliest manifest. All five CSV payloads are byte-identical to the preceding run:
the readiness correction did not change annotations, scores, exclusions or flags.
The convenience review log is identical to the run copy. No packages, models,
paper edits or expensive computations were involved.

---

## Historical milestone: approved protocol before workflow correction

**Phase 1 remains incomplete only at the required research-document alignment
criterion. Formal Phase 2 decision: NOT READY.** The new owner instructions resolve
annotation provenance, the unchanged 0–3 rubric, retain-and-flag handling and the
judged-pool evaluation universe. These decisions supersede the pending questions
in the historical milestone below. Phase 2 has not started.

### Completed in this continuation

- Revalidated 960 unique source pairs, 12 jobs and 80 candidates per job.
- Revalidated the original/completed 197-pair pool: zero duplicate/missing/extra
  pairs, missing/invalid labels or missing notes. Exact source texts match.
- Recorded Gemini generation and researcher approval as an owner declaration,
  bound to the supplied workbook SHA-256; no independent annotation/IAA claim.
- Preserved labels 0=0, 1=6, 2=62, 3=129 without transformation. Both models have
  960 full-source predictions and 197/197 judged predictions. All 12 job pools
  have 14–19 judgments and sufficient coverage for K=10.
- Constructed the approved pooled dataset and individually reported all 763
  unjudged exclusions. No unjudged pair receives zero and no judged record is dropped.
- Screened all notes, inspected targeted source evidence, and recorded 107
  unresolved concerns across 96 pairs: 90 borderline notes, nine legacy-scale
  overlaps, eight contextual metrics-term flags. No label changed or concern resolved.
- Inventoried all 15 original CSV files in results/notebooks. Verified keyed
  scores/ranks where present; checked historical summary keys/numeric finiteness
  without recomputing metrics. Explicit prediction sources and notebook cells
  remain documented in the audit (TF-IDF cell 4, MiniLM cells 6–8, ranks cell 73,
  ranked export cell 83, pool creation cell 105).
- Specified per-job pooled metrics, binary threshold >=2, exponential graded
  gain, deterministic ties and undefined-denominator/eligibility policies.
- Assessed available implementation evidence and explicitly recorded that actual
  IPR-I/Complete/Draft paper comparisons remain impossible until supplied.

### Files created or updated in this continuation

| File | Change |
| --- | --- |
| [pooled_dataset.py](src/fairmatch/pooled_dataset.py) | New approved-protocol builder, strict joins, uncertainty screening, historical result inventory, exclusions, immutable publication |
| [data_validation.py](src/fairmatch/data_validation.py) | Accept 0–3 workbook labels; enumerate all unmatched keys; include pipeline/output hashes in run identity; original historical-review API retained |
| [test_pooled_dataset.py](tests/test_pooled_dataset.py) | 16 additional focused tests, including approved-zero handling, missing scores/keys, uncertainty, source approval, complete diagnostics and preservation |
| [phase1_decisions.json](docs/phase1_decisions.json) | Durable owner decisions, disclosure and approved workbook hash |
| [annotation_protocol.md](docs/annotation_protocol.md) | Approved provenance, rubric, concern handling and limitations; retained existing lowercase filename on Windows |
| [EVALUATION_PROTOCOL.md](docs/EVALUATION_PROTOCOL.md) | Intended Phase 2 definitions and complete per-job coverage table; no computed performance metrics |
| [RESEARCH_ALIGNMENT.md](docs/RESEARCH_ALIGNMENT.md) | Evidence-based implementation mapping, authority hierarchy and explicit missing-document gap |
| [PHASE_2_READINESS.md](docs/PHASE_2_READINESS.md) | Criteria 1–6 and 8 met; criterion 7 unmet; formal NOT READY decision |
| [phase1_validation.md](docs/phase1_validation.md) | Current commands/output semantics; old structural review clearly separated as historical |
| [data_card.md](docs/data_card.md) | Approved annotation provenance and pool-ranking convention; remaining dataset-provenance gaps preserved |
| [PROJECT_AUDIT.md](PROJECT_AUDIT.md) | New status notice superseding outdated pending decisions while preserving Phase 0 history |
| [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) | This continuation record, with previous milestone preserved below |

### Current generated outputs

Authoritative current run: [phase1_dc3710ec4ef92186/](results/audit/phase1_dc3710ec4ef92186/).

- [pooled_evaluation_dataset.csv](results/audit/phase1_dc3710ec4ef92186/pooled_evaluation_dataset.csv)
- [annotation_review_log.csv](results/annotation_review_log.csv), identical to the run's immutable screening log at publication
- [judged_pool_coverage.csv](results/audit/phase1_dc3710ec4ef92186/judged_pool_coverage.csv)
- [excluded_unjudged_pairs.csv](results/audit/phase1_dc3710ec4ef92186/excluded_unjudged_pairs.csv)
- [prediction_file_inventory.csv](results/audit/phase1_dc3710ec4ef92186/prediction_file_inventory.csv)
- [validation_summary.json](results/audit/phase1_dc3710ec4ef92186/validation_summary.json)
- [manifest.json](results/audit/phase1_dc3710ec4ef92186/manifest.json)

An earlier approved-protocol publication, [phase1_133e269e1e99b412/](results/audit/phase1_133e269e1e99b412/),
is retained unchanged. It was superseded after extending mismatch diagnostics to
enumerate every affected pair. Its data/concern counts are the same; use the current
run above. The original pre-approval run is also retained unchanged.

### Commands, tests and preservation evidence

Executed from the project root with existing system Python 3.14.6:

```powershell
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -m unittest discover -s tests -v
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B src/fairmatch/pooled_dataset.py
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B src/fairmatch/pooled_dataset.py --write-reports
```

- First approved-protocol suite: 36/36 passed. After complete key-reporting regression
  was added: **37/37 passed**, exit 0, 3.501 seconds reported by unittest.
- Actual builder and publisher: exit 0, expected statistics, no model execution.
- Tests cover unchanged raw labels, valid zero versus absent/invalid labels,
  missing/duplicate scores and keys, text drift, all unmatched diagnostics,
  approval-hash mismatch, concern logging, deterministic outputs and no input mutation.
- Publication tests verify idempotence and refusal to overwrite reviewer changes.
- Independent PowerShell Get-FileHash checks: 18 inputs, six output payloads and
  both pipeline sources matched the final manifest; zero mismatches. The convenience
  review log matched the immutable copy. All eight original inputs still match
  the earlier milestone's manifest.
- No packages installed; no training, inference, Phase 2/fairness experiments,
  paper edits, notebook edits or source data/annotation/result overwrites.

### Remaining work and resume point

Supply IPR-I, Complete and Draft research papers. Their paths were requested;
no actual document content has been verified. Complete section/page-level alignment
and resolve any conflicts before changing the formal NOT READY decision. Researcher
review of the concern log is recommended; unresolved flags are retained under the
approved policy rather than fabricated resolutions. Dataset source/license/category
definitions remain disclosure gaps. The 15 out-of-pool fairness selections no longer
block this approved two-model pool; future fairness evaluation needs its own decision.

Do not repeat the audit or regenerate predictions. After document reconciliation,
update alignment/readiness/progress and wait for explicit Phase 2 approval.

---

## Historical milestone: pre-approval structural validation (superseded status)

The following is the previous execution record. Its pending rubric/provenance,
scale-conversion and evaluation-universe questions are resolved by the current
owner decisions above; they are not new approval requirements.

Updated: **1 December 2026**. Authorized scope: **Phase 1 only**.
Reference: [PROJECT_AUDIT.md](PROJECT_AUDIT.md), Phase 1 objectives and completion criteria.

## Current status

**Technical validation milestone complete; Phase 1 as a whole remains incomplete.**
The validator runs successfully, all 21 tests pass, and versioned review reports
have been generated. Original datasets, labels, notebook and historical results
remain unchanged. No model was run, no score regenerated, and no package installed.

Annotation provenance, rubric approval, adjudication, research-document review
and the evaluation-coverage decision are still pending project-owner/reviewer input.
No label has been converted or approved as evaluation ground truth. Phase 2 has
not started and requires separate explicit approval.

## Completed work

- Added standard-library Python validation of source schemas, pair keys, text
  agreement, job descriptions, word counts, school-category mapping, finite
  scores, complete ranks, selection flags, annotation scales and pool membership.
- Joined all 197 completed workbook pairs to their source text and saved model
  predictions without regenerating scores.
- Prepared a review report for all nine overlapping ratings. Three disagreements
  are flagged only under the unapproved workbook-minus-one hypothesis; no rating
  was adjudicated or overwritten.
- Reported top-10 judgment coverage for all 12 jobs and three saved ranking methods.
- Prepared a blank, score-hidden annotation sheet for the 15 missing fairness
  selections. It requires an agreed rubric and independent review before use.
- Produced derived CSV copies repairing the whitespace candidate-ID header and
  retaining the unnamed eleventh legacy-template column. Original files were preserved.
- Added content-addressed report directories, input/output hashes, overwrite
  protection and deterministic analysis checks.
- Drafted the data card, annotation protocol and execution guide.
- Corrected the audit's claim that the current full annotation template had only
  ten columns: it has ten named columns plus an unnamed eleventh column containing
  `requirements` for C000033/job000.

## Files created or modified

| File | Change |
| --- | --- |
| [data_validation.py](src/fairmatch/data_validation.py) | New validation/report utility; resumed work added required annotation-schema checks after a regression test exposed a missing-column gap |
| [__init__.py](src/fairmatch/__init__.py) | Minimal package initialization with no import-time work |
| [test_data_validation.py](tests/test_data_validation.py) | 21 focused tests; Windows newline fixture corrected to test exact LF and CRLF preservation |
| [data_card.md](docs/data_card.md) | Dataset/prediction contracts, provenance gaps and preservation rules |
| [annotation_protocol.md](docs/annotation_protocol.md) | Raw-label handling, review requirements and unresolved evaluation-universe choice |
| [phase1_validation.md](docs/phase1_validation.md) | Commands, supported workbook format, report semantics and failure behavior |
| [PROJECT_AUDIT.md](PROJECT_AUDIT.md) | Phase 1 status link and evidence-backed column-count correction; historical Phase 0 findings otherwise retained |
| [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) | This continuation record and completion gate |

## Generated outputs

Run: **phase1_3d94b55c6b87fae5** in
[results/audit/phase1_3d94b55c6b87fae5/](results/audit/phase1_3d94b55c6b87fae5/).

| Output | Verified content |
| --- | --- |
| [validation_summary.json](results/audit/phase1_3d94b55c6b87fae5/validation_summary.json) | Structural validation passed; counts, precision differences, header corrections and unresolved decisions |
| [annotation_join_report.csv](results/audit/phase1_3d94b55c6b87fae5/annotation_join_report.csv) | 197 joined rows; raw 1/2/3 labels preserved; evaluation labels blank and readiness false |
| [rating_overlap_review.csv](results/audit/phase1_3d94b55c6b87fae5/rating_overlap_review.csv) | Nine overlaps, both original reasons, six conditional agreements and three conditional disagreements |
| [top10_judgment_coverage.csv](results/audit/phase1_3d94b55c6b87fae5/top10_judgment_coverage.csv) | 36 job-method rows; original-model top 10s have labels present; 15 fairness top-10 labels missing; no labels approved |
| [missing_fairness_annotations.csv](results/audit/phase1_3d94b55c6b87fae5/missing_fairness_annotations.csv) | 15 pairs with text/IDs and blank relevance/notes fields; no new judgments |
| [annotation_sample_header_repaired.csv](results/audit/phase1_3d94b55c6b87fae5/annotation_sample_header_repaired.csv) | 100-pair derived sample with `candidate_id` restored as the header |
| [legacy_template_preserved_columns.csv](results/audit/phase1_3d94b55c6b87fae5/legacy_template_preserved_columns.csv) | 960 rows, nine original labels, all eleven fields including `_unnamed_11` |
| [manifest.json](results/audit/phase1_3d94b55c6b87fae5/manifest.json) | Hashes for eight inputs, validator source and seven report outputs; Python version; Phase 1 incomplete flag |

These are structural review artifacts, not new research-performance results.
The reports deliberately retain `phase_1_complete=false` and `evaluation_ready=false`.

## Commands, checks and outcomes

Commands were run from the project root. The configured interpreter is the existing
system **Python 3.14.6** at
`C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe`.
The sandbox initially hid this installation; read-only registry discovery and
approved execution outside that restricted view resolved the runtime blocker.
This verifies this standard-library utility only, not the ML notebook's dependency
compatibility with Python 3.14. No Python-version support migration was performed.

```powershell
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -m unittest discover -s tests -v
& 'C:/Users/krish/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B src/fairmatch/data_validation.py --write-reports
git diff --stat
git status --short
```

| Check | Outcome |
| --- | --- |
| Initial 20-test run | 19 passed, one fixture assertion failed because Windows changed LF to CRLF while writing the test file. The reader correctly preserved the embedded newline. |
| Regression run after fixture correction | New missing-column test reproduced a validation gap: a full annotation sheet without `job_text` could pass. |
| Final test run after schema fix | **21/21 passed**, exit 0, 0.660 seconds reported by unittest. Includes both newline styles, BOM/quoted CSV, sparse/shared/inline XLSX cells, formula rejection, malformed data, duplicates, text mismatch, rank validity, withheld labels, deterministic results, no input mutation and overwrite refusal. |
| Actual validator/report command | Exit 0; structural validation passed for 960 source/prediction pairs and 197 completed annotations. |
| Editor diagnostics on modified Python files | No errors reported. This is separate from runtime testing. |
| Independent SHA-256 check of manifest inputs and outputs | Eight input files and seven report payloads matched their stored hashes; zero mismatches. |
| Git preservation check | No diff in previously tracked files. Only the audit/progress, new source/tests/docs and new audit-report directory are untracked additions. |

No costly model operation, training, inference, package installation, or notebook
execution was performed. Runtime tests use disposable temporary fixtures and
read-only access to the project snapshot.

## Phase 1 completion criteria

| Criterion | Status |
| --- | --- |
| No unexplained duplicate/unmatched pair keys | Met for inspected inputs; runtime checks pass |
| Source/prediction text, score and rank consistency | Met for current artifacts within documented score tolerance |
| Labels have known rubric/source and disclosed assistance | **Pending**; raw labels preserved but provenance unverified |
| Conflicts resolved or explicitly withheld | Conflicts identified and withheld; human adjudication pending |
| Exact top-K judgment coverage reported | Met; 15 unjudged exported fairness selections identified |
| Unjudged pairs are never silently treated as zero | Met by implementation/tests; evaluation labels remain blank |
| Recall/full-universe nDCG identifiability stated | Documented as not established from the current pool; final protocol choice pending |
| Research-document scope reconciled | **Pending**; four documents not supplied and no explicit decision to defer reconciliation received |
| Versioned review outputs and reproducible checks | Met for this technical milestone |

## Unresolved decisions and next continuation

Do not repeat Phase 0 or regenerate embeddings. Resume within Phase 1:

1. Obtain the authoritative research documents, or record the owner's explicit
   decision to defer their reconciliation while proceeding with a limited scope.
2. Record dataset source, generation/real-data status, permitted use and category definitions.
3. Confirm who produced the completed labels, AI involvement, independent review,
   and whether workbook 1/2/3 and legacy 0/1/2 categories are semantically equivalent.
4. Agree a conversion only after the rubric is confirmed. Preserve raw values and
   record approval; the current utility intentionally offers no conversion switch.
5. Have a reviewer adjudicate the three conditional conflicts (and review all nine
   overlaps) and supply the 15 missing judgments under the agreed rubric.
6. Agree full-corpus versus explicitly pooled evaluation coverage. Additional
   judgments may be needed for other K values or new methods.
7. Implement the approved provenance/adjudication import as a separate Phase 1
   milestone with focused tests, new manifests, and updated completion status.

The generated review CSVs are immutable audit snapshots. Make a separate working
copy for human annotation/review, retain its provenance and revalidate it in the
next approved milestone; do not edit a published run in place.

## Phase 6 model-loading repair

6 December 2026: missing MiniLM cache confirmed; authorized one-time download saved locally. Offline real-model Streamlit test submission passed with real scores and rendered results; upload widget supplied by harness. Native browser picker remains unverified. See Phase 6 report and local model manifest. No Phase 7 work.
