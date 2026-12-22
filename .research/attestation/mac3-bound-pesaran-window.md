---
source_handle: mac3-bound-pesaran-window
fetched: 2026-12-21
source_url: https://rady.ucsd.edu/_files/faculty-research/timmermann/estimation-window.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Selection of Estimation Window in the Presence of Breaks (Pesaran, Timmermann; working paper version of January 2006)
---

# Attestation: Pesaran and Timmermann — estimation window under breaks (full-text extension)

## Summary

Extends msa-temporal-pesaran-window (search-summary only). Read now from the author-hosted working paper PDF: abstract, Sections 1 and 4-5 text, Table 1 (design). The numeric MSFE tables (Tables 2-5) were not transcribed; only the authors' stated conclusions and set-up are recorded. This is the January 2006 working paper version, not the published journal text.

## Key passages

- Sec 1: the standard solution is "to use only observations over the post-break period"; the paper shows this "need not be optimal" for out-of-sample mean squared forecast error (MSFE): using pre-break data gives forecast errors that are "no longer unbiased, although they may have a lower variance. Provided that the break is not too large, pre-break data will be informative for forecasting outcomes even after the break." Theory assumes strictly exogenous regressors; otherwise gains shown by Monte Carlo.
- Sec 1: "the overall outcome crucially depends on how well the location of the break point is estimated". Proposed methods: cross-validation to pick a window start ("may work well if the break is well-defined and large") and forecast combination across windows ("likely to work better for relatively small breaks"), with equal or inverse-loss weights, with or without break-date estimates.
- Sec 4 design: bivariate VAR(1); 16 experiments (Table 1): 1 no break; 2-3 small and large break in AR dynamics (a11 shifts by -0.2, -0.4 from 0.9); 4-5 small and large break in marginal coefficient (shift 0.5, 1); 6 combined; 7-8 variance up (sigma 1 to 4) or down (to 0.5); 9-16 two breaks at one third and two thirds of the sample; 5,000 Monte Carlo replications; sample size 100 and a larger 200.
- Sec 4 conclusions (quoted): "which method is best depends on the setup of the simulation experiment"; with a break in the conditional mean "an approach that pre-tests for a break and uses a set of inverse-MSE weights ... performs distinctly worse than the other approaches"; "an approach that pre-tests for a break and only uses post-break data generally performs well as does the cross-validation and pooling approaches that treat the size of the break as unknown"; the explicit bias-variance "trade-off approach ... generally leads to slightly higher out-of-sample MSFE values compared to a simple post-break approach that ignores pre-break data", because "it is generally difficult to determine precisely the date of the break" and the break size estimates are error-prone; for breaks in variance only, the trade-off approach does improve on post-break. With no break, the expanding window is best and the cross-validation and pooling methods that treat break dates as unknown lose "two or three percent".
- Sec 4 multiple breaks: in the experiments with two breaks the best method at sample size 100 is the cross-validation or pooled method with unknown break date (experiments 9-12); for breaks in the marginal coefficient (13-14) post-break is best, followed closely by trade-off and cross-validation. Average estimated second break date was 62 against a true 66 at T = 100, and 131 against 132 at T = 200.
- Sec 5: "it can be difficult to precisely estimate the timing of one or multiple breaks, particularly when these are small and/or occur close to the boundaries of the data sample."

## Notes

Regression forecasting of a continuous outcome; not binomial win rates, no sparse design.
