# FairMatch

Research prototype for resume–job ranking, lexical evidence explanations and exploratory group-based reranking. Supports human review, not automated hiring decisions.

## Start

Tested project environment: Windows, Python 3.14.6. From the repository root:

```powershell
& '.venv/Scripts/python.exe' -m streamlit run app/streamlit_app.py
```

For a separate environment, create a venv and install [requirements.txt](requirements.txt) and [app requirements](app/requirements.txt). This recipe has not been independently verified on a clean machine; do not replace the existing environment just for the demo. A complete local MiniLM model is required for semantic/hybrid modes. See [setup and user guide](docs/setup_user_guide.md).

## Important version distinction

The app defaults to lexical and preserves **Hybrid v1 (original)**. Select **Hybrid v3 (corrected partial evidence)** to use the exact frozen research scorer through a separate application adapter. V3 exports identify the scorer and policy. Identical text and semantic inputs reproduce saved v3 scores; fresh upload scores need not equal historical corpus predictions.

## Results and navigation

- [Latest common-pool results](results/final/phase8b2_v3_comparison/RESULTS.md): 285 AI-assisted judgments with explicitly mixed review provenance.
- [Corrected evaluation report](docs/PHASE_8B_2_V3_EVALUATION.md) and [closure evidence](results/final/phase8_closure/).
- [Claims and evidence](docs/claims_evidence_matrix.md), [architecture](docs/architecture.md), [demonstration](docs/demo_script.md), [final checklist](docs/final_checklist.md).
- [Progress](PROJECT_PROGRESS.md), [historical audit/roadmap](PROJECT_AUDIT.md), [annotation amendment](docs/ANNOTATION_PROTOCOL_AMENDMENT_V2.md).

V3 baseline pooled nDCG@10=.824149 versus semantic=.696336 and lexical=.984616: improvement over semantic, not over lexical. School proxies do not establish demographic fairness. Explanations are lexical evidence, not Transformer attribution; credentials are not verified. See the reports for pooling, annotation and truncation limitations.

## Reproduce core checks/results

```powershell
$env:PYTHONPATH='src'
& '.venv/Scripts/python.exe' -B -m unittest discover -s tests -p test_hybrid_v3.py -v
& '.venv/Scripts/python.exe' -B -m fairmatch.evaluate_v3
& '.venv/Scripts/python.exe' -B -m fairmatch.closure_evidence
```

Evaluation reuses frozen predictions; no model inference/training is needed. Do not change frozen inputs or overwrite result versions. Existing comparison outputs are checked for exact equality on rerun. Run older phase scripts only if needed; their immutable-input checks can intentionally reject incompatible later states.
