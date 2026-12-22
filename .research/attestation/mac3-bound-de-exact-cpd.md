---
source_handle: mac3-bound-de-exact-cpd
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2008.09083
provenance: source-direct
substrate_confidence: source-direct
title: Exact Tests for Offline Changepoint Detection in Multichannel Binary and Count Data with Application to Networks (De, Mukherjee; arXiv 2008.09083)
---

# Attestation: De and Mukherjee — exact tests, small samples, many channels

## Summary

Read from PDF text: abstract, introduction, Sec 4.1-4.2 (power comparisons), the appendix description of Tables 1-8 and its narrative observations. Tables of numbers (power values) not transcribed; only the authors' stated findings are recorded. Offline detection of a single change point per series in Bernoulli and Poisson series, comparing exact CUSUM, likelihood-ratio and combined (minP) conditional tests against Brownian-bridge asymptotic tests, and a multichannel version that controls the false discovery rate.

## Key passages

- Abstract: exact tests "are much more powerful in situations where normal approximations driving asymptotic tests are not trustworthy: (i) small sample settings; (ii) sparse parametric settings; (iii) time-series with changepoint near the boundary."
- Sec 4.1: Bernoulli: exact conditional tests perform well in sparse and dense cases and outperform the changepoint-package cpt.mean (binary segmentation, CUSUM) test; asymptotic tests (especially the "BB1" variant) have reasonable power if T is large and the change is near the middle, but if the change is near a boundary the exact minP and LR tests are significantly better. Poisson: exact tests work "even when the sample size is as small as T = 10"; at T = 50 the asymptotic tests become comparable.
- Sec 4.2: global testing used permutation tests with 1000 permutations; "local" testing runs an exact test per channel and applies Benjamini-Hochberg (or adaptive variants); local tests are "significantly more powerful than the global tests in the rare signal regime where n_cp is small or moderate"; with large n_cp global and local have comparable power. Appendix A.1 point 2: under a sparse-signal setting with the change near the boundary (T = 200, tau = 175), global tests "fail miserably" to detect a global change while local tests detect it with high probability for n_cp of 10 to 40 channels changed (m = 200 or 1000 channels).
- Appendix: 1000 Monte Carlo samples per cell; FDR level 0.1; true positive rate defined as E[TP]/max(1, n_cp). Appendix A.2: with multiple change points per series (Tables 4 and 8) local and global tests lose power.
- Channels are independent in the simulations.

## Notes

Single change per series is the main design; the problem of many change points is only touched in Tables 4 and 8.
