# Final claims and evidence matrix

| Objective/claim | Evidence | Boundary |
|---|---|---|
| Semantic matching implemented | Cached predictions, Phase 6/7 offline checks | Historical model revision parity unverified |
| Partial-evidence hybrid implemented | v3 scores/tests and comparison report | No experience/qualification contribution on this dataset |
| Hybrid improves semantic ranking | Common-285 nDCG .824149 vs .696336 | Lexical .984616 remains higher; not universal superiority |
| Evidence-backed explanations | Lexical spans/components and Phase 4 review | Not Transformer attribution or independent human validation |
| Reproducible comparisons | [versioned evaluation](../results/final/phase8b2_v3_comparison/manifest.json) | Pool-relative, AI-assisted judgments, no standalone structured-only baseline |
| Group trade-offs measured | [v3 closure diagnostics](../results/final/phase8_closure/) | Recorded school groups, not demographic fairness |
| Transparent limitations | Reports and provenance amendment | Does not resolve source/license/group legitimacy |

Final v3 full-population mean absolute selection-rate gap @10: baseline .059447, equal .101846, proportional .017450. This is separate from pooled nDCG (.824149/.800998/.819883). Proportional reduces this disparity while lowering pooled utility; equal allocation increases this rate gap. No policy is asserted universally superior.

Descriptive paired job-bootstrap intervals use 12 jobs, 10,000 samples, seed 20261206. They quantify query variation, not annotation uncertainty or generalization; see [paired intervals](../results/final/phase8_closure/paired_uncertainty.csv). No independent human-ground-truth, verified credential, causal discrimination or deployed-v3 claim is supported.

Paper/IPR reconciliation remains pending unavailable documents and is not a technical blocker per owner instructions. No manuscript was written. If later claims differ from this matrix, revise the claims rather than retrospectively tuning results.
