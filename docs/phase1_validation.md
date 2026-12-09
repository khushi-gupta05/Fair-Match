# Running the Phase 1 validation pipelines

## Current approved workflow

The [pooled builder](../src/fairmatch/pooled_dataset.py) implements the owner's
approved [decision record](phase1_decisions.json), reusing the existing
[structural validator](../src/fairmatch/data_validation.py). Both use only the
Python standard library. No model training, inference, metric experiment or
package installation is performed.

From the project root, using the selected interpreter:

```text
python -B -m unittest discover -s tests -v
python -B src/fairmatch/pooled_dataset.py
python -B src/fairmatch/pooled_dataset.py --write-reports
```

The first builder command is read-only. Only --write-reports publishes outputs.
The default project root comes from the script location; --project-root PATH
can select an explicit project copy. Python is a placeholder; exact commands are
in [PROJECT_PROGRESS.md](../PROJECT_PROGRESS.md). The utilities use Python 3.10+
language/library features; runtime tests were performed only on Python 3.14.6.
The notebook's recorded Python 3.12 ML environment has not been reproduced here.

## Checks and outputs

The approved builder validates all eight original core inputs, exact pool membership
against the saved top-10 union, all notes/labels, pair/text joins, prediction score
finiteness/ranges and full-population rank permutations. It inventories all original
result/notebook CSVs, checking keyed scores/ranks where present and finite numeric
values/unique job-method keys in historical summaries. Those proxy/fairness summaries
are not substituted for prediction records or recalculated.

The input workbook must match the researcher-approved hash. Changed workbooks
require renewed approval, not an automatic assertion that new labels were reviewed.

[Current published run](../results/audit/phase1_86c601b9a3b430aa/) contains:

| File | Purpose |
| --- | --- |
| [pooled_evaluation_dataset.csv](../results/audit/phase1_86c601b9a3b430aa/pooled_evaluation_dataset.csv) | 197 labels/notes/texts with both scores, original ranks, provenance and concern counts |
| [annotation_review_log.csv](../results/audit/phase1_86c601b9a3b430aa/annotation_review_log.csv) | 107 separate unresolved concern records, no generated resolutions |
| [judged_pool_coverage.csv](../results/audit/phase1_86c601b9a3b430aa/judged_pool_coverage.csv) | Twelve per-job judged counts, coverage and binary-label counts |
| [excluded_unjudged_pairs.csv](../results/audit/phase1_86c601b9a3b430aa/excluded_unjudged_pairs.csv) | All 763 out-of-pool keys and the exclusion reason |
| [prediction_file_inventory.csv](../results/audit/phase1_86c601b9a3b430aa/prediction_file_inventory.csv) | Source/result roles, schemas, counts and available score columns |
| [validation_summary.json](../results/audit/phase1_86c601b9a3b430aa/validation_summary.json) | Validated statistics, concerns and technical readiness and separate execution-approval state |
| [manifest.json](../results/audit/phase1_86c601b9a3b430aa/manifest.json) | Source/decision/code/output hashes and Python version |

The required [results/annotation_review_log.csv](../results/annotation_review_log.csv)
is an identical convenience copy at publication. The immutable run retains the original
screening log. The publisher refuses to overwrite different reviewer content in either
location. Review resolutions should be recorded in a separate working copy, with
identity/date/reason, and integrated only through an explicitly reviewed follow-up.

## Determinism and preservation

Run identity includes input hashes, validation and pooled-pipeline source hashes,
and output content hashes. The extension prevents approved and historical protocols
from colliding. A source/protocol/input change generates a new content-addressed
directory. Source hashes are checked before/after construction and before writing.
Existing runs must match exactly; no overwrite option exists. Manifests also record
Python version, so a different runtime can cause an explicit manifest mismatch.

No dataset, original annotation, model result or notebook is overwritten. Failed
joins report missing/extra keys and stop; no inner-join data loss or zero imputation
is allowed. Formula cells, merged cells and changed worksheet schemas are rejected.
The XLSX reader is deliberately limited to the actual single six-column table.

## Earlier structural-review workflow

The original command remains available:

```text
python -B src/fairmatch/data_validation.py
```

Its outputs reproduce the **pre-approval structural review**, including withheld
evaluation labels and the explicitly unapproved minus-one diagnostic. They are
historical diagnostics, not the active approved evaluation dataset. Existing old
runs remain unchanged. Use the pooled builder above for the current protocol.
Both readers now permit valid 0–3 workbook labels; the current file has no zeros.

Exit 0 means the requested checks succeeded, not independent ground truth, model
superiority or permission to run Phase 2. The current technical decision is
[READY](PHASE_2_READINESS.md), with 38 tests passing. The summary and manifest record
Phase 1 complete and Phase 2 execution unauthorized. Readiness requires successful
structural checks, complete model coverage and sufficient judged candidates at K=10.
Document alignment is Pending verification and non-blocking under the owner's
corrected workflow. All logged annotation concerns remain visible without changing
approved labels. Wait for explicit Phase 2 approval before running experiments.
