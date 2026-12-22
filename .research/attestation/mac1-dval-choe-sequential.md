---
source_handle: mac1-dval-choe-sequential
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2110.00115
provenance: source-direct
substrate_confidence: source-direct
title: Comparing Sequential Forecasters (Choe & Ramdas, Operations Research; arXiv v6)
---

# Attestation: Comparing Sequential Forecasters (Choe & Ramdas, Operations Research; arXiv v6)

## Summary

Read the abstract, introduction, the simulation section, the MLB comparison section 5.2 with Table 4, and the discussion on descriptive versus predictive claims (extracted from the PDF). Builds confidence sequences and e-processes for the time-varying average difference in a proper score between two forecasters on a stream of events; valid at any data-dependent stopping time, with no assumptions on how forecasts or outcomes are generated. Real data: 25,165 MLB games 2010-2019 (FiveThirtyEight, closing betting odds, three baselines) and a 7-game 2019 World Series illustration; weather postprocessing. The authors state the conclusions are descriptive of past performance and do not extrapolate to future performance without further assumptions.

## Key passages

- Abstract: 'we employ confidence sequences (CS), which are sequences of confidence intervals that can be continuously monitored and are valid at arbitrary data-dependent stopping times (anytime-valid) ... Our methods do not make distributional assumptions on the forecasts or outcomes'.
- Introduction, Table 1: seven probability forecasters for the seven games of the 2019 World Series, including two imaginary fans; the paper asks 'how much of that difference can be attributed to chance or luck?'
- Section 5.2: over T = 25,165 games the 95% empirical-Bernstein confidence sequence for the Brier-score difference between the closing betting odds and FiveThirtyEight is (-0.00265, -0.00062) in favour of the betting odds; 'the vegas forecaster (marginally) outperformed the 538 forecaster'.
- Section 5.2, Table 4: against the betting-odds forecaster, laplace, k29 and constant baselines have Brier-difference intervals entirely below zero, e.g. constant (-0.01115, -0.00713); e-values above 10^4.
- Section 5.1: the fixed-time confidence interval 'is only valid at a fixed time t and not uniformly over time, despite its tighter width, and this is illustrated by its large cumulative miscoverage rate'.
- Section 5.1: variance-adaptive CS widths 'decrease as more outcomes are observed'; Brier, spherical, zero-one and truncated log scores are all handled.
- Section 6: 'there is a distinction between saying that one has done better than the other and that one is going to be better than the other in the future — the former is descriptive, while the latter is predictive. All our methods provide evidence and uncertainty related to the former statement.'
- Section 6: the methods avoid the p-hacking problem that classical methods such as the Diebold-Mariano test are susceptible to.
