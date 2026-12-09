# Architecture and version boundaries

```mermaid
flowchart LR
  U[Job and uploads] --> P[app_service: parse and validate]
  P --> L[TF-IDF batch scores]
  P --> S[Cached local MiniLM / cosine]
  L --> V1[pipeline / hybrid v1]
  S --> V1
  V1 --> R[Baseline or experimental reranking]
  R --> UI[Evidence / comparison / export]
  C[Frozen research predictions] --> V3[Versioned hybrid_v3 partial evidence]
  V3 --> F[Saved v3 rankings and scores]
  J[Versioned approved judged pool] --> E[evaluate_v3]
  F --> E
  C --> E
  E --> T[Per-job tables / sensitivity / manifests]
```

Application entry: [streamlit_app.py](../app/streamlit_app.py); parsing/live scoring: [app_service.py](../src/fairmatch/app_service.py); offline model: [model_loader.py](../src/fairmatch/model_loader.py). Research modules: [hybrid_v3.py](../src/fairmatch/hybrid_v3.py), [evaluation.py](../src/fairmatch/evaluation.py), [reranking.py](../src/fairmatch/reranking.py), [fairness.py](../src/fairmatch/fairness.py).

V3 has fixed nominal weights .60/.20/.15/.05. On this dataset only semantic/skills are assessable, giving effective .75/.25. Technical evidence coverage uses a job-fixed denominator. Unsupported communication remains visible, not automatically matched or treated as confirmed absence. Experience/qualification contributions remain empirically unavailable. Mandatory unknowns require review, not automated rejection. Group information is used by mitigation, never to infer qualification.

App TF-IDF is fitted per upload batch; frozen notebook TF-IDF used corpus-level stop-word filtering/max_features=5000. Scores from these distinct contexts are not interchangeable. Latest tables use pool-restricted rankings; full-population fairness and coverage are separate. Dataset/model lineage is tracked by manifests, not by filename alone.


## Selectable v3 integration
The app now routes via [app_ranking.py](../src/fairmatch/app_ranking.py). Legacy modes delegate unchanged to the frozen pipeline. Only hybrid_v3 calls the frozen v3 scorer and adapts temporary rows to the existing reranker; original scores and evidence are retained. Defaults and research artifacts are unchanged.
