---
source_handle: mac3-memb-angelopoulos-ppi
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2301.09633
provenance: source-direct
substrate_confidence: source-direct
title: Prediction-Powered Inference (Angelopoulos, Bates, Fannjiang, Jordan, Zrnic; arXiv 2301.09633v4, 9 Nov 2023)
---

# Attestation: Angelopoulos et al. — prediction-powered inference

## Summary

Read from the PDF text: abstract, introduction (pp1-3), the mean-estimation proposition, the i.i.d. set-up, and the appendix passages on when the method helps (G.1-G.3, partly). Experiments on proteomics, astronomy, genomics, remote sensing, census and ecology data were not read in detail and no interval-width numbers from them are recorded. Setting: a prediction rule f that is independent of the observed data, a small labelled sample (n) and a large unlabelled sample (N) drawn from the same distribution. The estimand is a population quantity (mean, quantile, regression coefficient) of the true outcome, with predictions standing in for missing true labels.

## Key passages

- Abstract (p1): "provably valid confidence intervals ... without making any assumptions on the machine-learning algorithm that supplies the predictions. Furthermore, more accurate predictions translate to smaller confidence intervals."
- Intro (p1): the "imputation approach" proceeds "as if they are gold-standard measurements ... the conclusions may be invalid because the predictions may have biases"; the "classical approach" uses only the gold-standard measurements: "statistically valid, but the smaller amount of data will limit the scope of possible discoveries."
- Method (p2): the "rectifier" is "a problem-specific measure of prediction error"; the gold-standard data give a confidence set for the rectifier; the interval is the imputed estimate corrected over that set.
- Assumptions (p3): "(X, Y) and (X~, Y~) are independently and identically distributed samples from a common distribution, P" with a prediction rule "independent of the observed data"; distribution shift and finite populations are handled separately (Sec 4.2, App B).
- Appendix G.1: "prediction-powered inference gives tighter confidence intervals when the predictions explain away some of the outcome variance"; for binary outcomes with symmetric prediction error eta, the model error must be below 25% at outcome rate 0.5 and below "about 9.5%" at outcome rate 0.1 for the method to give smaller intervals than the classical one; "prediction-powered inference should only be applied when N is (preferably substantially) larger than n, and when the model has a high enough predictive accuracy to explain away some of the outcome variance."
- Appendix G.2: in a deforestation example, replacing the gradient-boosted tree with a linear regression "degrades predictive performance enough that the classical baseline outperforms the prediction-powered approach"; the prediction-powered approach needs n = 40 labelled points to reject the same null where the classical approach needs n = 35. G.3: with only N = 1000 unlabelled points the power falls.
