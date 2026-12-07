# Final application readiness audit — 7 December 2026

## Version cause and feasibility (no implementation)

The app imports `rank_candidates` from [pipeline.py](../src/fairmatch/pipeline.py), which imports `score` from frozen [hybrid.py](../src/fairmatch/hybrid.py). Its selector exposes lexical/semantic/hybrid only. V3 was deliberately added as a separate research module after Phase 6; evaluation consumes frozen v3 batch scores. No later instruction had authorized replacing the app pipeline. This is a version boundary, not a model-cache failure.

**Selectable v3 is feasible without changing scoring logic or existing defaults**, but requires a new application-side adapter rather than modifying the frozen pipeline/module (their hashes are in research manifests). Preserve the existing lexical default and hybrid-v1 option; route only a new explicitly named v3 option to `hybrid_v3.score`, preserve semantic-availability guards, exact tie ordering, reranking and original/adjusted positions. Reuse current parsing, local model and group metrics. V3 output includes components/contributions but different state counts and mandatory flags; its UI explanation must show assessability, matched/not-evidenced/contradicted/unsupported states and effective weights rather than reuse v1 semantics blindly. Mark method/version in downloads and submitted-result state. No new model/dependency needed.

Before release, require old-mode parity, fixed-input v3 parity, all-policy integration, unknown/unsupported evidence, contributions and session-state tests. Live-upload scores are not expected to reproduce historical corpus scores: TF-IDF batch fitting and historical semantic-model provenance differ. No v3 integration implemented in this audit; separate authorization required.

## Verified checks

- Existing environment Python 3.14.6; dependencies supplied by root requirements and app requirements (Streamlit 1.68.0, pypdf 7.3.0). `pip check`: **No broken requirements found**. No installs.
- Started a temporary loopback-only headless Streamlit server on port 18579. Health endpoint returned **HTTP 200 / ok**. Spawned process stopped after check. Health success alone does not prove browser interactions.
- Existing Phase 7 acceptance suite with FAIRMATCH_LIVE_TEST=1: **6 tests passed in 11.498 seconds**. Real local model inference offline, lexical/semantic/hybrid and equal-mitigation AppTest interactions, single resource-load assertion, duplicate/empty/group-input checks, blank PDF and lexical repeatability. Upload objects are injected in AppTest, not native browser file selection.
- **92 input/output hash entries** verified across Phase 8B, v3 comparison, v3 correction and frozen 285-pool manifests. No research outputs changed, no experiments repeated.
- Expected warnings: bare-mode Streamlit context and deprecated use_container_width; no test failures. Current dependency consistency is not clean-machine installation certification.

## Exact PowerShell commands

```powershell
Set-Location 'C:\Users\krish\OneDrive - galgotiasuniversity.edu.in\Desktop\Fair Match'
& '.venv/Scripts/python.exe' -m pip check
& '.venv/Scripts/python.exe' -m streamlit run app/streamlit_app.py --server.address=127.0.0.1 --server.port=8501
```

Open http://127.0.0.1:8501. Stop with Ctrl+C in that terminal. In a separate terminal, from the same root:

```powershell
$env:PYTHONPATH='src'
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -p test_app.py -v
$env:FAIRMATCH_LIVE_TEST='1'
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -p test_phase7.py -v
Remove-Item Env:FAIRMATCH_LIVE_TEST
```

Existing local weights are sufficient; no download command needed. See [setup guide](setup_user_guide.md) only if model files are missing. Do not rerun research experiments to launch the app.

## Manual browser acceptance checklist — not performed here

- Launch page; verify research-prototype notice and lexical default; remember Hybrid means v1.
- Upload distinct TXT, text-PDF and DOCX fixtures; inspect parsed text for omissions/order issues.
- Submit a job and review lexical, semantic and hybrid results; check finite scores, contributions, evidence and comparison panels.
- Change inputs; confirm results remain explicitly last-submitted until resubmission.
- Test no files, empty document, duplicate resumes, malformed PDF and invalid group labels; verify actionable errors and no stale result presented as new.
- With 10+ distinct synthetic resumes and both legitimate supplied groups, test equal/proportional views, original/adjusted ranks and group denominators. With fewer candidates, confirm warning.
- Download JSON and confirm method/input association, actual scores and evidence; remember downloads contain personal text.
- Clear results; check visible results disappear without assuming secure erasure or upload clearance. Repeat submission and verify usability on a narrow viewport.

No live-browser acceptance, native file-picker/download validation, clean-machine installation, multi-user isolation or production security certification is claimed. Local research-demo readiness is supported by automated checks; public deployment is not endorsed.