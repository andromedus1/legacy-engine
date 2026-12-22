---
source_handle: mac3-bound-vdburg-cpd
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2003.06222
provenance: source-direct
substrate_confidence: source-direct
title: An Evaluation of Change Point Detection Algorithms (van den Burg, Williams; arXiv 2003.06222v3)
---

# Attestation: van den Burg and Williams — benchmark of change point detectors (full-text extension)

## Summary

Extends the earlier record msa-temporal-vandenburg-cpd (an abstract-level extract). Read now from the PDF text: abstract, Sections 1-6, Table 2, the annotation-agreement discussion; appendices (per-series tables, simulation of annotator agreement) read only where cited below.

## Key passages

- Abstract/Sec 4: the data set has "37 time series" of real data, each annotated by five humans (Sec 4.3: eight annotators in total; the full collection with five quality-control series is 42 series, mean length 327.7, minimum 15, maximum 991; annotators marked on average 7.4 unique change points per series). Series were chosen so that annotating "all points that they believe to be change points" is feasible.
- Sec 4.4: median one-versus-rest annotator agreement is about 0.8 on the covering metric and 0.9 on F1.
- Sec 5.1: 14 methods; a baseline "zero" that always returns no change points; two evaluation modes, "Default" (package default settings) and "Oracle" (best score over a grid search per series); the authors say the Oracle "is not necessarily a realistic measure of practical algorithm performance" because without ground truth a user cannot select the best setting. Evaluation margin of error M = 5 time steps for F1. BOCPD is scored by its MAP segmentation.
- Table 2, univariate (Default | Oracle; Cover, F1): zero 0.566, 0.645 | 0.566, 0.645; binseg 0.672, 0.698 | 0.774, 0.873; bocpd 0.594, 0.662 | 0.783, 0.886; amoc 0.668, 0.653 (Default); pelt 0.652, 0.674 | 0.772, 0.864; ecp 0.470, 0.560 | 0.693, 0.773; wbs 0.264, 0.365 | 0.366, 0.482; kcpa 0.069, 0.124 | 0.608, 0.686.
- Sec 5.2: "the zero method outperforms many of the other methods, especially in the Default experiment. This is in part due to the relatively small number of change points per series, but also suggests that many methods return a large number of false positives." And: "in our experiments no method performs significantly better than the zero method on the Default experiment, while this does not hold for the Oracle experiment."
- Sec 5.2: with oracle tuning, bocpd has the best average rank, "statistically significantly outperforms" 8 methods on F1 but differences from binseg, segneigh and rfpop (among others) are not significant (Sec 6).
- Series are standardised to zero mean and unit variance; the benchmark is univariate and multivariate real-valued series, not binomial counts or shares.

## Notes

One of the two sources in this attestation set that reports a no-change baseline; the series have a few change points each and lengths of tens to hundreds of points.
