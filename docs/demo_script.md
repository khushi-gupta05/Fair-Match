# Demonstration and research-question rehearsal

## 8-minute walkthrough

1. **Scope (1 min):** research prototype, not hiring automation. Explain selectable original v1 versus corrected v3 up front; lexical remains default.
2. **Input/ranking (2 min):** create two temporary UTF-8 TXT demo resumes using these synthetic texts: “Python backend engineer with Flask APIs and SQL.” and “Chef preparing restaurant menus and kitchen meals.” Enter job “Python backend engineer required with Flask and SQL.” Start lexical mode, then semantic and Hybrid v3 if local weights are available. Inspect evidence, components and parsed text; do not promise a numerical score before running.
3. **Failure cases (1 min):** submit no files; submit a duplicate resume; try an empty TXT. Explain explicit validation instead of invented scores. Group auditing on two candidates should warn about insufficient population.
4. **Final research results (2 min):** open [comparison table](../results/final/phase8b2_v3_comparison/RESULTS.md). Show semantic→v3 gain and lexical remaining higher. Show [coverage](../results/final/phase8b2_v3_comparison/coverage.csv) and bulk-exclusion sensitivity; explain different pool denominators.
5. **Trade-offs/limits (2 min):** open [closure diagnostics](../results/final/phase8_closure/v3_fairness.csv). Equal counts are not equal selection rates. Explain proxy groups, AI labels, lexical explanations and unverified credentials.

## Questions to rehearse

- **Why not claim hybrid wins?** It beats semantic on this pool but not lexical; generalization and annotation validity are limited.
- **Why is recall pooled?** Only 285 of 960 pairs have approved judgments; other labels remain unknown.
- **Is this human ground truth?** No: 238 original AI-assisted provenance, 16 ChatGPT individually reviewed, 31 ChatGPT bulk-approved without confirmed individual review.
- **What does fairness mean here?** Descriptive allocation/selection/exposure across recorded school groups; legitimacy unverified, no demographic or causal claim.
- **What remains incomplete?** Independent annotation/explanation validation, experience/qualification evidence, production hardening. These are disclosed, not hidden as completed research contributions.

## Rehearsal status

Automated application smoke checks are recorded in the final checklist. A live audience/native-browser rehearsal is not claimed. Use synthetic text only and avoid displaying real personal information. No slide deck, video or archive was requested or created.
