---
source_handle: msa-gapchoice-battleroyale-rank-metrics
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2105.14069
provenance: source-direct
substrate_confidence: source-direct
title: The Evaluation of Rating Systems in Team-based Battle Royale Games
---

# Attestation: The Evaluation of Rating Systems in Team-based Battle Royale Games

## Summary

Dehpanah, Ghori, Gemmell, Mobasher (arXiv 2105.14069): The Evaluation of Rating Systems in Team-based Battle Royale Games. Compares accuracy, MAE, Kendall's tau, MRR, AP and NDCG as ways to evaluate rank predictions of Elo, Glicko and TrueSkill on more than 25,000 team battle royale matches, against a PreviousRank baseline. Read abstract, introduction, metric definitions and the Kendall's tau discussion.

## Key passages

- Abstract: 'Some metrics were highly impacted by the inclusion of new players. Many could not capture the real differences between certain groups of players. Among all metrics studied, normalized discounted cumulative gain (NDCG) demonstrated more reliable performance and more flexibility.'
- Sec on tau: 'Our results suggest that Kendall's tau is not an appropriate metric for evaluating rank predictions in team battle royale matches. Tau evaluations are highly interrupted by the influence of new players.'
- Same: 'Kendall's tau only considers the pairwise agreement between predicted and observed ranks without regard to their deviations.'
- Intro: 'less attention has been paid to the evaluation of predicted ranks.'
- Sec on MAE: MAE 'considers the difference between rank 1 and rank 6 ... to be the same as the difference between rank 90 and 95'.
