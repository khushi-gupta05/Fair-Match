# Annotation protocol amendment v2 — 7 December 2026

Authority: explicit project-owner instruction permitting disclosed AI-generated, bulk-approved judgments. This amendment permits inclusion, not a claim of annotation accuracy or independent human ground truth. The original [protocol](annotation_protocol.md) and frozen 238-pair pool remain unchanged.

## Scope and provenance

- Existing 238 judgments: preserve original labels and provenance verbatim.
- Additional 16: ChatGPT-generated, individually reviewed and approved by the project owner.
- Additional 31: ChatGPT-generated, bulk-approved by the project owner, without confirmed individual review.

The 0–3 rubric, binary threshold >=2, graded gain, unknown-label handling and ranking methodology are unchanged. Proposed scores, final scores, review records and source hashes remain traceable. The legacy field name `human_relevance` does not establish human authorship. No labels are inferred for other pairs.

Rationale: enable a disclosed exploratory evaluation covering new fixed-v3 ranking selections while preserving provenance differences and prior research artifacts. Approval is an administrative inclusion decision, not a substitute for individual review or demonstrated validity.

Limitations: AI error and lexical-cue preference, anchoring on proposed labels, uneven review intensity, positive-label imbalance, model-selected pooling and visible educational information can bias evaluation. Original generation prompts/version details are not fully verified; no independent inter-rater reliability is established. Do not claim demographic fairness or general superiority from this pool.

## Planned bulk-approval sensitivity analysis — NOT EXECUTED

Freeze configurations before analysis. Compare the full 285-pair pool with the 254-pair individually reviewed/previously approved subset excluding exactly the 31 bulk-only records. For each universe, restrict every compared method to the same job-specific judged set, rerank consistently, recompute pool-relative denominators/IDCG, and report eligible job counts and top-K coverage. Differences combine label inclusion and candidate-universe changes and are not a causal estimate of bulk-approval bias. Never assign excluded/unjudged candidates zero relevance or silently compress ranks while claiming full-population evaluation.

Also report where the 31 occur in saved full rankings and what fraction of each top-K would lose judgments. Withheld full-ranking metrics remain unavailable where judgments are missing. A stronger future check is independent, blinded review of those same 31 with paired label-change analysis on a fixed 285-pair universe; that review must be obtained, not simulated as truth. Existing 238 labels are AI-assisted too, so the 254 subset is not independent human ground truth. No tuning or selection of weights using sensitivity outcomes.

This turn authorizes dataset validation/freezing only. Comparative experiments, paper writing and Phase 9 remain unstarted.
