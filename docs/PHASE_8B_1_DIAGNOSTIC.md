# Phase 8B.1 — focused diagnostic audit

7 December 2026. Frozen configurations, annotations and experimental results unchanged. No inference, retraining, weight tuning or new comparative experiment. Diagnostic implementation: [diagnostic_audit.py](../src/fairmatch/diagnostic_audit.py); executed successfully using the existing environment with `PYTHONPATH=src`, `python -B -m fairmatch.diagnostic_audit`.

## 1. Root cause and availability

[hybrid.py](../src/fairmatch/hybrid.py), `structured()` detects skills, but marks a clause required only for the exact words `required|must|mandatory`. `score()` discards every job item without that flag. All 12 actual descriptions use formulations such as “Candidates should demonstrate practical experience with python, sql…” instead. Thus skills ARE extracted, but none becomes a scored requirement. The prior description “structured components unavailable” must not be interpreted as “no skills were found.”

| Job | Pairs | Extracted job skill mentions (duplicates included) | Required items | Available skills / experience / qualifications |
|---|---:|---:|---:|---|
| job000 | 80 | 11 | 0 | 0 / 0 / 0 |
| job001 | 80 | 5 | 0 | 0 / 0 / 0 |
| job002 | 80 | 5 | 0 | 0 / 0 / 0 |
| job003 | 80 | 11 | 0 | 0 / 0 / 0 |
| job004 | 80 | 4 | 0 | 0 / 0 / 0 |
| job005 | 80 | 5 | 0 | 0 / 0 / 0 |
| job006 | 80 | 5 | 0 | 0 / 0 / 0 |
| job007 | 80 | 5 | 0 | 0 / 0 / 0 |
| job008 | 80 | 9 | 0 | 0 / 0 / 0 |
| job009 | 80 | 6 | 0 | 0 / 0 / 0 |
| job010 | 80 | 6 | 0 | 0 / 0 / 0 |
| job011 | 80 | 5 | 0 | 0 / 0 / 0 |

Each structured scoring component is available in **0/960 pairs (0%)**, also 0/80 in every job. Semantic component is available throughout. No extracted job experience or qualification items exist. The jobs provide generic practical-experience wording rather than numeric domain-specific years or explicit degree requirements supported by this extractor. Resume-side extraction cannot activate a component when its job-side requirement is absent.

Mandatory handling is not an independent numeric component: it is a review flag over unknown recognized requirements, with no penalty. Here the requirements list is empty, so the flag is false for all pairs by construction. False means “no recognized unknown mandatory item,” NOT “all mandatory qualifications verified.”

## 2. Defect versus limitation

- **Verified extraction coverage mismatch:** the narrow required-word gate misses the dataset's explicit skill-expectation wording. This is a functional limitation of the implemented heuristic, not evidence that skills are absent. A broader requirement interpretation requires human validation before a new experiment.
- **Dataset/feature limitation:** the inspected descriptions lack usable explicit numeric experience and degree requirements. Generic practical experience is not a defensible substitute for a numeric minimum, nor can a school group stand in for qualification.
- **Conservative scoring design:** even with recognized requirements, a component is 1 only when every recognized item is supported, otherwise None. Partial coverage is disclosed but not scored. This all-or-unknown design can suppress useful evidence; it is intentional in code, not an arithmetic bug.
- **Secondary code risks (not established as causes here):** splitting clauses on every period can break dotted skill aliases and decimals; skipping an entire clause containing `or`/`seeking` is overbroad; repeated requirements use last-value dictionary replacement. These require targeted examples/tests before correction. No frozen code was changed.
- **No integration or normalization failure found:** Phase 8B verified calculated primary hybrid scores against all cached primary hybrid scores. The current diagnostic confirms empty job requirements explain the available-component table without requiring a broken join hypothesis.

## 3. Why hybrid matches semantic

With only semantic available, numerator=.60*((cosine+1)/2), denominator=.60. Hybrid therefore equals `(cosine+1)/2`, **not the raw cosine score**. This strictly increasing transformation preserves ordering, and the same tie-break source preserves ties. Changing the semantic weight while all other components remain unknown cancels out identically. Equal relevance order feeds the same mitigation ordering. Equal metrics are consequently expected; this is a degenerate sensitivity experiment, not proof of hybrid robustness or superiority.

## 4. Lexical nDCG audit

Independently reconstructed each job's lexical judged-pool order from full-precision saved TF-IDF scores, original TF-IDF rank and candidate ID; every saved pool order matched. Recomputed DCG with `(2^label−1)/log2(position+1)` and IDCG from the same job's complete expanded pool, then macro-averaged 12 jobs: **0.9846163332527077**, matching the reported result. No metric/order defect was found. Earlier Phase 8B checks validated all 41 new IDs, texts and labels and preserved the 197 original judgments. The expanded pool is 238 unique keyed judgments.

Correct computation does not establish unbiased relevance validity. The original 197-pair pool was selected from lexical/semantic top-10 unions; it is not a random population sample. Labels are Gemini-assisted and owner-reviewed, not independent multi-annotator ground truth. Of 238 labels, 227 are binary relevant and none is 0; binary metrics have limited discrimination. New judgments were selected to fill mitigation coverage. School information was visible in raw text despite hiding model scores/ranks/group columns. Potential lexical-cue preference in annotation is a hypothesis, not a demonstrated cause: original Gemini prompts/settings are unavailable. Repeated boilerplate and shared skill wording in the actual jobs can favor lexical overlap; its causal contribution was not measured.

This nDCG is pool-relative. Full-data Recall/IDCG and general hiring quality remain unknown. Changing the pool changes recall denominators; historical pool results must not be described as like-for-like performance changes.

## 5. Transformer truncation and preprocessing

Notebook [01_dataset_analysis.ipynb](../notebooks/01_dataset_analysis.ipynb), cells 6–7 and 47–48 (one-based including markdown), load all-MiniLM-L6-v2 and encode raw string-converted text, without visible chunking or explicit max sequence length. Cell 4 TF-IDF uses English stop words and max_features=5000, fit on concatenated resumes/jobs. That is corpus-fitted unsupervised vocabulary, not supervised label training; it is not identical to the upload app's per-batch vectorizer configuration. Final evaluation reuses notebook cached scores, not app scores.

Local tokenizer-only diagnostics (no model loaded, truncation disabled, special tokens included): resume length **214–275 tokens**; **129/960 (13.4375%) exceed 256**, none exceed 512. All 12 jobs are **227–244 tokens**, below 256. These counts describe the current local tokenizer. Historical tokenizer/model revision equivalence and actual runtime truncation limit were not recorded; therefore historical truncation is **not verified**. If its limit was 256, those 129 resumes would have truncated tails. No counterfactual embeddings were generated, so any effect on semantic metrics or skill retention is unmeasured. Lowercasing is enabled in the current tokenizer configuration; notebooks show no additional custom preprocessing in the inspected encoding cells. Do not attribute the semantic result to truncation without a controlled follow-up.

## 6. Six-objective status

| Objective | Implementation / empirical status |
|---|---|
| Transformer cosine matching | Implemented and evaluated with cached predictions; provenance/truncation uncertainties remain. |
| Combined structured/semantic scoring | Implemented for restrictive explicit inputs, but structured contributions inactive on this entire dataset. Empirical combined-scoring objective not demonstrated. |
| Evidence-backed explanations | Lexical spans, states and score components implemented; independent human explanation correctness and Transformer attribution not established. |
| Reproducible comparisons | Lexical, semantic, hybrid configurations and mitigation compared; hybrid is degenerate here, standalone structured-only baseline absent. |
| Ranking quality/group disparities | Pool-relative quality and full-population proxy-group diagnostics measured; legitimate demographic fairness, causal discrimination and full-population relevance not established. |
| Transparent reporting | Versioned data/results, provenance, coverage and negative findings available. Original source/license/group legitimacy and historical model parity remain unresolved. |

## Evidence-supported next actions (not executed)

1. Independently review the 12 jobs' “should demonstrate” and similar requirements, then design/version a contextual extractor with held-out regression cases; do not silently reclassify every mention as mandatory.
2. Separate “no recognized requirements” from “all requirements supported” in review semantics. Preserve unknown versus absent competence.
3. Acquire authentic explicit experience/qualification requirements or keep those objectives explicitly unvalidated; never fabricate fields or infer merit from school categories.
4. If a new extractor is approved, freeze it before a new comparison and use separate development evidence. Final 238 judgments must not become tuning targets; retain the current negative-result version.
5. Verify historical model/tokenizer settings if artifacts exist. Any chunking/truncation counterfactual is a separately approved experiment with unchanged evaluation scope, not a presumed fix.
6. Obtain independently blinded annotation checks and investigate pooling/label reliability before general superiority claims.

Audit complete. No paper writing, Phase 9, scoring correction or new experiment started.