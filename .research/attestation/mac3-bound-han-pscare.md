---
source_handle: mac3-bound-han-pscare
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2408.13642
provenance: source-direct
substrate_confidence: source-direct
title: Change Point Detection in Pairwise Comparison Data with Covariates (Han, Lee; arXiv 2408.13642v1)
---

# Attestation: Han and Lee — PS-CARE, MDL and PELT for pairwise comparison change points

## Summary

Read from PDF text extraction: abstract, Sections 5 (simulations, Tables 1-2) and 6 (NBA, start). Sections 2-4 (model, MDL derivation, theory) read only in skim for the algorithm; proofs not read. Piecewise-stationary covariate-assisted ranking model; change-point number and positions selected by a minimum-description-length criterion optimised with PELT (Algorithm 1, with a minimum segment length L).

## Key passages

- Abstract: "Empirical evaluations reveal the method's promising performance in accurately locating change points across various simulated scenarios"; NBA application "yielded meaningful insights that aligned with significant historical events".
- Sec 5 design: complete comparison graph, T = (K+1)*Delta, true change points at i*Delta, follows Li et al. (2022) convention. Setting 1 (no covariates, d = 0): K = 3, n in {10, 15, 20, 30, 40, 50}, Delta in {400, 500, 650}, 100 replications; comparator DPLR (Li, Wang, Rinaldo).
- Table 1 (percent of replications with K-hat = K): n=10, Delta=400: MDL 98%, DPLR 85%; n=15, 400: 99% vs 87%; n=20, 400: 100% vs 80%; n=30, 500: 96% vs 69%; n=40, 500: 99% vs 90%; n=50, 650: 99% vs 93%. The standard errors of estimated locations are 0.8 to 1.6 (MDL) against 1.7 to 3.3 (DPLR). The authors' stated reason for DPLR's weaker count recovery: "the DPLR method requires precise choices of some tuning parameters that might be hard to obtain, especially when the sample size (Delta) is not large enough".
- Table 2 (with d = 5 covariates, n in {10..50}): MDL 96-98% correct count against DPLR 60-95%, with DPLR not given the covariates. One row as printed ("n=30, d=5, Delta=1100") reports mean estimated locations near 1300, 2600, 3900, which suggests the Delta column for that row is mis-typed (text lists Delta values {700, 800, 1100, 1300, 1300, 2000}); treat that row's Delta as unreliable.
- Sec 6: same NBA data as Li et al.; three team-level covariates (mean salary, mean 3-point percentage, mean rebounds); even-time matches train and odd-time matches test (opposite to Li et al.'s stated assignment); 9 change points, 10 periods; explained by NBA history in narrative form.
- No comparison against a no-change model or a fixed window is reported in the portions read.

## Notes

Simulations use segments of at least 400 comparisons with n at most 50 items under a global-strength (BTL) model.
