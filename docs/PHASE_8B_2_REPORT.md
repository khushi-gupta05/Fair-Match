# Phase 8B.2 — controlled extraction correction

Completed 7 December 2026. Separate version only; no corrected comparative utility experiments. Frozen weights, model, annotations, application and Phase 8B outputs unchanged.

## Implementation and validation

[hybrid_v2.py](../src/fairmatch/hybrid_v2.py) introduces mandatory, expected, optional and unknown levels with contextual cues. “Candidates should demonstrate” and “We expect” are expected, not mandatory. Optional cues stay optional; negated, disjunctive or conflicting clauses remain unknown. Punctuation handling preserves dotted skill aliases. Existing vocabulary and conservative experience/degree extraction remain; no synthetic qualifications or school-based merit features were added. The existing app continues to use frozen v1, not this experimental version.

Reviewed representative skill-expectation and communication sentences from every job; exported exact clauses and classifications in [requirements_review.csv](../results/diagnostics/phase8b2/requirements_review.csv). This is agent-assisted semantic inspection plus regression validation, not independent human gold extraction labels. Every job has expected items and zero recognized mandatory items. Ambiguous push/compose/batch/metrics remain excluded; labeling is absent from the existing vocabulary. Those coverage limits are disclosed rather than silently broadened. Optional security/performance/mentoring language may contain no vocabulary hits, so classification does not guarantee comprehensive extraction.

Six focused tests passed in 0.149 seconds: expected wording, four levels/conflicts, unknown handling, normalization, dotted alias, all 12 jobs and missing-mandatory review. Generation checked all 960 scores for range and contribution-sum equality. No editor diagnostics in new modules/tests. Frozen Phase 8B output hashes verified unchanged.

## Before/after component availability

| Job | Expected skill types | Skills before/after | Experience before/after | Qualifications before/after |
|---|---:|---|---|---|
| job000 | 6 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job001 | 5 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job002 | 5 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job003 | 6 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job004 | 4 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job005 | 5 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job006 | 5 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job007 | 4 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job008 | 5 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job009 | 6 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job010 | 6 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |
| job011 | 5 | 0/80 → 0/80 | 0/80 → 0/80 | 0/80 → 0/80 |

Expected job requirement recognition increases from 0/12 to 12/12, but each scored structured component remains **0/960 (0%)**. This is not a failed join: the saved requirement states show communication expected in all 960 pairs and supported in zero. Technical evidence exists (e.g. python supported in 104/240 applicable pairs, sql 96/240), but the unchanged all-or-unknown skill rule requires every expected/mandatory skill to have evidence. Therefore partial technical matches do not activate the score. Experience/qualification requirements remain unavailable from these job descriptions.

The correction reveals a second design limitation: a single unsupported soft skill suppresses the whole skill component. Do not remove communication merely to improve scores. A separately approved scoring redesign could represent partial evidence coverage without treating unknown competence as absence; that would change the scoring methodology and was not done here.

Frozen weights .60/.20/.15/.05 are retained; unknown components are omitted and remaining weights renormalized. Since only semantic is active, its effective weight is 1.0 and corrected score remains (cosine+1)/2. Missing-requirement penalty is explicitly zero; mandatory status distinguishes none_recognized, supported_evidence and review_needed. None_recognized does not mean eligibility verified.

## Ranking coverage and saved version

[Versioned outputs](../results/diagnostics/phase8b2/) include score components, availability, requirement review, rankings, coverage, diagnostics, summary and source hashes. [correction_audit.py](../src/fairmatch/correction_audit.py) reuses cached cosine scores and validated reranking. Baseline/equal/proportional corrected full rankings have complete K=5/10 coverage for all jobs against the 238-pair pool. **Zero additional unjudged pairs**; the blinded sheet is header-only and needs no labeling. No corrected P/R/MRR/nDCG was calculated. No inference, training or weight tuning occurred; the local model was loaded only to inspect tokenizer/runtime settings.

## Why TF-IDF outperforms: confirmed diagnostics

The existing jobs share extensive nontechnical boilerplate but distinguish roles through small technical lists. The table uses the versioned expected-skill set (including communication), alias-aware lexical evidence and the ORIGINAL saved full top-10 rankings, not corrected utility. It measures textual support, not competence.

| Job | Top-10 intersection | Lexical mean skill coverage | Semantic mean skill coverage |
|---|---:|---:|---:|
| job000 | 5/10 | 0.6 | 0.45 |
| job001 | 2/10 | 0.5 | 0.46 |
| job002 | 2/10 | 0.58 | 0.42 |
| job003 | 4/10 | 0.55 | 0.4167 |
| job004 | 5/10 | 0.6 | 0.5 |
| job005 | 4/10 | 0.52 | 0.48 |
| job006 | 1/10 | 0.54 | 0.4 |
| job007 | 5/10 | 0.475 | 0.4 |
| job008 | 4/10 | 0.56 | 0.46 |
| job009 | 6/10 | 0.6 | 0.4833 |
| job010 | 2/10 | 0.6 | 0.4333 |
| job011 | 3/10 | 0.56 | 0.48 |

Lexical top-10 has higher expected-skill evidence coverage in every job; overlap ranges 1–6 candidates out of 10. Communication contributes a common unsupported item to every denominator; removing it only for a diagnostic technical-only denominator preserves within-job ordering. Vocabulary excludes ambiguous terms and misses some technical terms, so these are conservative vocabulary-based counts, not comprehensive technical assessments. Expected skills cluster into backend (Python/SQL/microservices), mobile (iOS/Android/Swift-family), data (hive/dbt/trino/elt), ML (TensorFlow/retrieval), and frontend (CSS/TypeScript/webpack) groups. Shared boilerplate and scarce discriminating role keywords plausibly favor TF-IDF, but no controlled causal ablation was run.

Saved expanded-pool per-job nDCG@10: lexical exceeds semantic in all 12 jobs. Lexical range .899257–1.0; semantic .553254–.876924. Largest gap: job006, 1.0 versus .553254; smallest gap: job008, 1.0 versus .876924. Source: [existing utility table](../results/final/phase8b/utility_per_job.csv). Mean .984616 versus .696336 was independently validated in Phase 8B.1, not recomputed as a new experiment here. Keyword overlap is consistent with this gap, not proof of its exclusive cause.

Annotations remain Gemini-assisted and owner-reviewed: 238 judgments, 11 ones, 93 twos, 134 threes, zero zeros (227 binary relevant). No independent multi-annotator validation. Possible lexical preference in labeling is plausible but unverified without original prompts or blinded reannotation. School information was visible in text. Original pooling selected lexical/semantic top-10 unions; expanded pooling adds mitigation selections. This favors covered systems and does not measure population-wide relevance. Pool-relative IDCG and pooled Recall must not be described as full-corpus values.

## Actual truncation settings

Inspected the actual locally loaded SentenceTransformer: max_seq_length=256; tokenizer.model_max_length=256; truncation_side=right. Existing resumes span 214–275 tokens; 129/960 exceed the effective limit, maximum 19 tokens beyond it. All jobs are below 256 (227–244). Tokenization was requested without truncation to count lengths; the emitted length warning was expected and no embeddings were executed. A fresh current encode would truncate those resume tails. It can remove trailing evidence, but which loss changes ranking and how much remains unmeasured. Historical cached model/tokenizer revision/settings are still unverified, so current settings do not prove the historical run used exactly this configuration. No chunking, model replacement or preprocessing change was introduced.

## Remaining decisions and scope

Contextual extraction is corrected in a separate version, while partial-evidence aggregation remains intentionally unchanged. Possible follow-up: independently validate requirements, consider an explicitly approved partial-evidence scoring design, expand vocabulary using development-only evidence, and evaluate truncation counterfactuals separately. Do not tune against final labels or claim a hybrid improvement. Ordinary mixed clauses, degree equivalence, complex experience domains and negation scope still need human review. STOP after Phase 8B.2; no paper writing or Phase 9.


## Approved partial-evidence extension
See [v3 extension report](PHASE_8B_2_PARTIAL_EVIDENCE.md). Separate version activates skill evidence coverage for 960/960 pairs with job-fixed assessability; introduces 47 unjudged pairs. Earlier all-or-unknown findings remain valid for v2. No corrected comparative evaluation performed.
