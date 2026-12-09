# FairMatch research alignment — Phase 1

Assessment date: 1 December 2026. **Document alignment: Pending verification (non-blocking).**
The requested IPR-I, Complete Research Paper and Draft Research Paper are not
present in the project. The earlier progress/IPR documents are also absent.
No paper has been edited. Actual document-to-code comparison cannot be completed
from titles or inferred objectives. The owner explicitly deferred this comparison;
it is not a prerequisite for technical development or Phase 1 completion.

## Authority and evidence

The owner's latest correction makes the existing implementation, dataset, project
objectives and documented requirements the primary basis for development. Papers
are not technical prerequisites. The final research paper must reflect the system
actually implemented and verified experiments; do not modify the system to fit an
unfinished paper. IPR-I scope comparison can occur later. Exact unavailable
document contents, versions and discrepancies remain unverified, without assumptions.

The broad objectives below come from the owner's original project brief; they are
not quotations or verified contents of IPR-I. Implementation evidence is grounded
in [PROJECT_AUDIT.md](../PROJECT_AUDIT.md), saved artifacts and the Phase 1 checks.

| Owner-described objective | Implementation status | Evidence / limitation |
| --- | --- | --- |
| Semantic resume–job matching and ranking | Implemented prototype | Notebook cells 6–9, 73, 83; MiniLM cosine predictions saved for 960 pairs |
| Traditional versus transformer comparison | Scores implemented; approved evaluation pending | TF-IDF cell 4; current pooled dataset; no Phase 2 metrics computed |
| Investigate fairness | Partially implemented | Education-group top-10 analyses, cells 10–24, 42–44; group-share versus selection-rate naming issues |
| Fairness-aware reranking | Experimental | Multiple incompatible within-top-10 orders, cells 17–18, 64–65, 75; utility results cannot be freely attributed across variants |
| Explainable recommendations | Partially implemented | Lexical skills/coverage and experience demo, cells 25–33, 59–60, 78–81; no transformer-faithfulness validation |
| Evaluate ranking, fairness and explainability | Incomplete | Historical proxy metrics exist; reviewed-label evaluation and explanation validation remain pending |
| Application integration | Not implemented | No complete app or ingestion pipeline in inspected working tree |
| Reproducible annotation/prediction joining | Implemented in Phase 1 | Standard-library validator, approved pooled builder, tests and manifests |

Notebook: [01_dataset_analysis.ipynb](../notebooks/01_dataset_analysis.ipynb).
Cell references are one-based physical positions, not execution counts.

## Verified implementation/protocol differences

1. Historical notebook annotation scaffolding expects a different 0–2 label
   convention. The approved workbook protocol accepts 0–3 unchanged. Use the
   new builder, not historical scale conversion or proxy labels.
2. The notebook ends with pool creation (cell 105) and does not import the
   completed workbook for evaluation. Phase 1 adds a reproducible keyed join.
3. Earlier Phase 0/1 prose proposed leaving labels unapproved and preserving full
   ranking positions. The new owner decisions approve the existing reviewed
   workbook labels and restrict/re-rank within each job's judged pool. Historical
   reports remain historical; the new protocol supersedes those proposals.
4. Historical proxy utility and the final exported fairness rank use different
   ordering rules. Their metrics are not interchangeable.
5. Lexical matching explanations describe overlap, not verified attribution of
   transformer decisions. Historical group-share statistics are not qualified
   equal-opportunity or causal-discrimination findings.

## Claims that cannot be substantiated now

No claim is attributed to an unavailable paper. When papers are supplied, check
each relevant statement against these evidence limits:

- Labels are Gemini-generated and researcher-reviewed, not independent human
  ground truth, multiple-annotator judgments, or evidence of inter-annotator agreement.
- Exact original Gemini instructions/model settings are unavailable. The rubric
  is an approved operational interpretation, not a recovered original prompt.
- Matching uses a pretrained MiniLM bi-encoder; project-specific fine-tuning,
  learned reranking or cross-encoder experiments are not demonstrated.
- Higher similarity or proxy scores do not prove better relevance ranking.
- Balanced group membership does not establish all forms of fairness.
- The 197-pair pool does not support unqualified full-corpus recall/generalization.
- Dataset source, licensing and educational-category semantics remain unverified.

## Required later reconciliation

When documents become available, record version, section/page, claim, verified
code/result evidence and discrepancies. Compare completed scope with IPR-I later;
discuss actual scope conflicts rather than guessing institutional requirements.
Write or revise methodological and experimental claims to match the implemented
system and measured results. Paper edits belong to the later approved writing phase.

Status of document comparison: **Incomplete — Pending verification**, because the
documents are unavailable. Action: compare them when supplied, without delaying
development. No technical Phase 1 task is blocked by this deferred work. See
[PHASE_2_READINESS.md](PHASE_2_READINESS.md) for the evidence-based technical decision.
