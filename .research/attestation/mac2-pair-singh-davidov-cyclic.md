---
source_handle: mac2-pair-singh-davidov-cyclic
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2406.11584
provenance: source-direct
substrate_confidence: source-direct
---
# Singh and Davidov — Modeling cyclicality and intransitivity in paired comparisons data (arXiv:2406.11584v3, July 2026)

Sections read in extracted text: abstract, 1 Introduction (opening), Summary 4.1 of the simulations, 5 Illustrative example (English Premier League 2022-23) including Tables 3-4. Theory sections and supplement not read in detail. Preprint.

## Summary
Decomposes the preference profile into orthogonal transitive and cyclic components; represents the cyclic part by an overcomplete dictionary of elementary cycles (triads) so finding cyclic structure is sparse model selection (LASSO, forward tick-based selection FTBS, and a hybrid).

## Key passages
- Abstract: "identifying cyclic structure and the intransitivities it may induce becomes a sparse model selection problem"; guarantees are "large-sample".
- Summary 4.1: "although detecting intransitivity is possible even for small m, identifying the exact cyclic structure, i.e., support recovery, remains challenging unless m is large"; LASSO selects larger models; FTBS is more parsimonious but its exact selection probability "may be low when m is small".
- Sec 5: 20 English Premier League teams, 2022-23, 380 matches, outcome = difference in expected goals; each pair plays twice (m = 2). Lack-of-fit p-value for the merit-only model is below 10^-3; "m = 2, so identifying the minimal model is challenging"; LASSO shrinks all cyclic parameters to zero; FTBS selects three cyclic triads. Table 4: AIC 1118.56 (transitive) vs 1101.39 (FTBS), BIC 1197.37 vs 1192.02. These are in-sample criteria; no held-out prediction is reported in the section read.
