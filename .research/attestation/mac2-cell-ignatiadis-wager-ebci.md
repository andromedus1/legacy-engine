---
source_handle: mac2-cell-ignatiadis-wager-ebci
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1902.02774
provenance: source-direct
substrate_confidence: source-direct
---
# Ignatiadis and Wager, Confidence Intervals for Nonparametric Empirical Bayes Analysis (arXiv:1902.02774v4, September 2021)

Sections read: abstract, 1 Introduction (1.1, 1.2, footnote 1), 5.1 (binomial test-score application), 7.2 (Bernoulli partial identification), 8 (choice of prior class) and 9 Discussion. Sections 2-4, 6, the genomics application, the simulations and the supplements were not read.

## Summary
Develops asymptotic frequentist confidence intervals for empirical-Bayes estimands of the form theta_G(z) = E_G[h(mu) | Z = z] (for example the posterior mean given an observed score) when the prior G is unknown and only assumed to lie in a convex class. Two constructions: F-localization (simultaneous over z) and AMARI (pointwise, usually shorter). The target is a property of the prior-and-likelihood system, not the latent parameter of an individual unit.

## Key passages
- Abstract: coverage statements "hold even when the estimands are only partially identified or when empirical Bayes point estimates converge very slowly."
- Section 1: "We are not aware of confidence intervals with property (2) beyond two special cases": Lord and Cressie (1975) for the binomial posterior mean and Robbins (1980) for the Poisson.
- Footnote 1: the target is the average over all units with Z = z "and not to reason about the risk mu_i of any individual"; "The problem of forming intervals containing the true mu_i (for individuals) is of scientific importance, see e.g., Morris [1983], Laird and Louis [1987], Armstrong, Kolesár, and Plagborg-Møller [2020], Koenker [2020] for some proposals; however it is not the problem we consider".
- Section 5.1: Lord and Cressie's data: 12,990 students, Binomial(20, mu_i). In the binomial empirical-Bayes problem without restrictions on G "the posterior mean ... is only partially identified and cannot be consistently estimated, even as n goes to infinity" (footnote 18). With no assumption on G, for a student scoring 0 of 20 the true score could be near 0 or better than random guessing (1/5), "both predictions would be consistent with the data"; for intermediate scores intervals are much shorter.
- Section 7.2: with a single Bernoulli trial per unit and G unrestricted, the posterior mean given Z = 1 has partial-identification interval [f_G(1), 1]; all proposed intervals converge to it as n grows.
- Section 8: the choice of the prior class G "is not innocuous"; goodness-of-fit tests can rule out priors inconsistent with the data but cannot disambiguate among those consistent, and the interval length may vary substantially across them; the minimax error for some estimands decays "extremely slowly (often poly-logarithmically)", so 100 times more data would not make intervals meaningfully shorter; the assumptions imposed on G set the attainable accuracy; recommends a sensitivity analysis over a range of plausible priors.
- Section 9: methods are "computationally intensive" and require solving convex optimisation problems; heteroskedastic likelihoods p_i(. | mu_i) are listed as future work, as are unknown global parameters.
