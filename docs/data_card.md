# FairMatch data card — Phase 1 working draft

Status: **provenance pending; not approved as a final research dataset description**.
This document records the current data contract and separates inspected structure
from claims that require the project owner's confirmation.

## Sources and provenance

| Item | Status |
| --- | --- |
| Pair dataset | [pairs_longtext.csv](../data/pairs_longtext.csv) |
| Saved predictions | [fairmatch_ranked_results.csv](../results/fairmatch_ranked_results.csv) |
| Historical score export | [model_score_comparison.csv](../results/model_score_comparison.csv) |
| Original source, creator, generation process | Not verified; owner confirmation requested |
| Real versus synthetic origin | Not verified; templated language is evidence of repetition, not proof of provenance |
| License, permitted use and consent where applicable | Not verified |
| Meanings of school categories A/B/C/D | Not verified beyond the observed binary mapping |
| Annotation provenance | Gemini-generated judgments reviewed/approved by the researcher per owner declaration; [annotation protocol](annotation_protocol.md) |
| Independent human ground truth | Not established; no independent multi-annotator process or demonstrated agreement |
| Research-document reconciliation | Pending receipt of draft/complete paper, progress report and IPR document |

Phase 0 found 960 pairs, 960 candidate IDs, 12 jobs and 80 pairs per job.
These are reference snapshot counts, not assumptions that future data must retain.
The regression suite intentionally checks this snapshot; a deliberate dataset
revision requires a new manifest and reviewed changes to those expectations.

## Source schema

The composite primary key is `(candidate_id, job_id)`. Keep identifiers as strings
and join by both fields, never by row number. Missing, padded or duplicate keys
are rejected rather than silently repaired. Candidate IDs are unique in this
snapshot; the general pair key remains the contract.

| Field | Validation contract |
| --- | --- |
| `candidate_id`, `job_id` | Nonempty strings without surrounding whitespace; unique composite key |
| `resume_text`, `job_text` | Nonblank strings; copied exactly when checking derived artifacts |
| `school_category` | A/B/C/D for this dataset version; semantics still unconfirmed |
| `is_top_school` | String-encoded integer 1 for A, 0 for B/C/D in this version |
| `resume_wc`, `job_wc` | Integer strings equal to whitespace-separated word counts |

Each job ID must map to one exact job text. Repeated job text across its candidate
pairs is expected. No deduplication, text cleaning, demographic inference or
cross-job candidate expansion is performed in Phase 1.

## Prediction contract

The saved prediction key set must equal the source key set, and all eight source
fields must agree exactly. TF-IDF score is finite in [0,1]; transformer cosine
score is finite in [-1,1]. Scores remain similarities, not calibrated hiring
probabilities.

Within each job, `tfidf_rank`, `transformer_rank` and `fairness_aware_rank` must
each form the integer permutation 1..N. Original-model ranks must follow
descending scores. Ties may occupy either order in this validation step; choosing
a future tie policy is separate from verifying the saved artifact.
`fairness_selected` must agree with `fairness_aware_rank <= 10`.

`skill_coverage` must be finite in [0,1], and `proxy_relevance` must be 0/1/2.
These remain the historical proxy fields, with limitations documented in the
[audit](../PROJECT_AUDIT.md); they are not replacements for independent labels.

The approved judged-pool evaluation preserves these original ranks as provenance,
then ranks within each job's pool by score, original model rank for exact ties,
and candidate ID as a defensive final key. See [evaluation protocol](EVALUATION_PROTOCOL.md).

Other score exports are checked against saved predictions with absolute
tolerance 1e-7. This accommodates the formatting precision observed during Phase 0;
it does not authorize substituting a new model run. Original integer ranks must
match exactly where another file supplies them.

## Preservation and derived outputs

Original inputs are read-only to the validator. Input SHA-256 hashes are checked
before and after analysis, and again before report publication. Derived outputs
go into a new content-addressed directory under `results/audit/`. Existing runs
are reused only if all expected file contents are identical; altered or incomplete
runs are not overwritten. No current source dataset is overwritten.

Two known schema issues require explicit, traceable derived repairs:

- The first header in the 100-pair annotation sample is whitespace. Its derived
  copy uses `candidate_id`; keys and texts must still match the source data.
- The full annotation template contains an unnamed **eleventh** column, with
  `requirements` on the C000033/job000 row. Its derived copy uses `_unnamed_11`
  and preserves the value. Its meaning is unresolved; it is not a relevance label.

## Limitations and decisions still required

The snapshot has narrow text lengths, repeated boilerplate, only 12 job queries,
and educational cues in resumes. Generalization, leakage-resistant split design,
and real-world representativeness require an explicit research protocol.
This phase does not establish licensing, fairness of category definitions,
causal discrimination, model superiority, or ground-truth quality.

The owner must supply the dataset origin and category definitions, identify the
authoritative research scope, and confirm permitted use before this card can be
finalized.
