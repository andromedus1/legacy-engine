---
source_handle: msa-estimation-sae-pfeffermann
fetched: 2026-12-19
source_url: https://ar5iv.arxiv.org/html/1302.4907
provenance: source-direct
substrate_confidence: search-summary
---
# Pfeffermann (2013) New important developments in small area estimation, Statistical Science

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary (first ~100k chars of review read via extract)
Small-area estimation (SAE) gives estimates and error measures for areas with small or no samples. Design-based direct estimators are model-free but high-variance at small n; synthetic estimators have small variance but are generally biased. Area-level (Fay-Herriot) model: direct estimate = true value + sampling error, true value = x'beta + area effect; needs direct estimates, known design variances, area covariates; shrinkage factor gamma_i = sigma_u^2/(sigma_u^2 + sigma_Di^2). Unit-level nested-error model needs microdata and population covariate means. BLUP is shrinkage combination of direct and regression-synthetic prediction; nonsampled areas predicted by regression part alone. EBLUP plugs in estimated variances; hierarchical Bayes gives credible intervals via posterior; mixed logistic models for binary outcomes.
## Uncertainty
Prediction-MSE estimators (Prasad-Rao 1990; Datta-Lahiri 2000); ignoring hyperparameter estimation understates MSE; jackknife/bootstrap for GLMMs; naive intervals have O(1/m) coverage error, bootstrap calibration improves.
## Caveats
Even sophisticated models cannot compensate for small samples or weak covariates; robustness to misspecification a major concern; ignoring covariate measurement error understates MSE (Ybarra & Lohr 2008).
