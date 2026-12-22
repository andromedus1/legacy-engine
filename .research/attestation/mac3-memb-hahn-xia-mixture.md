---
source_handle: mac3-memb-hahn-xia-mixture
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1611.09408
provenance: source-direct
substrate_confidence: source-direct
title: A finite mixture model approach to regression under covariate misclassification (Hahn and Xia; arXiv 1611.09408v3, 26 Apr 2017)
---

# Attestation: Hahn and Xia — categorical covariate misclassification as a finite mixture regression

## Summary

Read from PDF text: abstract, introduction, model and identifiability (Sec 2), asymptotic efficiency (Sec 3, headline statements only), simulation sections 4.1-4.2 (text; results are in figures, no numeric bias tables), application sections 5.1-5.4. Supplement not read. A categorical covariate V is observed only as a misclassified version V*; misclassification is assumed independent of the response given V (nondifferential). The paper's own characterisation of the naive analysis is qualitative.

## Key passages

- Abstract (p1): "the mixture representation permits model parameters to be identified even when misclassification probabilities are unknown"; "Previous approaches to covariate misclassification use multiple surrogate covariates and/or validation data on the magnitude of errors." In the application, "a regression that does not adjust for misclassification yields a much smaller estimate" of the effect of self-reported cocaine use on a lung emphysema measure.
- Identifiability (Sec 2.2, via the fetched text): needs identifiable component densities (normal, gamma, Poisson cited), an irreducible mixture (here alpha1 not zero), a known sign of the effect or ordered categories, i.e. "the misclassification not be systematic".
- Simulations (Sec 4.1.1, 4.2.1): normal response with a three-level ordinal covariate (category probabilities 0.2, 0.3, 0.5; effect sizes alpha1 of 2, 4 and 10 per the fetched summary of the design) and Poisson response with a binary covariate (pi1 = 0.5, misclassification probability pairs (0.1, 0.125) and (0.125, 0.25)); sample sizes from 100 to 25,600. Text: "there is large bias in the naive estimates (which ignore misclassification). For the normal model, the variance can be dramatically over-estimated when misclassification is ignored." For the Poisson model the naive estimate shows "larger attenuation bias" at the larger misclassification pair.
- p13: "Knowing the reclassification matrix offers more benefit in the cases when the effect size is small. When the effect size is large (i.e., >= 2), there is very little efficiency loss, regardless of whether the reclassification probabilities are known or not."
- Limits (Sec 4.1.2, 4.2.2): with very heavy-tailed (Student t, 4 degrees of freedom) responses the estimator has "small biases and more variability"; for zero-inflated Poisson responses "the effect is over-estimated for the mixture models regardless whether the reclassification probabilities are known or not."
- Application (Sec 5.1-5.4): a multi-study HIV lung cohort of 904 participants with a CT scan; after exclusion, sample sizes 436 to 442 across six response variables; 263 report cocaine use. Result: for the relative area of emphysema below -910 HU "the estimated effect size ... is around 2.6" and the adjustment "results in a large impact on the estimated relative effect"; "For the other two response variables, PD15 and lung density, the adjustment does not result in a significant difference in the estimated effects." Sensitivity analysis (5.4): letting the reclassification probabilities depend on race, education and age gives a mild increase in the cocaine effect.
