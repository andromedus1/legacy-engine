---
source_handle: mac3-drift-hannikainen-window-recent-break
fetched: 2026-12-21
source_url: https://mpra.ub.uni-muenchen.de/75004/1/MPRA_paper_75004.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Hännikäinen, Selection of an estimation window in the presence of data revisions and recent structural breaks (Tampere Economic Working Papers 92, Nov 2016)
---

# Attestation: Hännikäinen — window selection after a recent break

## Summary

Read from PDF text: abstract, introduction, section 4 Monte Carlo design and discussion of results, section 6 conclusions; empirical sections (GDP and inflation) read only through the introduction's summary and the conclusion. A working paper (not a journal version as fetched). It compares expanding window, rolling windows, an exponentially weighted moving average scheme (EWMAS), and an average-window method (Pesaran and Pick 2011; Pesaran and Timmermann 2007) when forecasting shortly after one recent break in an autoregressive model, with and without data revisions.

## Key passages

- Abstract: "the expanding window estimator often yields the most accurate forecasts after a recent break. It performs well regardless of whether the revisions are news or noise".
- Intro: breaks are "observed with a long lag"; "the post-break window strategy would not be useful" because parameters "are estimated with adequate accuracy only if the number of observations is at least two to three times the number of parameters"; the post-break window "is applicable only when the (last) break has occurred sufficiently long ago".
- Sec 4 design: single break at the forecast origin T1 = T; one-step forecasts for the next ten periods; sample sizes T = 50, 100, 150; 10,000 replications; parameters calibrated on US output and inflation data; nine experiments (no break; AR parameter changes of 0.25 or 0.5 in either direction; error SD from 1.5 to 4.5 or to 0.5; intercept changes). Footnote 6 states the design differs from Pesaran and Timmermann (2007), where the break is 25%, 50% or 75% into the sample, in that this design measures "average performance after the break" for forecasts 1 to 10 steps from the break.
- Sec 4 results: the expanding window "produces the most accurate forecasts in 52 of the 108 dependent variable/experiment/vintage approach/sample size combinations"; it does well when parameters are constant or only the variance changes; "The expanding window estimator performs poorly only when the autoregressive parameter is subject to large changes (experiments 4 and 5)". EWMAS beats the expanding window in experiment 4 (AR parameter up substantially) by 0.6 to 8 percent.
- Sec 6: "rolling windows perform the worst of all the methods. They never produce the most accurate forecasts in any of the cases considered here." and "the error component dominates the bias component in the composition of RMSFE values when the forecasts are made shortly after a break". Intro (empirical result): after the early-1980s inflation break, "the alternative methods produce 7.5-52.9 percent larger forecast errors than the expanding window estimator".
- Limits stated: a single, recent break only; macro series (US GDP growth, inflation); multiple breaks left to future research. The conclusion is explicitly "at least for macroeconomic time series".
