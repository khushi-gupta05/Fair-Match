# FairMatch Phase 2 readiness

**Status update — 2 December 2026:** the owner approved Phase 2 after this readiness
assessment. Phase 2 is now complete; see [PHASE_2_REPORT.md](PHASE_2_REPORT.md).
The Phase 1 readiness evidence below is preserved as a historical record. Phase 3
has not been approved or started.

Decision: **READY for the approved two-model pooled ranking evaluation, awaiting
explicit Phase 2 approval.** Phase 1 technical work is complete as of 1 December 2026.
No ranking or fairness experiment was run, and READY does not authorize execution.

The owner's corrected workflow bases development on available implementation, data,
objectives and documented requirements. Research-document alignment is **Pending
verification**, non-blocking. The final paper must report what is implemented and
measured; unavailable papers do not prescribe new implementation requirements.

## Task-by-task completion

| Phase 1 task | Status | Evidence / remaining action |
| --- | --- | --- |
| Dataset/schema/key/text validation | Completed | 960 unique pairs, 12 jobs, 80 per job; required fields, source text, word counts and school mapping pass |
| Original/completed annotation validation | Completed | 197 pairs each; no missing/extra/duplicate pairs or missing/invalid labels/notes |
| Annotation provenance and rubric | Completed | Gemini-generated and researcher-reviewed per owner declaration; unchanged 0–3 labels; workbook approval hash verified |
| Uncertain-annotation investigation and logging | Completed | 107 unresolved flags across 96 pairs; all notes screened and targeted evidence inspected; no fabricated resolutions |
| Prediction source, validity and coverage | Completed | Each model covers all 960 source pairs and 197 judged pairs; finite scores and valid per-job ranks; 15 historical CSVs inventoried |
| Reproducible pooled dataset | Completed | One-to-one joins, both scores, preserved labels, 763 explicit unjudged exclusions, hashes and overwrite protection |
| Metric definitions and limitations | Completed | Pool-only universe, threshold >=2, gains 2^rel−1, ties, eligible jobs and undefined cases documented |
| Lightweight tests, reproducibility and readiness | Completed | 38 tests pass; actual publisher succeeds; consistent summary/manifest readiness; input/output checks below |
| Comparison with unavailable research documents | Incomplete — non-blocking | Pending verification. Documents absent; compare when available. Owner explicitly removed this from the technical completion gate |
| Further human adjudication of logged flags | Incomplete — non-blocking | No new reviewer resolutions supplied. Retain approved labels and flags; researcher may add dated reasoning later |
| Blocked technical tasks | None | No missing technical prerequisite for the approved Phase 2 comparison |

## Verified data and prediction evidence

[Current validation summary](../results/audit/phase1_86c601b9a3b430aa/validation_summary.json),
[manifest](../results/audit/phase1_86c601b9a3b430aa/manifest.json),
[pooled dataset](../results/audit/phase1_86c601b9a3b430aa/pooled_evaluation_dataset.csv)
and [per-job coverage](../results/audit/phase1_86c601b9a3b430aa/judged_pool_coverage.csv).

- Source: 960 pairs, 12 jobs, 80 candidates each. No duplicate pair keys.
- Judgments: 197/197 complete, unchanged labels 0=0, 1=6, 2=62, 3=129.
- Both models: 960/960 source predictions and 197/197 judged predictions; zero
  missing scores or unmatched judged pairs. Original score export matches exactly;
  the legacy TF-IDF rounding difference is at most 4.9966e-10, below tolerance 1e-7.
- Every job000–job011 pool has 14–19 judged candidates, complete coverage and at
  least one relevant judgment. All 12 qualify at the intended K=10.
- All 763 outside-pool pairs are individually accounted for, with no imputed label.
- Original datasets, annotations, notebook and saved model scores are preserved.
  New snapshots supersede old readiness decisions without overwriting prior runs.
- Tests: 38/38 on existing Python 3.14.6. Coverage includes malformed input rejection,
  exact labels/joins, zero versus missing labels, changed approval snapshots,
  complete mismatch reporting, insufficient pool/score coverage, deterministic
  publication and preservation. Test suite does not run ML dependencies or models.

## Unresolved concerns and their effect

| Concern | Current handling / action | Blocks approved Phase 2? |
| --- | --- | --- |
| 90 explicit Borderline 2/3 notes | Preserve approved judgments and uncertainty flags; review rationale if needed | No |
| Nine legacy 0–2 overlaps | No subtraction, merging or invented adjudication; approved workbook remains the evaluation source | No |
| Eight metrics-term ambiguities | Literal general-success-metrics mentions are not confirmed job-specific skill evidence; contextual review remains open | No |
| AI-assisted judgments, no independent annotators/IAA | Explicit provenance disclosure; no independent-ground-truth or reliability claim | No |
| Selection bias and label imbalance | 191/197 binary positives; seven all-positive pools; interpret binary metrics cautiously and use the approved graded metric | No |
| Unknown dataset origin, licensing/permissions, category definitions | Retain disclosure gaps in data card; obtain owner records before final provenance/generalization claims | No for local saved-score evaluation |
| Educational cues/repeated text; unmeasured semantic validity | Preserve data; discuss bias/representativeness; broader robustness work belongs to later phases | No |
| 15 unjudged exported fairness-top-10 pairs | Outside approved two-model pool; later fairness work needs an agreed coverage policy | No |
| Different historical fairness orders and proxy labels | Do not mix those results with approved workbook-label evaluation | No |
| Historical notebook/global state and unsaved model revision/embedding provenance | Reuse validated scores; clean reruns/model reproducibility remain unverified and require separate work | No |
| Sample blank header and legacy extra column | Derived repair retained; original extra value preserved with unresolved meaning | No |
| Research documents absent | Pending verification; compare later and base final paper on verified implementation/results | No |

The [review log](../results/annotation_review_log.csv) remains unchanged with blank
resolutions. The 107 flags overlap across 96 pairs and are not 107 confirmed errors.
The validation utility does not certify annotation semantics, actual hiring suitability
or other Python/ML environment compatibility.

## Next step

Wait for explicit Phase 2 approval. Once approved, implement and test the metrics
in [EVALUATION_PROTOCOL.md](EVALUATION_PROTOCOL.md) using this frozen judged pool
and saved TF-IDF/Transformer scores. Do not regenerate embeddings, add fairness
experiments, relabel candidates or rewrite papers as part of this Phase 1 closure.
