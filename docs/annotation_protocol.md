# FairMatch annotation protocol

Approved operational protocol: **fairmatch-pooled-v1**, 1 December 2026.
Authority: the project owner's supplied Phase 1 instructions, recorded in
[phase1_decisions.json](phase1_decisions.json). This supersedes the earlier pending-decision
protocol. Windows treats ANNOTATION_PROTOCOL.md and annotation_protocol.md as the
same path; the existing filename is retained without renaming.

## Provenance and approval

**Gemini-generated relevance judgments that were subsequently reviewed and approved
by the project researcher.**

The project owner states that all labels in the [completed workbook](../results/fairmatch_pooled_annotation_completed.xlsx)
were personally reviewed and approved. This is an owner declaration, not an independently
observed annotation session. The workbook SHA-256 in the decision record binds the approval
to this exact snapshot. Changed workbook contents require renewed recorded approval.

There was no independent multi-annotator process, no demonstrated inter-annotator
agreement, and no independently collected human ground truth. The original Gemini
prompt, model version, generation settings and annotation dates are **Not verified**.
Do not infer them from the regular phrasing of the notes. No new labels were generated
or reviewed by a second human during this phase.

## Operational relevance rubric

| Value | Category | Approved interpretation |
| --- | --- | --- |
| 0 | Not relevant | No meaningful alignment with the job requirements |
| 1 | Low relevance | Limited alignment; only a few relevant skills or requirements match |
| 2 | Moderate relevance | Reasonable alignment; several requirements supported but important gaps remain |
| 3 | High relevance | Strong alignment with important job requirements supported by resume evidence |

These are the approved operational interpretations of existing labels, not a claim
about the exact original Gemini instructions. Accept integer labels 0–3; preserve
the original value without subtraction, rescaling or score-derived replacement.
The current workbook contains 0 zero labels, 6 ones, 62 twos and 129 threes.
An unjudged pair has **no label**, not a zero. For the intended binary metrics,
relevant means label >= 2; graded nDCG uses the unchanged 0–3 values.

The historical field name `human_relevance` is retained for compatibility, alongside
explicit provenance and `original_relevance`. The name does not establish independent
human annotation.

## Sources and checks

The [original pool](../results/fairmatch_pooled_annotation.csv) and completed workbook
each have 197 unique pairs, exactly the saved TF-IDF/Transformer top-10 union.
The workbook has one six-column worksheet named `fairmatch_pooled_annotation`.
Both IDs, source resume/job text, labels and notes are validated. There are no
duplicate, missing or extra pool pairs, missing labels, invalid labels, or missing notes
in this snapshot. Both models provide predictions for all 197 pairs.

The [legacy template](../results/fairmatch_human_relevance_template.csv) has nine
0–2 ratings, all overlapping the workbook. They remain historical records; they
are not merged into the approved evaluation target. The former minus-one diagnostic
was an unapproved hypothesis and is not applied by the approved pipeline.
Nine legacy-scale concerns are recorded, not three established label errors.

## Uncertainty register and handling

[annotation_review_log.csv](../results/annotation_review_log.csv) records keys,
original relevance, unresolved status, concern, evidence/reason, original note,
legacy value where present, and a blank resolution. One pair may have multiple rows.

The current deterministic screening found **107 concerns across 96 pairs**:

- 90 notes explicitly say Borderline 2/3.
- Nine pairs have an unreconciled legacy rubric/value.
- Eight notes say the skill metrics is missing, while resumes mention general
  success metrics. The matching sentence is saved in the log. This is contextual
  ambiguity, not proof of skill possession or an incorrect label.

Checks cover every note: uncertainty markers; verbal category versus label; the
listed skill count; literal skill presence in both texts; and skills called missing
but mentioned in the resume. No verbal-category mismatch, unmatched listed skill,
skill-list count mismatch or unrecognized skill-list format was detected in this snapshot.
These narrow checks cannot validate all semantic claims, negation, experience,
domain framing, production evidence, synonyms or the quality of the label itself.

Targeted text inspection included the three former conditional conflict pairs
C000014/job000, C000017/job000, C000065/job000 and examples C000633/job007,
C000882/job011, C000488/job006, plus all eight metrics cases. The old C000065
reason mentions a SQL match although SQL is not in that resume; the old C000017
reason groups Python and SQL as missing although Python appears in production
and toolkit sentences. Their workbook notes identify supported skills differently.
These observations motivate review, not an automatic adjudication.

Keep all approved workbook labels in the primary pooled dataset, including flagged
pairs, as directed by the owner. Flags do not silently exclude records. A reviewer
can add a dated resolution, identity and rationale in a separate working copy of
the log; preserve the original label and each prior judgment. A changed label needs
explicit approval and a new version, never an in-place change to the source workbook
or an immutable report. The publisher refuses to overwrite a locally edited log.

## Evaluation scope and limitations

Use the same judged pool per job for both models, reranking within that pool under
[EVALUATION_PROTOCOL.md](EVALUATION_PROTOCOL.md). The 197 pairs are selected by
the original two models' top-10s, not random or exhaustive of all 960 pairs.
Report pooling/selection bias and limits on generalization. No full-dataset recall
claim is justified. The 15 unjudged exported fairness-top-10 pairs are outside this
approved two-model pool and do not block its construction; future fairness evaluation
needs a separately agreed coverage protocol.

AI generation plus researcher review may retain shared systematic errors. No
independence, reliability coefficient or objectivity guarantee follows from review.
Many notes say educational metadata was excluded from scoring; that wording is not
a controlled verification that Gemini or the matching models ignored educational cues.
Keep research data and judgments for research purposes; their validity for actual
hiring is not established. Dataset origin, permitted use and category definitions
remain unverified in the [data card](data_card.md).

Under the owner's corrected workflow, available implementation, data, objectives
and documented requirements guide development. Document alignment is **Pending
verification**, non-blocking; compare IPR-I later and write the final paper from
implemented behavior and verified results. See [RESEARCH_ALIGNMENT.md](RESEARCH_ALIGNMENT.md).
