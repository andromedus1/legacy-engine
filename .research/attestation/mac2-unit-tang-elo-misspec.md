---
source_handle: mac2-unit-tang-elo-misspec
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2502.10985
provenance: source-direct
substrate_confidence: source-direct
title: Is Elo Rating Reliable? A Study Under Model Misspecification (Tang, Wang, Jin; arXiv 2502.10985v1)
---

# Attestation: Tang, Wang, Jin — Elo under misspecification and sparsity

## Summary

Full main text read from PDF (abstract, sections 1–5, Tables 1–2, figure descriptions; appendices not read). Tests whether real game datasets satisfy the Bradley-Terry (BT) model, compares online rating methods on next-game prediction, reinterprets Elo as online gradient descent with a regret bound, and uses synthetic experiments to show that sparsity (few games per player) is the regime where a one-scalar-per-player rating beats richer models. Datasets: Renju, chess, ATP tennis, Scrabble, StarCraft, Go, a chatbot arena and Hearthstone.

## Key passages

- Abstract and Sec 3.1 (p1, p5-6): a likelihood-ratio test (adding two features built from a ridge BT fit on a training split) rejects BT for all eight datasets (Table 1: p < 1e-10 for Renju, chess, Scrabble, StarCraft, Go; p < 1e-4 for tennis (7k players, 52.5 games per player on average) and Hearthstone (27 players, 4,626 games per player); 1e-3 for the chatbot arena). The authors note that rejecting transitivity by hypothesis test "can be difficult for most real-world datasets where the majority of player pairs never played with each other".
- Sec 2.1 (p3-4): Elo update theta[i] += eta(o - p), logistic link; Glicko and TrueSkill described as Elo-like scalar systems with an uncertainty term; "Elo2k" (a k-dimensional vector per player, i.e. mElo) has N*k parameters and "Pairwise" (empirical pairwise win rate to date) has N(N-1)/2 parameters and "is the most expressive rating system".
- Sec 3.2, Table 2 (p6-7): cumulative next-game log loss: Tennis Elo 0.6242, Glicko 0.6232, TrueSkill 0.6209, Elo2k 0.6365, Pairwise 0.6820; Chess Elo 0.6391, Glicko 0.6349, TrueSkill 0.6308, Elo2k 0.6387; StarCraft Elo 0.5713, Elo2k 0.5832, Pairwise 0.6753; Renju Pairwise 0.6688 vs Elo 0.6039; Scrabble Pairwise 0.6894 vs Elo 0.6730. Hearthstone (27 players, dense): Elo 0.6898, Glicko 0.6893, TrueSkill 0.6894, Elo2k 0.6847, Pairwise 0.6853, so the richer methods are ahead there. LLM arena: Elo 0.6607, Pairwise 0.6619.
- Sec 4.1 (p7-8): Elo as online gradient descent; regret bound of order sqrt(N/T) per game; cumulative loss = misspecification error + regret.
- Sec 4.2 (p8-10): synthetic data from transitive but non-BT matrices (strong and weak stochastic transitivity), N = 1000 and N = 100, T = 1e5 games, uniform matchmaking: when samples per player are few, "the dominating term in the cumulative loss will be the regret, Elo2k or Pairwise suffers from a huge regret"; in dense regimes "Elo2k or Pairwise may achieve superior performance when they achieve a lower misspecification error"; with non-uniform matchmaking and varying strengths Elo2k degrades more than Elo.
- Sec 4.3 (p10-11): Theorem 2: under uniform matchmaking the population BT MLE ranks players identically to their average win rate; under arbitrary matchmaking Elo can give inconsistent total orderings "even in transitive datasets" (Example 1, appendix).
- Related work (p3): Oliveira et al. find BT a poor fit for matches among about 200 chess programs; Bertrand et al. show gains from a k-dimensional generalisation on synthetic payoff matrices, but "their synthetic datasets are simply payoff matrices ... which differ significantly from real game datasets, where outcomes are typically binary (0-1) and largely sparse."

## Added on re-read of the fetched text, 2026-12-21

- Table 1 (p5): dataset sizes as number of players N and games per player 2T/N: Renju 5k, 49.8; Chess 185k, 125.4; Tennis 7k, 52.5; Scrabble 15k, 200.7; StarCraft 22k, 38.7; Go 426k, 60.4. Appendix E: StarCraft records downloaded from Aligulac, "N = 22056 and T = 427042".
- Sec 3.2 (p6) and Appendix D: the experiments use "Elo2k (with k = 4)".
- Appendix A, "Pairwise": "we compute the pairwise win rate Pt[i, j] for each pair of players (i, j), and the prediction pt = Pt[it, jt]. This algorithm has N(N − 1)/2 parameters. To ensure the prediction will not be affected dramatically by a single game result, we will regularize it": the update is (5 + games i has won against j) / (10 + games i has played against j). The Pairwise baseline is therefore a per-pair rate shrunk toward one half with ten pseudo-games, and an unseen pair is predicted at one half.
