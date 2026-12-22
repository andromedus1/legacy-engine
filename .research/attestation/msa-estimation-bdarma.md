---
source_handle: msa-estimation-bdarma
fetched: 2026-12-19
source_url: https://arxiv.org/html/2303.17478v2
provenance: source-direct
substrate_confidence: search-summary
---
# Bayesian Dirichlet ARMA (B-DARMA) for compositional time series (arXiv 2303.17478)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Each day's composition is Dirichlet with time-varying mean mu_t and scale phi_t; mean linked via additive log-ratio to a VARMA predictor on past compositions/covariates (Sec. 2.1-2.2). Bayesian inference via Stan HMC; 95% credible intervals; normal and horseshoe priors (Sec. 2.3-2.4). Simulation: B-DARMA RMSE ~40% below tVARMA when DARMA is true model; tVARMA best by ~2% when it is true model; B-DARMA better coverage (Sec. 3.1). Airbnb fee data, five years daily: Normal Full lowest test FRMSE 0.0796; sparser models worse; tVAR(1) worst (0.0983) (Sec. 4.2, Table 3).
## Limitations (Sec. 5)
Cannot handle exact zeros; static coefficients; single market; HMC heavier compute; gains mixed depending on true data-generating process.
