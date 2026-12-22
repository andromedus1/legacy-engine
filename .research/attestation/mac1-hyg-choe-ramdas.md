---
source_handle: mac1-hyg-choe-ramdas
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2110.00115
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-choe-ramdas

## Summary

Sections read: Abstract, Section 1 (introduction, Figure 1), Section 3-4 (preliminaries, game-theoretic setup, strong versus weak null, Table 2 comparing methods), Section 5.2 (MLB forecasters FiveThirtyEight and Vegas 2010-2019, Table 4), Section 6 (extensions: lag h, bounded scores, descriptive versus predictive claims). Text extracted with pypdf (Choe and Ramdas, Operations Research, v6 November 2023). Appendices and the weather post-processing application not read in full.

Gives confidence sequences and e-processes for the time-varying average difference in proper scores between two sequential forecasters, valid at arbitrary data-dependent stopping times with no distributional assumptions on forecasts or outcomes (no stationarity or independence), for bounded scores. Tests a weak null (one forecaster is not better on average). Applies to 25,165 MLB games.

## Key passages

- **Abstract.** 'Our methods do not make distributional assumptions on the forecasts or outcomes; our main theorems apply to any bounded scores'; confidence sequences 'can be continuously monitored and are valid at arbitrary data-dependent stopping times'.
- **Section 4.1.** The framework 'places no distributional assumptions on the time-varying dynamics ... such as stationarity, Markovian or other conditional independence assumptions'; it is prequential and allows forecasters with different side information.
- **Table 2.** Among methods for comparing probability forecasts for binary outcomes, Diebold-Mariano (1995) and Giacomini-White (2006) are not anytime-valid or non-asymptotic; Henzi-Ziegel (2022) and the Choe-Ramdas method 'are the only [ones] that are anytime-valid, nonasymptotic, and distribution-free'; of those two, only the Choe-Ramdas method is marked as testing the weak null and as giving a confidence interval (the Henzi-Ziegel row is marked neither).
- **Section 5.2.** MLB 2010-2019, T = 25,165 games, forecasters 538, vegas (closing odds), a constant 0.5, a seasonally adjusted Laplace baseline, and a K29 baseline. Vegas outperformed 538 'marginally': 95% confidence sequence for the Brier differential (-0.00265, -0.00062), e-value 2979.0 against the null that vegas is not better. All three simple baselines were beaten by vegas with e-values above 10^4.
- **Section 6.** 'there is a distinction between saying that one has done better than the other and that one is going to be better than the other in the future — the former is descriptive, while the latter is predictive'; extrapolation needs further assumptions. For lag h > 1 'Constructing a more powerful e-process and also a CS for the lagged weak null remains a challenging problem.' Even under assumptions of the Diebold-Mariano type, 'anytime-valid approaches avoid the p-hacking problem that the classical methods are susceptible to'.
