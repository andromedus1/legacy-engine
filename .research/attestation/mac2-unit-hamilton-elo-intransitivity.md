---
source_handle: mac2-unit-hamilton-elo-intransitivity
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2412.14427
provenance: source-direct
substrate_confidence: source-direct
title: Elo Ratings in the Presence of Intransitivity (Hamilton, Kalenkova, Roughan; arXiv 2412.14427v1, Electronic Journal of Statistics format)
---

# Attestation: Hamilton, Kalenkova, Roughan — Elo when transitivity fails

## Summary

Read from PDF: abstract, sections 1–2 (introduction and background), the statement and proof sketch of Theorem 4.1, and the conclusion (about the first nine pages and the closing pages; sections 5–6 and the intransitivity statistic's simulation checks were not read line by line). A theoretical paper: when the ground-truth advantage matrix is not a "strongly transitive additive comparison matrix", the fixed point of the Elo process depends on the probabilities with which pairs are selected to play each other.

## Key passages

- Abstract (p1): "once the assumption of transitivity is relaxed, the Elo ratings exhibit the undesirable property that estimated ratings are dependent on who plays who"; there is still "a unique point where the expected change of Elo ratings at that point is zero", which "represents the maximum likelihood estimator of the Elo ratings, given the observed data"; the paper introduces a statistic to measure intransitivity in a game.
- Sec 1 (p2): "the long-term outcome of the ratings system doesn't just depend on the skill of the players, it depends on the probabilities with which players are selected to play one another"; the authors relate Elo's parameters to the Hodge rank of the expected payoff matrix and say the selection dependence "introduces a bias into estimating the expected payoff matrix's Hodge rank".
- Contributions (p3): ground-truth advantage matrix A as a "ratings-free" description of advantage; Theorem 4.1: if M = sigma^-1(P) is not in the image of the gradient operator (not a transitive additive matrix) there are at least two selection matrices giving different final Elo scores; if A and the selection probabilities stay constant there is a unique final rating.
- Theorem 4.1 proof sketch (p8): for a selection matrix that is a spanning tree, ratings are sums of logit(P_ij) along the tree path from a root, so different trees give different ratings.
- Conclusion (p26): "different selections leading to different final Elo scores"; open questions about making the intransitivity measure practical and about "determining how one might avoid the issues of match dependent final scores". The paper's demonstrations are on simulated data.
