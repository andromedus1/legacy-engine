---
source_handle: msa-estimation-elo-sparsity
fetched: 2026-12-19
source_url: https://arxiv.org/html/2502.10985v1
provenance: source-direct
substrate_confidence: search-summary
---
# Elo vs more expressive rating models under sparsity (arXiv 2502.10985)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Treats Elo as online gradient descent on binary cross-entropy; cumulative loss = misspecification error + regret; convex loss gives O(sqrt T) regret for Elo even under misspecification and non-stationarity (Sec. 4.1, Thm 1). Compares Elo, Glicko/TrueSkill (found qualitatively similar), Elo2k (mElo/disc decomposition, non-convex, no regret guarantee), and Pairwise (regularized empirical win rate per pair, N(N-1)/2 parameters).
## Findings
Likelihood-ratio test rejects Bradley-Terry on all eight real datasets (Renju, LLM Arena, Chess, Tennis, Scrabble, StarCraft, Go, Hearthstone) and finds non-stationarity (Sec. 3.1, App. C). Elo and variants often beat Elo2k and Pairwise on real data, especially cross-entropy (Sec. 3.2, Table 2). Sparsity is the key driver: few games per player favour Elo; in dense regimes Elo2k/Pairwise can win (Sec. 4.2). Ranking: under uniform matchmaking Elo ranks like average win rate, but fails under other matchmaking or non-transitive structure; "should not be blindly trusted" (Sec. 4.3, Thm 2).
## Limitations stated
Some dense datasets made by duplicating games; Blotto/AlphaStar from payoff matrices not observed play; ranking guarantees need specific matchmaking and transitivity conditions; focus on prediction.
