---
source_handle: mac3-grain-fan-care
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2212.09961
provenance: source-direct
substrate_confidence: source-direct
title: Uncertainty Quantification of MLE for Entity Ranking with Covariates (Fan, Hou, Yu; arXiv 2212.09961v2, Mar 2024)
---

# Attestation: Fan, Hou, Yu — Bradley-Terry-Luce scores as intercept plus covariate term (CARE)

## Summary

Text extracted from the PDF; read: abstract, introduction, model formulation, and section 5.3 (comparison with the model without covariates). Proofs not read. Items' latent scores are modelled as alpha_i plus a linear function of d covariates, estimated by maximum likelihood on a sparse comparison graph.

## Key passages

- Abstract: extends the Bradley-Terry-Luce model "by incorporating the covariate information"; derives "the statistical rates for the MLE under a sparse comparison graph".
- Introduction: the Bradley-Terry-Luce scores "are fixed and do not explicitly use their attributes"; examples: university rankings, NBA team attributes.
- Sec 5.3, Table 1: share of the score explained by covariates (1 - ||alpha||^2 / ||alpha + X beta||^2) between 0.370 and 0.531 across six (comparison probability p, comparisons per pair L) settings, 200 repetitions, synthetic data.
- Sec 5.3, Table 2: out-of-sample sum of squared probability errors, synthetic data generated from the covariate model, new items with new covariates z_i: with covariates 0.970 (p,L = 1,50), 3.909 (0.5,25), 8.975 (0.222,25), 15.537 (0.625,5), 24.874 (0.4,5), 36.487 (0.278,5); without covariates (item score estimated by plain Bradley-Terry-Luce) 110.325, 113.453, 118.796, 125.149, 134.796, 146.286. The without-covariates prediction uses each item's own estimated score.
- Sec 5.3 sensitivity: a nonlinear term g(w) added with scale c = 20 and c = 100 to test misspecification of the linear covariate form (tables 3-4 not read).
- Sec 5.4: real data is mutual-fund holdings, used for illustration of inference, not for a prediction comparison against the model without covariates.
