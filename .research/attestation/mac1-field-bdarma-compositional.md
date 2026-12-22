---
source_handle: mac1-field-bdarma-compositional
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2303.17478
provenance: source-direct
substrate_confidence: source-direct
---
# Katz, Brusch, Weiss — A Bayesian Dirichlet Auto-Regressive Moving Average Model for Forecasting Lead Times (arXiv:2303.17478v3)

Read: abstract, introduction, results discussion of the Airbnb comparison (PDF pp.15-17), conclusion (p.18), simulation-study table and Airbnb forecast tables (pp.24-25), supplementary table captions. Model-specification sections (pp.3-12) were skimmed only, not read line by line.

## Summary
A Bayesian model for compositional time series: each day's composition is Dirichlet-distributed, its mean follows a vector ARMA process on the additive-log-ratio scale with covariates (seasonality Fourier terms), motivated by five years of daily Airbnb fee data allocated to 12 monthly lead-time intervals. Compared in simulation and on the Airbnb data against frequentist Dirichlet AR (DAR) and transformed-VAR (tVAR) models and subsetted B-DAR variants.

## Key passages
- Abstract: "Each day's compositional data is modeled as Dirichlet distributed, given the mean and a scale parameter. The mean is modeled using a Vector Auto-Regressive Moving Average process, which depends on previous compositional data, previous compositional parameters, and daily covariates."
- Data: "five years of daily fees data from Airbnb ... 12 consecutive monthly intervals" (abstract and introduction). The primary data set "is not publicly available due to confidentiality constraints".
- Comparators in the application are model-class alternatives only (Normal Full, Horseshoe Full, Nearest-Neighbor, Diagonal B-DARMA; frequentist DAR(1) and tVAR(1)); Table of forecast RMSE in the Airbnb analysis gives totals 0.0796 (Normal Full), 0.0800 (Horseshoe Full), 0.0821 (Nearest-Neighbor), 0.0841 (Diagonal), 0.0801 (DAR(1)), 0.0983 (tVAR(1)). No naive, last-value or moving-average composition forecast appears in the comparison tables read.
- Results text (p.16): "The DAR(1) does perform better than the subsetted B-DAR(1) models with a total FRMSE roughly 2.5% smaller than the Normal Nearest-Neighbor model"; "The tVAR(1) performs significantly worse than all the DAR models".
- Conclusion (p.18): the model "effectively models the fee lead time behavior at Airbnb, outperforming the DAR and tVAR with the same covariates".
- Stated limitation (p.19): "the model's inability to handle 0's would need to be addressed for data sets with exact zeroes"; also "the elements of theta are static and thus the seasonality is constant over time, which may not be appropriate for other data sets."
- Simulation studies (Table 1, p.24): B-DARMA beats DARMA and tVARMA when the data generating model is DARMA(1,1) (forecast RMSE for y1 0.1054 vs 0.1091 and 0.1063) and is comparable when tVARMA generates the data.
- Code availability: "the Stan code for the Bayesian Dirichlet Auto-Regressive Moving Average (B-DARMA) model is available for public access" on a public repository; the primary data set is not.
