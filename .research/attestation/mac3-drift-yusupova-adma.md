---
source_handle: mac3-drift-yusupova-adma
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1912.04661
provenance: source-direct
substrate_confidence: source-direct
title: Yusupova, Pavlidis, Pavlidis, Adaptive Dynamic Model Averaging with an Application to House Price Forecasting (arXiv 1912.04661v1, Dec 2019)
---

# Attestation: Yusupova et al. — dynamic model averaging with forgetting

## Summary

Read from PDF text: abstract, introduction, the comparison set-up and results text of section 4.2 and Tables 4 to 6 (Tables 5 and 6 read in full); the method sections and the predictor analysis were not read. Describes dynamic model averaging (DMA) of Raftery, Karny and Ettler (2010), which pools forecasts of many dynamic linear models with model weights that vary over time through two forgetting factors, and proposes an adaptive variant (ADMA) that tunes each model's forgetting factor. The original DMA paper was not readable here, so DMA is described through this source.

## Key passages

- Abstract: "The performance of DMA critically depends on the appropriate choice of two forgetting factors. The first of these controls the speed of adaptation of the coefficient vector of each DLM, while the second enables time variation in the model averaging stage."
- Intro: "DMA creates a Dynamic Linear Model (DLM) for every possible subset of predictors and combines the forecasts of these models using weights that adapt over time (Raftery et al., 2010)."
- Sec 4.2 set-up: quarterly UK house prices, 13 regional markets, out-of-sample 1995:Q1 to 2017:Q4; comparators eDMA, DMA with forgetting 0.99 and 0.95, a single DLM with forgetting 0.99, Bayesian model averaging (BMA) and an AR(1) benchmark; accuracy by mean squared forecast error (MSFE) ratios with the Clark and West (2007) test.
- Sec 4.2 results: ADMA "is the only method that achieves a statistically significant improvement over the benchmark in all regional markets", mean MSFE 15 percent lower than AR(1); DMA with fixed forgetting "outperforms the AR(1) benchmark in the majority of cases but its performance depends critically on the choice of lambda and alpha, and no choice appears to be uniformly better". "BMA achieves a lower MSFE than ADMA in four markets but in all cases the difference is very small, and only once it is found to be statistically significant." Table 6 shows eDMA, with ratios below one against ADMA, ahead in some regions (for example Scotland 0.96, South West 0.98 for eDMA).
- Sec 4.2: the single DLM with forgetting 0.99 and all predictors "is uniformly worse than that of ADMA, and ... outperforms the benchmark only in six regional markets", attributed to overfitting from many predictors.
- Domain: macro/housing forecasting with regressors; the authors are the proposers of ADMA.
