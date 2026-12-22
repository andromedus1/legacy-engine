---
source_handle: mac3-drift-li-adaptive-window-selection
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2603.01157
provenance: source-direct
substrate_confidence: search-summary
title: Li, Lyu, Wang, Adaptive Window Selection for Financial Risk Forecasting (arXiv 2603.01157v2, May 2026)
---

# Attestation: Li, Lyu, Wang — bootstrap-based adaptive window selection

## Summary

Read from PDF text: abstract and the introduction (about two pages). Method sections, simulations and the empirical study were not read. Included for its statement of the window trade-off and its list of window and down-weighting methods from the forecasting literature (cited through this source, not read directly).

## Key passages

- Abstract: the method (BAWS) "adaptively determines the window size in a sequential manner"; "A single-break analysis further shows that BAWS rejects overlong windows crossing sufficiently large breaks"; "Through simulation studies and an empirical analysis, we demonstrate that BAWS often improves upon the standard rolling window approach and the recently developed method of stability-based adaptive window selection, especially when there are structural changes".
- Intro: "a long window generally yields low-variance forecasts but incurs a high bias when structural breaks occur, while a short window reduces the bias but produces more volatile forecasts"; "forecast performance is highly sensitive to the choice of window size (Rossi and Inoue, 2012)"; common window choices in the cited literature are 250 or 500 days, or five or ten years.
- Intro, attributing to others: Pesaran and Timmermann (2007) propose cross-validation or combining forecasts from different windows; Clark and McCracken (2009) "consider combinations of recursive and rolling forecasts, deriving optimal time-varying combination weights under abrupt parameter changes"; Giraitis et al. (2013) "focus on selecting an optimal rate of downweighting older data"; Pesaran et al. (2013) "assigning optimal weights to past observations". The authors add that most of these are "developed for linear predictive regression and aim to minimize mean squared forecast error", so are "not directly applicable to risk forecasting".
- Domain: risk measures (value-at-risk, expected shortfall) of financial returns; no game or sport data.
