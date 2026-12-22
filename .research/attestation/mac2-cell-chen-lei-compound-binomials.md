---
source_handle: mac2-cell-chen-lei-compound-binomials
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2512.25042
provenance: source-direct
substrate_confidence: source-direct
---
# Chen and Lei, Compound Estimation for Binomials (arXiv:2512.25042v1, 31 December 2025)

Sections read: abstract, 1 Introduction (1.1-1.2), 2 (setup, estimator class, cross-fitting, approximate SURE statement), 3.2-3.3 (inference for the shrinkage weights, data thinning), 4.4 (comparison with existing methods, Tables 1-2) and 5 opening. The proofs, the appendices and sections 3.1, 4.1-4.3 were not read. Authors' own method; the real-data comparison is not independent. Preprint, not peer reviewed as of the fetch.

## Summary
Estimating many binomial proportions with heterogeneous denominators, treating denominators and means as fixed (compound decision framework) and working with the exact binomial rather than a Gaussian approximation. The estimator is a linear combination of each unit's raw rate, the grand mean and an optional machine-learning prediction, with the two weights chosen by minimising an approximate Stein-type unbiased risk estimate; predictions are cross-fitted.

## Key passages
- Abstract and Section 1: for binomial measurements, unlike the Gaussian case, the prior distribution "is unidentified due to discreteness of binomial measurements"; with heterogeneous sample sizes "there is no simple joint conjugate prior for the sample size and mean parameter"; the Gaussian approximation "tends to be inaccurate when the sample sizes or the mean parameters are small".
- Section 1: three families of existing methods: treat binomials independently (raw average or covariate prediction); Bayes or empirical Bayes with a beta prior (workable when sample sizes are equal; unclear when they vary); Gaussian-approximation EB (Brown 2008; Xie et al. 2012).
- Section 2.3, equation (14) and Proposition 2.2 ("reporting consistency"): the estimator is lambda1 * (Y_i/n_i) + (1 - lambda1) * (pooled rate) + lambda2 * (centred ML prediction); the n-weighted average of the unit estimates equals the raw overall proportion exactly, "a property not shared by existing methods"; the authors note unit-level EB or ML fitted values "need not aggregate back to the raw overall proportion" and that this can be problematic where a reported overall rate must reconcile with unit-level estimates.
- Section 2.2: unbiased risk estimation for binomials works only for polynomial estimators of degree below n and "requires n >= 2 and binary measurements with n = 1 do not work".
- Section 2.4: K-fold cross-fitting: the prediction for a unit in fold k is computed without the observations of fold k, so a unit's own data do not enter its own prediction.
- Section 3.2: the shrinkage weights lambda have bootstrap-based confidence regions; the framing is that a decision maker would adopt the shrinkage estimator in place of the status-quo raw average "only if it has a sufficient efficiency gain", tested as H0: lambda = lambda0. Where the true lambda may be on the boundary, a constrained-inference procedure (Li 2024) is used.
- Section 3.3: data thinning splits each binomial count into independent training and holdout binomials sharing the same parameter via a hypergeometric draw, giving an unbiased holdout estimate of squared-error risk (Proposition 3.2) "where only aggregated binomial outcomes are available".
- Section 4.4, Table 1 (holdout MSE): innovation rates 2.8666e-5 for the binomial-shrinkage estimator vs 2.8941e-5 for SURE shrinkage to the grand mean and 3.4379e-5 for a nonparametric-prior method; employment-discrimination data (training denominators n_i1 = n_i2 = 3 per firm and group) 0.1204 vs 0.1260; education 0.0246 vs 0.0249. Nonparametric-prior methods were "not applicable" to the discrimination application because only a few distinct variance values exist at n = 3.
- Section 4.4, Table 2: for the Gaussian-approximation competitors the weighted average of unit estimates differs from the raw grand mean (for example 0.0124, 0.0108 and 0.0290 vs 0.0840 for the discrimination report; 0.2284-0.6032 vs 0.2620 for education); the proposed estimator is exact by construction.
