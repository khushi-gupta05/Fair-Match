# Phase 7 — Testing and reproducibility

Completed 6 December 2026 for the bounded research prototype. Phase 8 has **not** started. Earlier reports describe historical milestones; this report supersedes their outstanding offline-inference status.

## Changes and confirmed fixes

- [app_service.py](../src/fairmatch/app_service.py): reject empty/oversized resume text at the service boundary, reject normalized duplicate resume text, and validate binary group-label count/values. Duplicate detection normalizes whitespace and case; it rejects rather than silently discarding a candidate.
- [pipeline.py](../src/fairmatch/pipeline.py): reject semantic/hybrid ranking when an input explicitly marks semantic scores unavailable. A lexical adapter placeholder cannot become an asserted semantic prediction. Existing cached predictions without this flag remain compatible.
- [test_phase7.py](../tests/test_phase7.py): six tests covering these regressions, blank PDF rejection, deterministic lexical preparation, and real offline Streamlit ranking/cache reuse.
- Added this report and the [Phase 8 evaluation plan](PHASE_8_EVALUATION_PLAN.md); updated [progress](../PROJECT_PROGRESS.md). No datasets, annotations, historical scores or experimental artifacts were overwritten. No dependencies were installed in Phase 7.

## Commands and observed results

Run from the project root in PowerShell with the existing Python 3.14.6 environment:

```powershell
$env:FAIRMATCH_LIVE_TEST='1'
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -v
& '.venv/Scripts/python.exe' -m pip check
```

- Full suite: **120 tests passed in 68.762 seconds**, including the opt-in real-model application test. Completed before interruption; not needlessly repeated.
- Dependency check recovered after interruption: **No broken requirements found**.
- After adding the explicit single-load cache assertion, reran only `-m unittest discover -s tests -p test_phase7.py -v`: **6 tests passed in 21.942 seconds**.
- PowerShell `Get-FileHash -Algorithm SHA256` comparison against [local model manifest](local_model_manifest.json): **all 10 recorded model files matched**.
- Editor diagnostics: no errors in the two modified source modules or the new test module.
- Expected warnings: Streamlit bare-mode ScriptRunContext and deprecated `use_container_width`; neither produced an application exception. These are not evidence of production compatibility with future Streamlit releases.

## Validation scope and status

| Task | Status | Evidence / boundary |
|---|---|---|
| Upload parsing through ranking and explanation rendering | Completed in test harness | AppTest supplies in-memory upload objects and exercises the real parser, service, pipeline and UI; native browser file-picker/download interaction remains not verified. |
| Lexical, semantic, hybrid, fairness-aware configurations | Completed | Offline application test exercises three scoring modes plus equal mitigation; existing pipeline/reranking tests cover baseline, equal and proportional policies. Tiny two-candidate UI fixture tests plumbing, not fairness effectiveness. |
| Invalid, duplicate, empty and unsupported input | Completed | New service/blank-PDF regressions plus existing parser and empty-submit tests. Not exhaustive malformed-document fuzz testing. |
| Scores, ranking, metrics, explanation consistency | Completed at regression level | Existing evaluation/reference, fairness, reranking, pipeline and explanation tests all passed. Hybrid contributions sum to displayed scores. Human semantic correctness on arbitrary new resumes is not established by tests. |
| Offline inference and resource caching | Completed | HF_HUB_OFFLINE and TRANSFORMERS_OFFLINE enabled in AppTest; actual local MiniLM weights used, no dummy embeddings. Python resume ranks ahead of chef fixture in all modes. Wrapped real loader called exactly once across reruns/mode changes. |
| Dependency and setup review | Completed for current environment | pip check passed; pinned root and application dependency files retained. Clean-machine installation and cross-platform bitwise reproducibility not verified. |
| Privacy, temporary files, error handling | Completed code review, limitations below | Parser uses memory buffers, filenames are not filesystem paths; no intended upload disk persistence. This is not an OS-level forensic privacy audit. |
| Six research objectives and Phase 8 plan | Completed | Assessment and prospective protocol below. No final experiments executed. |

## Reproducibility and setup

Use the existing environment, [requirements.txt](../requirements.txt) and [application requirements](../app/requirements.txt). For a new environment, install both files; that clean installation was **not performed** in this phase. Launch:

```powershell
& '.venv/Scripts/python.exe' -m streamlit run app/streamlit_app.py
```

[model_loader.py](../src/fairmatch/model_loader.py) loads local files only and disables remote code. Project-local model files are preferred; a complete cached model can also be used. Set `FAIRMATCH_MODEL_PATH` for a complete alternative local copy. When files are absent, the loader gives actionable provisioning instructions and does not substitute TF-IDF. One-time provisioning, only if needed with internet access:

```powershell
$env:PYTHONPATH='src'
& '.venv/Scripts/python.exe' -m fairmatch.model_loader --download
```

No provisioning was needed during Phase 7. The model manifest pins current file content, but equivalence to the historical notebook's exact model revision is **not verified**. Preserve historical cached predictions as a separate provenance track. Model files are excluded from Git and must be supplied separately for offline setup.

Ranking uses deterministic tie-breaking and no training. Repeated lexical preparation matched exactly. Existing bootstrap protocols retain their recorded seeds (Phase 2: 20261201); do not silently change past runs. CPU/library differences can change floating-point results; fixed seeds alone do not guarantee byte-identical embeddings. TF-IDF is fitted per uploaded batch, so cross-batch scores are not directly comparable. No clean-environment rebuild or multi-user load test was run.

## Privacy and operational limitations

Uploaded resume/job text and results are held in session memory; the shared resource cache holds the model, not submitted text. JSON downloads contain personal data. Clearing results does not guarantee clearing uploader state or secure memory erasure. No authentication, public-service retention policy, parser process isolation or resource-timeout enforcement is provided. File/page/text limits reduce but do not eliminate malformed-file resource risks. Parser exception details and filenames can reveal information; deployment needs a separate operational review. No public deployment is approved by these tests.

Scanned PDFs require OCR outside this prototype; complex layouts may lose ordering. Model token truncation is unchanged. Exact normalized duplicate rejection can reject legitimately identical resumes and requires user review. Lexical skill evidence is not Transformer attribution. Credentials are extracted assertions, not verified qualifications. Conservative unknown handling is not evidence of absence, and limited extraction can make hybrid scoring effectively semantic-only. Browser accessibility, native uploads/downloads, concurrent-user isolation and independent human explanation review remain **not verified**; none is claimed as completed by AppTest.

## Alignment with the six research objectives

| Objective | Status | Remaining evidence/gap |
|---|---|---|
| Sentence-transformer cosine matching | Implemented | Live offline inference verified; historical model revision equivalence unknown; truncation retained. |
| Combined semantic/structured scoring | Partial | Fixed evidence-conditioned hybrid implemented; experience and qualifications are conservative lexical rules, not comprehensive assessment. Unknown requirements excluded from numeric penalties and flagged for review. |
| Evidence-backed explanations and contributions | Partial | Spans, requirement states, actual components and rank movements available; independent human semantic validation pending. |
| Reproducible lexical/semantic/structured/fairness comparison | Partial | Existing lexical/semantic/fairness results preserved; hybrid final comparison pending. No standalone structured-only ranking mode; do not invent that baseline or equate it with hybrid. |
| Ranking quality and group disparities | Partial | Existing pooled utility/full-population group diagnostics implemented; hybrid evaluation and new judgment coverage pending. School-label legitimacy unverified: exploratory group analysis, not demographic fairness. |
| Transparent status and limitations | Implemented | Phase reports disclose annotation provenance, incomplete judgments, proxy groups and extraction limitations. |

## Completion and readiness decision

All feasible bounded Phase 7 technical checks are completed; confirmed regressions are fixed and tested. Remaining items above are explicit external-validation or production-hardening limits, not hidden failures. No technical blocker was found for preparing Phase 8. **Ready for Phase 8 only after explicit approval**, using the prospective plan and resolving annotation/coverage decisions before claims of full-ranking utility. Missing research papers are not blockers. No final comparison, sensitivity sweep, new labeling, paper writing or ETE work was performed.
