---
source_handle: mac2-cell-gelman-variance-priors
fetched: 2026-12-20
source_url: https://sites.stat.columbia.edu/gelman/research/published/taumain.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Gelman, Prior distributions for variance parameters in hierarchical models (Bayesian Analysis 1(3):515-533, 2006)

Sections read: abstract, 1 Introduction, 2 Concepts (2.1-2.4 opening), 5.1-5.2 (eight-schools and three-schools examples), 7 Recommendations. Sections 3, 4 and 6 (derivations, ANOVA application) skimmed only. The model is the two-level normal model, not binomial.

## Summary
In a fully Bayesian hierarchical model the between-group standard deviation (which sets how strongly groups are pooled) needs its own prior. The paper shows that apparently noninformative choices (inverse-gamma with tiny epsilon) materially change the amount of shrinkage, recommends a uniform prior on the standard deviation for moderate numbers of groups and a weakly informative half-t (for example half-Cauchy) when groups are few.

## Key passages
- Section 1: "the choice of 'noninformative' prior distribution can have a big effect on inferences, especially for problems where the number of groups J is small or the group-level variance sigma_alpha^2 is close to zero."
- Section 2.2: the uniform(0, A) prior yields a proper limiting posterior as A grows if J is at least 3; the inverse-gamma(epsilon, epsilon) "does not have any proper limiting posterior distribution. As a result, posterior inferences are sensitive to epsilon".
- Section 5.1 (eight schools, J = 8): with inverse-gamma(1,1) and inverse-gamma(0.001, 0.001) on the variance, "posterior inferences are strongly constrained by the prior distribution"; the posterior mean and median of sigma_alpha are lower and "shrinkage of the alpha_j's is greater" than under the uniform prior on sigma_alpha.
- Section 5.2 (first three schools only): the uniform prior gives "an extremely long right tail" with unreasonably high sigma_alpha, with the effect of "undershrinking the estimates"; a half-Cauchy with scale 25 works better.
- Section 7.1: recommends a uniform prior on sigma_alpha, expected to work "unless the number of groups J is low (below 5, say)"; for low J use a proper half-t; "the miscalibration is an unavoidable consequence of the asymmetry in the parameter space"; does not recommend inverse-gamma(epsilon, epsilon) because when sigma_alpha is estimated near zero "the resulting inferences will be sensitive to epsilon"; this is where "classical and Bayesian inferences for hierarchical models will differ the most".
- Section 7.2: the reasoning is expected to apply to hierarchical generalised linear models; with regression predictors "more than J = 3 groups may be necessary".
