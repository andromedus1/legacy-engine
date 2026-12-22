---
source_handle: mac2-unit-ragain-eb-pairwise
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1807.09236
provenance: source-direct
substrate_confidence: source-direct
title: Improving pairwise comparison models using Empirical Bayes shrinkage (Ragain, Peysakhovich, Ugander; arXiv 1807.09236v1)
---

# Attestation: Ragain, Peysakhovich, Ugander — Empirical Bayes shrinkage for pairwise comparison models

## Summary

Full text read from PDF (abstract, sections 1–6, including methods for covariance estimation, the NFL/NBA, survey and MLB experiments). The paper takes the Bradley-Terry-Luce (BTL) / multinomial-logit model, one strength per item, and builds James-Stein-type shrinkage whose amount and direction depend on the pairwise uncertainty of the maximum-likelihood estimate (MLE), which in turn depends on which pairs were compared (the comparison graph), not only on item counts. Covariance of the MLE is estimated by Fisher information (observed or expected) or by four bootstrap variants (blocked or not, parametric or not). Evaluations: semi-synthetic NFL schedule; 2-fold cross-validation on the 2016 NFL and NBA seasons; subsamples of a large survey; and MLB pitcher-batter data under a Rasch variant.

## Key passages

- Sec 3 (p2): the BTL MLE "exists" uniquely "if and only if the comparison graph of D is strongly connected [18]"; a conference-structured league has low-variance estimates inside a conference and high-variance estimates across conferences.
- Sec 3.1 (p3): "the MNL parameters γ alone do not provide a generative model for data, because they do not give us information about which alternatives will be compared"; variance of the MLE depends on the matchup structure B_D.
- Sec 4.2 (p4): an ordinary bootstrap replicate of the data can fail to be strongly connected, so the MLE is undefined in that replicate (two-conference example with two cross-conference games); a block bootstrap fixes the pairs but a pair seen once or with a unanimous record has no resampling variance; a parametric bootstrap works around this.
- Sec 4.3 (p5): to ensure a defined estimate when the graph is not strongly connected, a Gamma(epsilon,1) prior is used, equivalent to a Dirichlet(epsilon,...,epsilon) prior on normalised strengths; the implementation adds epsilon "choices" of each item with epsilon = 1e-6.
- Sec 5.1 (p5): NFL2016 schedule, N = 256 games, n = 32 teams (16 games per team), poor connectivity between conferences; strengths drawn from the simplex; over 1000 draws the MSE in recovering the strengths fell 51% (alpha = 0.51) and the mean pairwise-probability error fell 12% (beta = 0.12) with expected-Fisher shrinkage, in a setting where the model is correctly specified.
- Sec 5.2 (p5-6, Fig 1): 2-fold cross-validation predicting win percentage: NFL MSE MLE .0591 versus .0491 for parametric block-bootstrap shrinkage (16.8% better) and .0585 (0.9% better) for non-parametric bootstraps "because many pairs of teams have played only one game that is then fixed by all non-parametric bootstraps"; NBA2016 (N = 1260 games, 30 teams, 82 games per team) MSE .0104 versus .0094 (9.1% better). Matchup-level MSE gains on NFL were 5.4% to 9.2% for Fisher and parametric bootstraps and about 1% for non-parametric; "gains of less than 1%" at matchup level on NBA.
- Sec 5.3 (p6-7, Fig 2): AllOurIdeas survey (143,704 comparisons among 67 items) subsampled to 200–1000 training comparisons: large reduction of matchup error in small samples and win-rate error "even for relatively large samples".
- Sec 5.4 (p7-8): MLB 2016, 1,096 players after restricting to the largest strongly connected component (dropping 41% of batters but 1.6% of at-bats); training on 5% and testing on 95%: shrinkage lowered MSE 13.8% (observed Fisher) and 17.2% (expected Fisher); bootstraps were not used because resampled data "is almost never strongly connected".
- Sec 6 (p7-8): shrinkage "most effective when there are fewer samples"; the authors list shrinkage for models with higher-dimensional item embeddings as future work.

## Added on re-read of the fetched text, 2026-12-21

- Fig 1 table (p6), columns MLE, Fisher (two forms), block parametric, block non-parametric, non-block parametric, non-block non-parametric. NFL MSE .0591, .0525, .0499, .0491, .0585, .0491, .0585 (improvement 11.1%, 15.5%, 16.8%, 0.9%, 16.8%, 0.9%). NBA MSE .0104, .0098, .0098, .0095, .0099, .0094, .0099 (5.2%, 5.2%, 8.8%, 4.7%, 9.1%, 4.7%). The 9.1% NBA figure recorded above is the non-block parametric bootstrap; the block parametric bootstrap gives 8.8%.
