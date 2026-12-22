---
source_handle: msa-temporal-hobbs-commensurate
fetched: 2026-12-19
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3134568
provenance: source-direct
substrate_confidence: search-summary
---
# Hobbs, Carlin, Mandrekar, Sargent — Hierarchical Commensurate and Power Prior Models for Adaptive Incorporation of Historical Information in Clinical Trials, Biometrics 67(3):1047-1056 (2011).

## Summary (paraphrase)
Tool-processed extract of PMC page. Power prior: historical likelihood raised to power a0 in [0,1] and renormalised; a0=0 no borrowing, a0=1 full pooling. Commensurate prior: current parameter's prior centred on the historical parameter with precision tau measuring commensurability; small tau little borrowing, large tau near pooling. Commensurate power prior combines them so tau informs a0. Authors state that under prior-data conflict standard borrowing can inflate Type I error; full borrowing had Type I error approaching about 0.8 at n=60 under 95% credible intervals; adaptive methods held 0.05 only when true means matched the null; a calibrated variant held 0.05 at some power cost. Assumptions: Gaussian outcomes, single historical study (cross-study variability not reliably estimable), confounding/population differences can bias borrowing.

## Key passages / anchors
Passages: type I error approaching ~0.8 at n=60 under full borrowing; commensurate methods shrink toward no-borrowing when data conflict.
