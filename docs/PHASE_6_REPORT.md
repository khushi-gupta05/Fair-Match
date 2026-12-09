# Phase 6: Streamlit research prototype

## Model-loading repair — 6 December 2026

Confirmed on project venv Python 3.14.6: the configured model ID was correct,
but the user's Hugging Face directory contained no model weights. A local-only
load reproduced LocalEntryNotFoundError followed by the generic connection error.
No project-local model was present. The previously used model family was
all-MiniLM-L6-v2, but earlier notebook revision provenance was not recorded.

Added [model_loader.py](../src/fairmatch/model_loader.py). The app retains
`st.cache_resource` and now loads the complete project-local model, with optional
`FAIRMATCH_MODEL_PATH` override. If unavailable, it checks the existing Hub cache
locally and raises an actionable error. App execution never downloads automatically.
One explicitly authorized provisioning run downloaded the same model ID and saved
it under models/all-MiniLM-L6-v2. Weights are excluded from Git; fingerprints are
recorded in [local_model_manifest.json](local_model_manifest.json). Original scores
and experiments remain unchanged; exact historic model-revision parity is unverified.

One-time recovery command if model files are removed:

```powershell
$env:PYTHONPATH = 'src'
& '.venv/Scripts/python.exe' -m fairmatch.model_loader --download
```

Provisioning first reuses an existing complete local/Hub model. With internet it
downloads only when local loading fails. Subsequent application loads are offline.
Restart the existing Streamlit process after pulling this code if necessary.

Actual verification: HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1, real MiniLM,
Streamlit AppTest, two UTF-8 resume uploads supplied through a patched upload widget,
semantic mode, job entry, Review candidates click and results rendering. No app
exceptions/errors; Python candidate score 0.9471229314804077, chef candidate score
0.15946929156780243. No TF-IDF fallback or dummy semantic values were used.
This is end-to-end application logic through Streamlit's testing interface;
native browser file-picker/download interaction remains unverified. Model resource
cache remains in place. This repair does not change matching methodology.

6 December 2026. Application implemented; Phase 7 not authorized. Earlier scoring logic, datasets and experimental results are unchanged.

## Run

From the project root using the existing environment:

```powershell
& '.venv/Scripts/python.exe' -m streamlit run app/streamlit_app.py
```

Installed the two necessary application dependencies, Streamlit 1.68.0 and pypdf 7.3.0, recorded in [app/requirements.txt](../app/requirements.txt). DOCX uses existing defusedxml and the standard ZIP reader. No model download, training or comparative experiment was run.

## Features and architecture

- [streamlit_app.py](../app/streamlit_app.py): wide responsive Streamlit layout, persistent submitted results, sidebar controls, candidate comparison up to three candidates, evidence expanders, parsed-text preview, original/adjusted ranks, score components, session clearing and full JSON download.
- [app_service.py](../src/fairmatch/app_service.py): bounded TXT/PDF/DOCX parsing; fresh batch TF-IDF and optional normalized MiniLM embeddings; generated candidate IDs independent of filenames. Uploaded files are never used as filesystem paths.
- Existing [pipeline.py](../src/fairmatch/pipeline.py) supplies lexical/semantic/hybrid ranking and validated experimental reranking. Semantic model is resource-cached, local-files-only. Uploaded text/embeddings are not globally cached or intentionally persisted.
- The lexical adapter uses a temporary numeric placeholder required by the existing pipeline, but marks semantic unavailable and removes semantic/hybrid outputs from lexical UI/downloads; it never presents the placeholder as a model prediction.
- Required/optional/unknown indicators and unverified experience/qualification evidence appear in structured JSON expanders. Hybrid components are explicitly distinguished from the active score in semantic mode.
- Manual binary labels and explicit legitimacy attestation are required for group auditing. No resume-based group inference. Both groups and at least 10 candidates are required for the top-10 audit display. Original/displayed group counts, shares, rates and discounted exposure are shown with a selection-rate chart. Quotas do not establish demographic fairness.
- Methodology, uncertainty, privacy and prototype status are visible in the application. No automated acceptance/rejection actions exist.

## Validation and limitations

[test_app.py](../tests/test_app.py) checks TXT parsing, generated DOCX parsing, rejection of malformed/unsupported/empty files, live TF-IDF-to-pipeline integration and Streamlit initial/empty-submit error flow. The tests do not establish correctness of every real-world PDF layout or OCR. Parser errors are displayed instead of accepting empty extracted content.

Limits: 30 resumes, 5 MB/file, 30 PDF pages, 100,000 extracted characters and 20,000 job characters. Scans require external OCR. DOCX table reading order and PDF layouts can lose semantics; users must inspect extracted text. UTF-8 TXT only. Model token truncation remains a limitation for long texts: this app does not implement chunk aggregation. Local semantic inference and full browser upload interaction have not been exercised in this milestone; no claim that semantic accuracy on new uploads was validated is made. TF-IDF is refit per uploaded batch, so scores are not directly comparable across batches.

Manual legitimacy attestation is not independent label verification. UI labels map internally to the legacy binary field solely as an adapter; they are not inferred school categories. No exposed endpoint should be deployed publicly without authentication, privacy controls, resource isolation and retention policy. JSON downloads contain personal data. Streamlit session cleanup does not promise forensic memory erasure.

## Phase 7 readiness

Ready for focused robustness/application testing after explicit approval. Priorities: real PDF/DOCX fixtures, mocked semantic success/failure and inference parity, full upload/download browser flow, accessibility/layout review, long-text handling, resource bounds and privacy controls. Prototype implementation is delivered, with live semantic execution and end-to-end browser verification explicitly unverified. No final experiments, paper, ETE or Phase 7 work started.

Test outcome: 5/5 tests passed in 21.401 seconds. Streamlit AppTest reported no application exceptions on initial render or empty submission. Expected malformed-PDF diagnostics and bare-mode ScriptRunContext warning occurred. No editor errors in app/service modules.
