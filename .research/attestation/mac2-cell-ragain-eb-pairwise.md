---
source_handle: mac2-cell-ragain-eb-pairwise
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1807.09236
provenance: source-direct
substrate_confidence: source-direct
---
# Ragain, Peysakhovich, Ugander, Improving pairwise comparison models using Empirical Bayes shrinkage (arXiv:1807.09236v1, 24 July 2018)

Sections read: abstract, 1 Introduction, 2 Choice models, 3 (opening), 4.3-4.4 (bootstrap blocking, priors for connectedness, estimation of A and u), 5 Experiments (5.1-5.4), 6 Conclusion. Sections 3-4.2 on the covariance estimators were skimmed only. The paper shrinks rating parameters of a structural (Bradley-Terry / Rasch) choice model, not individual pair cells.

## Summary
Applies James-Stein-type shrinkage to the parameters of conditional multinomial logit (Bradley-Terry-Luce, Rasch) models fitted to sparse comparison data. The shrinkage uses a covariance matrix of the maximum-likelihood estimates that depends on which pairs are compared, estimated by Fisher information or by four bootstrap variants. Evaluated on semi-synthetic data and on real NFL, NBA, MLB and a survey dataset.

## Key passages
- Section 1: "In such 'small data' situations, shrunken (regularized) estimators often perform much better than maximum likelihood estimators"; the direction and size of shrinkage "is intimately tied to model uncertainty, specifically uncertainty about pairwise comparisons". In a league with conferences, a team pair from the same conference is well determined but cross-conference pairs are uncertain because of few games.
- Section 3: the MLE exists and is unique only if the comparison graph is strongly connected. Section 4.3: the standard fix is a Dirichlet / Gamma(epsilon, 1) prior; they use epsilon = 1e-6.
- Section 4.3: a non-parametric (resampling) bootstrap cannot find the variance when data are very sparse because "many pairs of teams have played only one game that is then fixed by all non-parametric bootstraps"; the parametric bootstrap is "significantly more effective".
- Section 5.1 (semi-synthetic data from the 2016 NFL schedule, 256 games, 32 teams, data generated from the model): average MSE in recovering parameters reduced by 51% and pairwise-probability MSE by 12% with Fisher-information shrinkage (guaranteed-favourable setting).
- Section 5.2 (2-fold cross-validation, predicting win percentage of held-out half): NFL 2016 MSE 0.0591 for MLE, 0.0491 for parametric block bootstrap shrinkage (16.8% better), 0.0585 for non-parametric bootstrap (0.9% better); NBA 2016 (82 games per team) 0.0104 vs 0.0095 (8.8% better). On individual matchups (Brier) NFL improvements 5.4%-9.2%, below 1% for the non-parametric bootstrap, and below 1% on NBA.
- Section 5.3 (survey, 143,704 comparisons, 67 items): shrinkage reduces out-of-sample matchup error most in the smallest training samples (figure 2; axis from 200 to 1000 training samples).
- Section 5.4: MLB 2016, 214,865 at-bats after restricting to the largest strongly connected component (removed about 41% of batters but 1.6% of at-bats); training on 5% and testing on 95%, shrunk estimates improve prediction MSE by 13.8% (observed Fisher information) and 17.2% (expected Fisher information) relative to MLE. Batters and pitchers are shrunk to different means (Rasch). Bootstrapped covariance was "intractable" at this size.
- Conclusion: "theoretical guarantees for these estimates are typically asymptotic in the number of data, and shrinkage is most effective when there are fewer samples"; the comparison-graph structure sets where uncertainty is largest.
