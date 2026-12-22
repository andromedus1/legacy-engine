---
source_handle: mac1-strat-wellman-egta-survey
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2403.04018
provenance: source-direct
substrate_confidence: source-direct
---
# Wellman, Tuyls, Greenwald, Empirical Game-Theoretic Analysis: A Survey (JAIR 82, 2025, pp. 1017-1076)

Read (PDF text extracted): abstract; introduction overview; Section 6 (Statistical Reasoning in Empirical Games) including 6.1 to 6.5 and the start of Section 7 in full; other sections (strategy exploration, reduced games, learning dynamics) skimmed by search only.

## Summary
Survey of the method of building a game model from simulation or observation data and analysing it. Section 6 treats the model as an estimate with sampling error: spurious equilibria, uniform-approximation sample bounds, bootstrap regret distributions, adaptive sampling.

## Key passages
- Section 6 opening: empirical models are marked with a hat because their utilities "may differ from the true game utility functions due to error inherent in the process of inducing the model"; many EGTA techniques "operate on the game model as if it were perfectly accurate".
- Section 6.2 (p. 1046): results of analysing the empirical model "are related only probabilistically to properties of the true game". Vorobeychik (2010) is reported as showing that with infinitely many samples the equilibrium sets of the true and empirical games coincide, and that "with only finitely many samples, spurious equilibria (i.e., false positives) can arise in the empirical game"; the survey defines precision and recall of equilibrium sets and shows by simulation (100 random games, three-player sequential auction, 100 to 1000 samples per profile) how often profiles are judged approximate equilibria.
- Section 6.3: a uniform-approximation (epsilon, delta) guarantee needs a number of samples per profile growing as 1/epsilon^2 with the log of the number of profiles; Hoeffding depends on the range of payoffs, Bennett variants on the variance; an empirical Bennett bound removes the need for prior variance knowledge.
- Section 6.4: Wiedenbeck et al. (2014) bootstrap approach: resample the payoff data with replacement, recompute the regret of the candidate profile in each resampled game. In the worked example (m = 20 samples per cell) mean bootstrap regret 0.24, median 0.16, 95% level 0.72, while true-game regret was 0.01, at the optimistic extreme of the bootstrap distribution; the survey states that bootstrapping regret "was often well-calibrated" with true regret in the cited study. Footnote: with tiny m the bounds are weak but conservative.
- Section 6.4 end: Jecmen et al. (2020) propose a bandit-based sampling algorithm to bound regret estimates; Rowland et al. (2019) design sampling strategies for confidence guarantees on alpha-Rank orderings.
- Section 6.6 (Lipschitz properties): regret is 2-Lipschitz in the payoff table, so regret can be epsilon-approximated from an epsilon/2-uniform approximation of the game.
