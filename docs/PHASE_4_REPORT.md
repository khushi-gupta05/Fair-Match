# Phase 4 technical completion

See [final completion report](PHASE_4_COMPLETION.md) for results, review, tests and Phase 5 readiness. The milestone below is historical and superseded.

# Phase 4 milestone: lexical evidence

4 December 2026. Phase 4 started; ETE report task cancelled by owner. Phase 5 not authorized.

## Completed

- [explanations.py](../src/fairmatch/explanations.py): versioned vocabulary consolidated from notebook cells 59/78, aliases, compound-match suppression, exact character spans, conservative negation flags, required/optional/unspecified distinctions, and separate rank-change descriptions.
- Unknown job extraction yields null coverage, not zero. Missing resume evidence does not assert lack of competence. Experience extraction preserves explicit year mentions without inferring career totals or compatibility.
- [test_explanations.py](../tests/test_explanations.py): ten focused unit tests plus evidence-span integration across all 960 real pairs.
- [Generated evidence](../results/explanations/phase4_10f353e27ca15cea/explanations.jsonl) and [manifest](../results/explanations/phase4_10f353e27ca15cea/manifest.json): source/code/output hashes; original input hash unchanged. No model inference, ranking experiments, label edits or hybrid-score changes.

## Validation

Existing venv, no installations. Command: `python -B -m unittest discover -s tests -v`: 95 tests passed in 18.885 seconds. After improving sentence boundaries, the 11 explanation tests passed again in 3.333 seconds. Existing regression checks passed; this is bounded evidence, not a guarantee of no possible defect.

## Working explanation protocol

These are lexical evidence summaries, not causal/model-faithful explanations of Transformer scores. Mention coverage is the number of distinct affirmative job mentions evidenced in the resume divided by distinct affirmative job mentions. It is not required-skill coverage or a qualification score. Explicit optional/required cues are retained as metadata; complex clause scope is conservative and may need review. No new hybrid ranking score is introduced. School category is not qualification.

Evidence spans are half-open Python character offsets into unchanged raw text. Compound matches supersede contained generic aliases. Negation-bearing clauses are marked uncertain and excluded from affirmative coverage; this can undercount skills when negation scope is complex. Date ranges are not summed; numeric years are mentions only. Terms outside the vocabulary are not understood. These limits must appear in any interface or paper using these outputs.

## Remaining Phase 4 work

Phase 4 is **not yet complete**. Independently review representative mobile/data and ambiguous examples against source text; quantify extraction errors with a reviewed reference set rather than calling span-integrity tests semantic accuracy. Add regression fixtures for discovered errors, including complex negation, alternatives and section-level optionality. Validate actual Phase 3 rank-change explanations against saved experimental rows (helper unit test alone is insufficient). Establish whether any model-faithful explanation method is needed; current lexical output makes no faithfulness claim. Consider a separate vocabulary configuration once review fixes the schema. No paper or unavailable document blocks this technical work.

Resume from this milestone without repeating Phase 0–3. ETE Word work is cancelled, not blocked. Stop before Phase 5.
