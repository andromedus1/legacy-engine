---
source_handle: mac1-obs-almalik-copas
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2007.15955
provenance: source-direct
substrate_confidence: source-direct
---
# Almalik, Zhan & van den Heuvel 2020 — Copas' method is sensitive to different mechanisms of publication bias (arXiv:2007.15955)

Read in full (13 pages: model, simulation design, Table 1, discussion).

## Summary
Simulation study (ground truth known) of the Copas selection-model correction for publication bias when the true selection mechanism differs from the one Copas assumed. Three mechanisms: Copas' own (publication depends on study standard error via a latent variable correlated with the residual), selection on statistical significance, and selection on the standardized effect size.

## Key passages
- Abstract: "Copas' method is not robust against other realistic mechanisms. This questions the usefulness of Copas' method, since publication bias mechanisms are typically unknown in practice."
- Copas model (s2.1): study published when Z_i = alpha + beta/S_i + delta_i > 0, with delta_i correlated (rho) with the study residual; "studies with smaller standard errors have a higher probability of being published"; likelihood is maximised for fixed (alpha, beta); sensitivity is studied "by studying a grid of different values for alpha and beta".
- Fit-check (s2.1): "Settings for alpha and beta for which selection bias is not rejected would fit best with the data", tested with an Egger-type likelihood-ratio test.
- Design (s2.3): m in {30, 50, 100} studies; true pooled effect theta = -0.5; about 70% of simulated studies published; heterogeneity levels tau^2 = 0, 5-1.4*sqrt(6) (about 1.57), 5; 1000 simulated meta-analyses per setting; mechanisms Copas (rho=0 and 0.9), significant effect, standardized effect.
- Table 1 (m=30, no heterogeneity): MSE/bias/coverage — Copas mechanism rho=0: 0.116 / 0.004 / 94.3%; significant-effect mechanism: 0.153 / -0.035 / 92.4%; standardized-effect mechanism: 0.339 / -0.455 / 68.1%.
- Table 1 (m=30, tau^2=5, rho01=0): Copas rho=0 bias -0.002, coverage 88.6%; Copas rho=0.9 bias -0.118, coverage 87.7%; significant effect bias -0.144, coverage 88.5%; standardized effect bias -1.031, coverage 48.0%.
- Results text (s3): "Copas' model seem to fail completely, in particular when heterogeneity is present. Copas' method does not correct the estimate enough, leading to very high biases and low coverage probabilities." With heterogeneity and correlation, bias "can reach a level of 20% of the pooled eﬀect size"; under significance-based selection "the relative bias can easily increase to approximately 30%".
- Discussion (s4): "Copas' method overestimates treatment effect (e.g., does not correct enough) in case of between-study heterogeneity, regardless of the selection model."
- Empirical context cited (s1): Copas' method compared with trim-and-fill on 157 meta-analyses gave "similar point estimates" but larger standard errors (attributed to Schwarzer et al. 2010).
