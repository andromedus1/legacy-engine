---
source_handle: mac2-cell-hoff-coverage-discussion
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2203.02569
provenance: source-direct
substrate_confidence: source-direct
---
# Hoff, Coverage Properties of Empirical Bayes Intervals (invited discussion of Ignatiadis and Wager; arXiv:2203.02569v1, March 2022)

Sections read: the whole note (12 pages: introduction, sections 2-5). Normal-means illustrations; the discussion is conceptual and has one data example (Minnesota radon, 82 counties).

## Summary
Distinguishes empirical-Bayes intervals for group-specific parameters, whose coverage is controlled only on average across groups, from group-specific frequentist coverage, and describes an information-sharing interval (FAB) that keeps exact coverage for every group while being shorter on average across groups.

## Key passages
- Section 2: when the prior G is replaced by an estimate, "it has long been known that replacing G with an estimate affects the across-group coverage rate"; "Morris (1983) suggests widening the interval to make it resemble an interval from a 'full' Bayesian posterior distribution, while Laird and Louis (1987) propose a bootstrap procedure to account for uncertainty in G"; this is "typically ignored in applied practice".
- Section 2: an interval for E[mu | Z = z] (the target in Ignatiadis and Wager) is not an interval for a single group's mu_i; its width falls to zero with the number of groups, whereas an interval for mu_i "will not decrease (without bound) unless the number of questions answered by student i increases".
- Section 3: a Bayes or empirical-Bayes posterior interval with nominal coverage 1 - alpha has frequentist coverage 1 - alpha only on average over the prior; "a nominal 95% empirical Bayes posterior interval for the mean of a given group may have a frequentist coverage rate that is arbitrarily close to zero, depending on how far the true mean for that group is from the means of the other groups"; the interval is centred on a biased estimate with the same width for all groups, so coverage is above nominal near the prior mean and falls toward zero far from it (figure 1, sigma^2 = tau^2 = 1, 95%).
- Section 3: "the coverage can be quite poor for outlying groups, which in the examples considered include students with low test-taking ability, or counties with high levels of household radon, which are likely the groups of highest concern."
- Section 4: Pratt's FAB interval and the multigroup extension of Yu and Hoff (2018) keep exact 1 - alpha coverage for each group using a prior estimated from the other groups; in the radon data (916 households, 82 counties) the FAB intervals were narrower than the standard t-intervals for 77 of 82 counties, the t-intervals being 30% wider on average.
- Section 5: "Too often though, empirical Bayes data analyses ignore the uncertainty in the estimation of the prior distribution."
