---
source_handle: mac1-hyg-giacomini-white
fetched: 2026-12-20
source_url: https://econwpa.ub.uni-muenchen.de/econ-wp/em/papers/0308/0308001.pdf
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-giacomini-white

## Summary

Sections read: Abstract, Section 1, Section 2 (unconditional versus conditional approaches), Section 3 (test statistics, test functions, finite estimation window), start of Section 4 (Monte Carlo evidence). Text extracted with pypdf from the April 2003 working-paper version (the Econometrica 2006 version was not read, so details may differ).

Proposes tests of equal conditional predictive ability that evaluate the 'forecasting method' (model plus estimation procedure and window) rather than the model, valid under heterogeneity (non-stationarity) with a finite estimation window, and usable for nested and non-nested models. A user-chosen test function can focus power on conditions under which one method does better, supporting a two-step choice of which method to use next.

## Key passages

- **Abstract.** The framework is 'based on inference about conditional expectations of forecasts and forecast errors rather than the unconditional expectations'; it evaluates 'the forecasting method (the model and the parameter estimation procedure), rather than just the forecasting model'; 'valid under more general data assumptions (heterogeneity rather than stationarity)'.
- **Section 3.** 'The only requirement here is that m (the maximum estimation window size) must be finite.' A Wald-type statistic is built from a test function h_t, e.g. h_t = (1, loss difference), chosen by the researcher.
- **Test function remark.** 'The flexibility in the choice of test function is both' a strength and a risk: rejection depends on the chosen test function, so the researcher 'is left free to choose which test function is more relevant'.
- **Section 4 setup.** Monte Carlo uses 10,000 replications and a 10% nominal level with test function (1, loss difference); the size and power tables were not extracted in detail.
