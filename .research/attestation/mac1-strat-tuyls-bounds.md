---
source_handle: mac1-strat-tuyls-bounds
fetched: 2026-12-20
source_url: https://discovery.ucl.ac.uk/10091328/1/Tuyls2019_Article_BoundsAndDynamicsForEmpiricalG.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Tuyls et al., Bounds and dynamics for empirical game theoretic analysis (Autonomous Agents and Multi-Agent Systems 34:7, 2020)

Read (PDF text extracted, 30 pp.): abstract, introduction, Section 5.2 (finite sample analysis), the AlphaGo and cyclic experiments in Section 6 with their sample counts, and the conclusion. The asymmetric-game dynamics sections were not read in detail.

## Summary
Shows that a Nash equilibrium of an estimated meta-game (payoff table built from sampled play) is a 2-epsilon Nash equilibrium of the true meta-game when every payoff estimate is within epsilon, and derives how many samples per joint strategy are sufficient (Hoeffding plus a union bound). Illustrates with AlphaGo variants, human Colonel Blotto, capture-the-flag and a poker meta-game, and reports that the confidence actually achievable at the sample sizes used is low for small epsilon.

## Key passages
- Abstract: "a Nash equilibrium of the estimated meta-game is an approximate Nash equilibrium of the true underlying meta-game", with an analysis of "how many data samples are required".
- Section 5.2.1: payoffs assumed bounded in [0,1]; for each (player, profile) Hoeffding gives deviation at most sqrt(log(2/delta)/(2 n)); a union bound over all player-profile pairs gives a uniform error bound.
- Section 5.2.2 (uniform sampling): to guarantee uniform error epsilon with probability 1-delta it suffices that n >= (log(2 p|S|) + log(1/delta)) * p|S| / (2 epsilon^2), where n is the total number of samples, p the number of players and |S| the number of joint strategy profiles. The authors note their bound improves on an earlier one by a multiplicative factor equal to the maximum number of strategies per player.
- Section 6.1.2 (AlphaGo, three strategies): the equilibrium strategy was estimated from 63 games against one rival (65 and 133 for the other pairs); the authors conclude it is a 2-epsilon equilibrium (epsilon = 0.15) of the true game with probability at least 0.29. "epsilon = 0.05 is too small to give any form of guarantee". For epsilon = 0.05 with confidence 0.95 they state at least 1097 samples per joint strategy would be needed (819 for delta = 0.2; 122 for epsilon = 0.15 and delta = 0.05).
- Section 6.3 (second AlphaGo-variant example): with 157 to 174 games per pair the confidence at epsilon = 0.15 is at least 0.99; with a cyclic third strategy and counts of 157, 80 and 96 it is at least 0.67; "we can't guarantee anything with epsilon = 0.05".
- Section 6.4 (PSRO meta-game, outcomes bounded in [-13, 13]): with 100 samples per joint action and epsilon = 0.05 the confidence "can only be guaranteed to be above 10^-8"; guaranteeing 0.95 at the same epsilon "would need at least n = 886 x 10^3 samples".
- Section 5.2: "a related result [34] proves that the set of epsilon-Nash equilibria of the empirical game includes the set of Nash equilibria in the underlying game".
- Conclusion: states the bounds concern building a reliable meta payoff table; the evolutionary-dynamics analysis is extended to asymmetric games.
