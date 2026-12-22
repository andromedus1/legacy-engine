---
source_handle: mac2-cell-morris-lysy-shrinkage
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1203.5610
provenance: source-direct
substrate_confidence: source-direct
---
# Morris and Lysy, Shrinkage Estimation in Multilevel Normal Models (Statistical Science 27(1):115-134, 2012; arXiv:1203.5610)

Sections read: the sections on model levels and exchangeability (3.2), construction at Level-III with Stein's harmonic prior and its interval coverage (3.3, 3.3.1), the ADM approximation (3.3.2) and the passage on component-wise coverage with unequal variances. The opening review of Stein estimation (sections 1-2), the equal-variance derivations and the discussion of multilevel regression were skimmed or not read. Normal-means models only.

## Summary
A review of shrinkage in two-level normal models by an originator of parametric empirical-Bayes intervals. Distinguishes Model-I evaluation (fixed means) from Model-II evaluation (averaging over exchangeable random effects), compares maximum-likelihood, Stein-harmonic-prior (SHP) and ADM estimates of the between-unit variance A, and reports interval coverage by simulation.

## Key passages
- Section 3.2: coverage and risk are most useful "when based on averages over both levels of Model-II", which requires accepting exchangeability of the random effects (or of their residuals) given A; exchangeability "would stop anyone from combining estimates of butterfly populations and percentages of sports car sales to augment the estimation of the 31 NY hospital success rates".
- Section 3.2: with unequal variances V_i, Model-II shrinkage should increase with V_i (noisier units shrunk more); Model-I minimax rules can imply the reverse.
- Section 3.2: the MLE of A is often used to build intervals through var(mu_i | y, A) = (1 - B_i) V_i. "A flaw of the MLE is that A_MLE = 0 occurs commonly. This not only dictates full shrinkage, but also ... the conditional variance estimates are all equal to zero. In such cases using these for confidence intervals asserts that mu_i = 0 with 100% confidence, a gross overstatement."
- Section 3.3: Level-III (a prior on A) constructions give posterior means, variances and distributions; "only a little has been done in the unequal variance case to determine if posterior probability intervals for formal priors ... actually cover mu_i for every i, A >= 0 at that nominal 95% level"; for Stein's harmonic prior "no general theorems about these properties have been proved" for unequal variances, but particular investigations "have been encouraging".
- Section 3.3.1: for the equal-variance SHP, 95% intervals based on the posterior mean and variance (s_i^2 = V(1 - B_SHP) + v*y_i^2, which adds the variance of the shrinkage factor) have exact coverage "never less than 94.5%" for any A with k = 4, 10 or 20 units; over-coverage rises as A approaches 0; "these intervals are based on the posterior mean and variance ... not the posterior intervals because such are not symmetric", and the 0.5% undercoverage at k = 20 "does not account for the posterior skewness ... which is considerable when y_i is one of the extreme observations".
- Section 3.3.2: ADM approximation: shrinkage factors estimated by maximising A*L(A) rather than L(A); "the mode of a right-skewed distribution like that of A underestimates the mean"; the ADM shrinkages "are more conservative than those of the MLE". Simulation for 31 hospitals with unequal variances: SHP 95% normal intervals had coverage never below 94.5% for any hospital variance (figure 6).
