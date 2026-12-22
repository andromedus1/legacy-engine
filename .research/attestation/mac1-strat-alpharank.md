---
source_handle: mac1-strat-alpharank
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1903.01373
provenance: source-direct
substrate_confidence: source-direct
---
# Omidshafiei et al., alpha-Rank: Multi-Agent Evaluation by Evolution (arXiv:1903.01373)

Read (PDF text extracted, 45 pp.): abstract, Section 2.1 model description, Section 2.5 (MCC selection and perturbation), Section 3.1.1 (algorithm), part of the related-work discussion. Proofs and appendix experiments not read.

## Summary
Ranks agents (strategies) of a meta-game by the stationary distribution of a Markov chain over monomorphic population states, in which a mutant strategy fixes in a population with a probability that depends on payoff differences and a "ranking-intensity" parameter alpha. The solution concept in the large-alpha limit is the Markov-Conley chain (sink strongly connected components of the response graph).

## Key passages
- Abstract: the method is applied to empirical games, runs "in polynomial time with respect to the total number of pure strategy profiles", whereas computing a Nash equilibrium for a general-sum game is intractable; it provides rankings plus "basins of attraction and sink components".
- Section 2.5: sink components are found efficiently by the response graph, but a game can have many (five in a coordination game example); to select among them, a perturbed model is used and "Theorem 2.5.1. In the limit of infinite ranking-intensity alpha, the Markov chain ... coincides with the MCC".
- Section 2.5: large alpha makes a suboptimal strategy's takeover probability near zero; "a large enough ranking-intensity alpha such that it approximates an MCC, but small enough such that the MCCs remain connected" is needed; a sweep over the single hyperparameter alpha is required.
- Section 3.1.1 algorithm: (1) construct the meta-game payoff table from interaction data or simulation; (2) build the transition matrix with sufficiently large alpha, using as heuristic "a sweep over alpha, starting from a small value and increasing it exponentially until convergence of rankings"; (3) compute the unique stationary distribution; the ranking is the ordering of the stationary mass.
- Section 2.1.4: fitness of an individual is the payoff-table average against the population composition of the others (equation 2); population size m is a model parameter.
- Related-work note: EGTA is described as resting on "repeated interactions among sub-groups sampled independently at random from an arbitrarily-large population of agents".
