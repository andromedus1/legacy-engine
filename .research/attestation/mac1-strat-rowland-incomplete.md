---
source_handle: mac1-strat-rowland-incomplete
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1909.09849
provenance: source-direct
substrate_confidence: source-direct
---
# Rowland et al., Multiagent Evaluation under Incomplete Information (NeurIPS 2019; arXiv:1909.09849v4)

Read (PDF text extracted): abstract, introduction, Section 3 (Theorems 3.1 and 3.2), start of Section 4 and of the experiments (Section 6). Appendix proofs not read.

## Summary
Extends alpha-Rank to noisy and incompletely sampled payoff tables: sample-complexity guarantees for the ranking, adaptive sampling algorithms, and a way to carry payoff uncertainty into ranking confidence intervals; demonstrated on simulated Bernoulli games, a soccer-agent meta-game and Kuhn poker.

## Key passages
- Abstract: evaluations by Elo or alpha-Rank "typically assume noise-free game outcomes, despite the data often being collected from noisy simulations"; the paper derives "sample complexity guarantees required to confidently rank agents".
- Introduction: "we can seldom expect to observe a noise-free specification of a meta-game in practice"; agents are not pitted against all others often enough; Nash averaging and alpha-Rank both assume noise-free information.
- Figure 1.1b caption: ranking uncertainty rises with payoff uncertainty in a ten-agent soccer meta-game; "the need for careful consideration of payoff uncertainties when computing agent rankings".
- Theorem 3.1 (finite alpha): payoffs bounded in [-Mmax, Mmax]; the number of samples per profile needed for the stationary distribution to be within epsilon with probability 1-delta grows as 1/epsilon^2 and depends on alpha through an exponential factor.
- Theorem 3.2 (infinite alpha): the transition matrix is recovered exactly with probability 1-delta if Ns > 8 Delta^-2 Mmax^2 log(2|S|K/delta), where Delta is the minimum payoff gap between a strategy and a deviation.
- Section 6: in the soccer and poker domains "on the order of 1e3 samples per strategy profile" are needed for reasonably accurate rankings; sample need grows with alpha because lower alpha means weaker selection so strategies perform almost equally well. Outcomes in all domains are simulated by Bernoulli draws from known payoff tables (not field data).
