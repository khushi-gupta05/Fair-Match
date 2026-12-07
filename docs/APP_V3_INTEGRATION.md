# Selectable v3 application integration — 7 December 2026

Implemented [app_ranking.py](../src/fairmatch/app_ranking.py): original lexical/semantic/hybrid delegate unchanged to the frozen pipeline; only hybrid_v3 calls the exact frozen v3 scorer. Lexical remains default. Selector distinguishes Hybrid v1 (original) and Hybrid v3 (corrected partial evidence). Temporary reranker adapters preserve original cosine/scores; policies change positions, not contributions. Downloaded submitted state includes mode/policy and each v3 row includes scorer_version, requirements, evidence states, counts, contributions and original/adjusted ranks. Null/unavailable versus unsupported/unknown evidence is explained beside components. No model, weights, frozen scorer or research artifact changed.

## Validation

Full regression and offline acceptance suite: **135 tests passed in 59.167 seconds**. New tests verify all 960 identical-input scores/components and ranks against frozen v3 outputs for baseline/equal/proportional, contribution sums, nonmutation, JSON method/policy metadata, exact legacy delegation and input guards. Expanded AppTest exercises real offline v3 UI inference and equal mitigation, preserving single model-cache load. Native browser picker/download interaction was not tested; JSON payload contents and app submission flow were tested. No completed comparative experiments rerun; only parity/regression checks.

Editor diagnostics: no errors. Existing Streamlit use_container_width deprecation and bare-mode warnings remain nonfatal.

Integrity: 348 manifest entries checked, 346 matched. Two older Phase 1 manifests (phase1_133e269e1e99b412 and phase1_dc3710ec4ef92186) reference a different historical docs/phase1_decisions.json hash; that file was not modified by this task. All checked research output hashes and current v3/frozen-pool inputs matched. Ten local model file hashes also matched. [Detailed check](app_v3_integrity_check.json). Historical mismatches were not rewritten or “repaired.”

README, user guidance, architecture and demo walkthrough updated. Older phase reports describe historical states; this report supersedes their “v3 not integrated” statements.

## Launch and test (PowerShell)

```powershell
Set-Location 'C:\Users\krish\OneDrive - galgotiasuniversity.edu.in\Desktop\Fair Match'
& '.venv/Scripts/python.exe' -m streamlit run app/streamlit_app.py --server.address=127.0.0.1 --server.port=8501
```

Open http://127.0.0.1:8501. Stop with Ctrl+C. Tests from the same root:

```powershell
$env:PYTHONPATH='src'
$env:FAIRMATCH_LIVE_TEST='1'
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -v
Remove-Item Env:FAIRMATCH_LIVE_TEST
```

## Manual browser checklist — still to perform

- Confirm lexical default and separate v1/v3 labels.
- Upload distinct TXT/PDF/DOCX resumes, preview parsed text, submit each method.
- In v3 verify score/component sum, unavailable nulls, job-fixed assessability, unsupported communication and mandatory review semantics.
- Switch scorer without resubmitting: old results must remain clearly last-submitted; resubmit and verify method/version changes.
- With 10+ distinct synthetic resumes and legitimate labels, test both policies and compare original/adjusted ranks; scores must not change due to mitigation.
- Download JSON and verify mode/policy/scorer_version, evidence, components and ranks match the displayed submitted result.
- Check empty/duplicate/malformed inputs, clear results, narrow viewport and model-unavailable error. Do not infer competence or fairness from missing evidence/proxy groups.

No clean-machine/live-browser certification, production deployment, weight tuning or paper writing. Fresh upload embeddings may differ from historical cached predictions; parity is guaranteed only for identical scorer inputs, not arbitrary new documents.