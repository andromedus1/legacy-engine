---
source_handle: mac1-choice-deng-postselection
fetched: 2026-12-20
source_url: https://microsoft.com/en-us/research/uploads/prod/2021/06/PostSelectionKDD2021.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Deng, Li, Lu, Ramamurthy, On Post-selection Inference in A/B Testing (KDD 2021)

Sections read: abstract, 1 Introduction (opening), 2.3 Empirical Bayes, 5 simulation cases 1 and 2 with Table 1. Other sections skimmed or not read.

## Summary
Examines point estimation and confidence intervals for A/B-test effects after selecting statistically significant results. Proposes a regression-with-experiment-splitting method and an empirical-Bayes method (with a cold-start Bayes-factor bound) and compares them with other adjustments in simulation and on real experiments.

## Key passages
- Abstract: taking significant A/B results "by face value" is post-selection inference that "may negatively affect both point estimation and uncertainty quantification."
- 2.3: "Bayesian methods are known to be immune to post-selection bias, by conditioning on the observations"; with a normal prior the posterior mean is tau^2/(sigma^2/N + tau^2) times the observed effect; "The salient challenge of Bayesian methods is the specification of prior", alleviated by estimating the prior from past experiments (empirical Bayes) with the difficulty of finding a prior family covering many cases.
- Case 1 (Gaussian true effects, SNR 0.1): among the 6.5% of experiments with p < 0.01, the unadjusted estimate has RMSE 2.17 and 70.6% coverage for nominal 95%; with the known prior RMSE 0.68 and coverage 94.5%; a conditional-MLE interval had 100% coverage with variance ratio of 5 to 6 (much wider).
- Case 2 (half zero effects, half heavy-tailed t with 3 d.f.): Gaussian-prior empirical Bayes and conditional MLE showed "mediocre performance"; some regression and nonparametric methods "struggled even with 1000 training data" and were not much better than unadjusted.
