---
source_handle: mac3-drift-pesaran-timmermann-window
fetched: 2026-12-21
source_url: https://rady.ucsd.edu/_files/faculty-research/timmermann/estimation-window.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Pesaran and Timmermann, Selection of Estimation Window in the Presence of Breaks (author's working-paper version "Revised July 2005, This version January 2006"; the published version is J. Econometrics 137(1):134-161, 2007)
---

# Attestation: Pesaran and Timmermann — estimation window under breaks

## Summary

Read from PDF text: abstract, sections 1 and 2 intro, section 3 outline, section 4 (Monte Carlo design and discussion of results), Table 2 (MSFE panels A-E), section 5 conclusion. Appendices A-B skimmed only. The working-paper version differs in date from the published version; numbers below are from this version. The paper shows, for a regression with a single break and strictly exogenous regressors, that using pre-break data can lower the mean squared forecast error (MSFE) by trading bias against variance, then proposes cross-validation to pick one window and pooling or weighting of forecasts from windows of different lengths when the break is unknown.

## Key passages

- Abstract: "it can be optimal to use pre-break data to estimate the parameters of the model used to compute out-of-sample forecasts." and "when both the time and size of the breaks are unknown the optimal choice of the observation window will be subject to further uncertainties that make exploiting the bias-variance trade-off difficult."
- Sec 1: the intuition (strictly exogenous regressors) is that "using the full historical data series ... will lead to forecast errors that are no longer unbiased, although they may have a lower variance. Provided that the break is not too large, pre-break data will be informative". The authors state that the theory rests on "a set of simplifying assumptions (such as strict exogeneity of the regressors) which are unlikely to hold empirically".
- Sec 1: cross-validation to pick a single window "may work well if the break is well-defined and large"; combining forecasts across windows "is likely to work better for relatively small breaks".
- Sec 4 design: bivariate VAR(1), 5,000 Monte Carlo draws; break at 25%, 50% or 75% of the sample; sample size from 100 to 200; MSFE reported relative to the full-sample (expanding window) forecast, so 1 equals the benchmark. Eight experiments (Table 1): no break; AR coefficient a11 from 0.9 to 0.7 (exp 2) or by -0.4 (exp 3); a12 from 1 to 1.5 (exp 4) or 2 (exp 5); both (exp 6); error scale from 1 to 4 (exp 7) or from 1 to 0.5 (exp 8).
- Sec 4 text: with no break the expanding window gives the lowest MSFE; "only the cross-validation approach and the pooling method that treat any break points as unknown generate efficiency losses of two or three percent." Table 2 panel A (unknown break date, columns cross-validation / weighted average / pooled): exp 1 (no break) 1.032 / 1.014 / 1.030; exp 2 0.739 / 0.744 / 0.736; exp 4 (small a12 break) 0.943 / 0.919 / 0.931; exp 7 (variance up) 1.030 / 1.020 / 1.034; exp 8 1.026 / 1.006 / 1.022. Panel A with known break date and post-break window only: exp 7 1.019, exp 1 not applicable.
- Sec 4 text: "When a break is large it becomes easier to detect and so using a pre-test to obtain an estimate of the time of the break leads to improved forecasting performance. Conversely, when a break is relatively small, it is better to treat the timing of the break as unknown and not attempt to estimate pre- and post-break parameters." Table 3 discussion: for the small a12 break (exp 4) with the break at 25 observations, the window that should be about 75 observations was estimated near 87 by the methods that estimate the break date; the average estimated break date was 16 against a true 25.
- Sec 5: "while little is lost by attempting to exploit the trade-off when the breaks only affect the error variances, the trade-off approach can improve on an approach that estimates the model parameters only on post-break data." Also "in practice, it is generally difficult to optimally exploit the bias-variance trade-off to determine the window size since the parameters characterizing the break points are imprecisely determined."
- Domain: macroeconomic-style regression; no game or sport data.
