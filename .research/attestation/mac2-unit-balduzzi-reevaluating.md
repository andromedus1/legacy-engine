---
source_handle: mac2-unit-balduzzi-reevaluating
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1806.02643
provenance: source-direct
substrate_confidence: source-direct
title: Re-evaluating Evaluation (Balduzzi, Tuyls, Perolat, Graepel; NeurIPS 2018; arXiv 1806.02643v2)
---

# Attestation: Balduzzi et al. — what Elo can and cannot represent; Hodge decomposition; mElo

## Summary

Read from PDF: introduction, related work, preliminaries (section 2.1 on Elo, section 2.2 antisymmetric matrices, the start of section 2.3 on combinatorial Hodge theory). Sections 3 onward (mElo definition and AlphaGo illustration, Nash averaging) were seen in outline only (the introduction's overview); their detailed results were not read.

## Key passages

- Introduction (p1-2): "Elo bakes-in the assumption that relative skill is transitive; but Elo is meaningless - it has no predictive power - in cyclic games like rock-paper-scissors"; "an agent's Elo rating can be inflated by instantiating many copies of an agent it beats (or conversely)" (a population-dependence of the rating).
- Sec 2.1 (p3): Elo as online gradient descent on log loss, eta = 16 or 32 recovering Elo's original updates; "rock, paper and scissors will all receive the same Elo ratings. Elo's predictions are p_ij = 1/2 for all i,j - and so Elo has no predictive power for any given pair of players (e.g. paper beats rock with p = 1)."
- Proposition 1 (p3): "Elo ratings are at a stationary point under batch updates iff the matrices of empirical probabilities and predicted probabilities have the same row-sums": each player's total predicted score against its actual opponent mix equals its total observed score; "Many different win-loss probability matrices result in identical Elo ratings", likened to different joint distributions with the same marginals.
- Sec 2.3 (p4): the combinatorial Hodge decomposition splits any antisymmetric matrix of flows into a gradient part (a rating difference r_i - r_j) and a rotational part; the introduction (p2) states that a multidimensional Elo (mElo) is the paper's way to handle cyclic interactions.
