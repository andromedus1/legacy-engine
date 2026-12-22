---
source_handle: mac2-cell-armstrong-robust-ebci
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2004.03448
provenance: source-direct
substrate_confidence: source-direct
---
# Armstrong, Kolesár, Plagborg-Møller, Robust Empirical Bayes Confidence Intervals (arXiv:2004.03448v4, 14 May 2022)

Sections read: abstract, 1 Introduction, 2 Simple example, 3.1 (opening), 4.3 (rule of thumb, Lemma 4.1), 4.4 (Monte Carlo design and results), 5 Comparison with other approaches (5.1-5.4 and footnotes 12-14). The appendices, the neighbourhood application (Section 7) and the online supplement were not read in detail. Normal-means model only; the paper does not treat binomial data.

## Summary
Intervals for the individual effects theta_i in a normal means problem Y_i ~ N(theta_i, sigma_i^2), centred at the linear empirical-Bayes (shrinkage) estimate but using a larger critical value that accounts for shrinkage bias. The parametric EB interval of Morris (1983) assumes normally distributed effects and can undercover when that fails. The robust interval controls "EB coverage" over all effect distributions with a given second moment (and optionally kurtosis), and, with theta treated as fixed, controls coverage only on average across the n units.

## Key passages
- Abstract: parametric EBCIs (Morris 1983b) "may substantially undercover when this assumption is violated"; robust EBCIs "control coverage regardless of the means distribution"; with means fixed the guarantee is "at least 1-alpha on average across the n EBCIs".
- Section 1: "it is currently not known how to provide uncertainty assessments to accompany the point estimates without imposing strong parametric assumptions on the effect distribution"; the nominal 95% parametric EBCI "can have actual EB coverage as low as 74% for certain non-normal effect distributions"; undercoverage increases with the degree of shrinkage.
- Section 1: EB coverage is coverage "under repeated sampling of the observed data and of the effect parameters" (Morris 1983b, eq. 3.6; Carlin and Louis 2000 ch. 3.5).
- Section 1 caveat: the average-coverage criterion "is typically inappropriate in applications where shrinkage point estimation is unattractive. This includes settings where one is interested in the magnitude or the identity of the largest theta_i, or the true effect for the largest observed Y_i"; also where one unit is of primary interest or effects are not exchangeable. Justification is asymptotic in n; in simulations "close to nominal coverage ... once n is greater than 100".
- Section 1 footnote 3: relaxing pointwise coverage is necessary to get length gains; for 95% intervals with pointwise coverage, expected length improvement cannot exceed 15% relative to the unshrunk interval.
- Section 2: with theta_i ~ N(0, mu^2), w_EB = mu^2/(mu^2+sigma^2); the parametric interval is w_EB*Y_i +/- z*sqrt(w_EB)*sigma. mu^2 is replaced by a method-of-moments estimate; the James-Stein form uses (n-2). Footnote 5: Morris (1983b) suggests adjusting the variance estimate to w_hat*sigma^2 + 2*Y_i^2*(1-w_hat)^2/(n-2) to account for estimation of w; "The adjustment does not matter asymptotically."
- Section 4.3 and Lemma 4.1: the maximal non-coverage of the parametric EBCI decreases in w_EB,i; its supremum is 1/max{z^2,1}, i.e. 0.260 for alpha = 0.05 and 0.370 for alpha = 0.10. Rule of thumb: if w_EB,i >= 0.3 the maximal coverage distortion is under 5 percentage points for those alphas.
- Section 4.4: design: fixed-effects panel, six effect distributions including two least-favourable ones, signal-to-noise ratios 0.1, 0.5, 1, 2, n in {100, 200, 500}. With normal errors and T = 10 the maximal coverage distortion of the robust EBCI was 3.2 points; with chi-squared(3) errors and T = 10, undercoverage up to 7.2 points (similar to the unshrunk interval's own distortion); at most 2.4 points for T >= 50.
- Section 5.1: pointwise coverage (every unit) and simultaneous coverage cannot be substantially shortened by shrinkage; "undercoverage for some theta_i's must be tolerated if one wants to use shrinkage to improve CI length". The units whose interval undercovers are those with large shrinkage error |eps_i|/sqrt(mu^2), "quantitatively similar" to those for which the shrinkage estimator has higher MSE than the unshrunk estimate (Figure 5). Adding covariates to the shrinkage target controls average coverage conditional on those covariates.
- Section 5.2: the finite-sample adjustment is heuristic: "these adjustments do not ensure exact average coverage control in finite samples"; footnote 12: bootstrap adjustment of Carlin and Louis (2000, ch. 3.5.3) as an alternative, "we are not aware of a formal result justifying it"; footnote 13: a Bonferroni-type approach over a confidence set for the hyper-parameters "appears to be highly conservative in practice".
- Section 5.3: not globally efficient; if the effect distribution is two-point at +/-K with K large the robust EBCI becomes arbitrarily conservative relative to an oracle.
- Section 5.4: Efron (2015) gives a formula for the frequentist standard error of EB estimators, "but this cannot be used to construct CIs without a corresponding estimate of the bias".
