---
source_handle: mac1-dval-battleroyale-rank
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2105.14069
provenance: source-direct
substrate_confidence: source-direct
title: The Evaluation of Rating Systems in Team-based Battle Royale Games (Dehpanah, Ghori, Gemmell, Mobasher)
---

# Attestation: The Evaluation of Rating Systems in Team-based Battle Royale Games (Dehpanah, Ghori, Gemmell, Mobasher)

## Summary

Read in full text from PDF (abstract, introduction, rating systems, metric definitions, methodology, results and discussion for all six metrics, conclusion start). Compares accuracy, mean absolute error, Kendall's tau, mean reciprocal rank, average precision and NDCG as ways to evaluate predicted team ranks from Elo, Glicko and TrueSkill against a PreviousRank baseline, on over 25,000 PUBG duo matches (825,000 players), in three set-ups: all players, the best 1000 players over their first 10 games, and frequent players (over 100 games) over their first 100 games. Metrics differ in whether they react to new players with default ratings, whether they separate the systems from the naive baseline, and whether they treat top-rank errors differently from bottom-rank errors. NDCG judged most reliable by the authors; no confidence intervals or significance tests are reported for the metric curves.

## Key passages

- Abstract: 'Some metrics were highly impacted by the inclusion of new players. Many could not capture the real differences between certain groups of players. Among all metrics studied, normalized discounted cumulative gain (NDCG) demonstrated more reliable performance and more flexibility.'
- Section IV.A: accuracy treats ranks as labels, so 'predicting rank 5 for an observed rank of 1 and predicting rank 95 for an observed rank of 90 both are considered a miss without regard to their rank positions.'
- Section IV.C: Kendall's tau counts concordant and discordant pairs and 'does not distinguish between higher rank and lower rank errors.'
- Section IV.F: NDCG weights position i by 1/log2(i+1) times 1/(1+error_i); 'It distinguishes between errors in higher ranks and lower ranks' and gives 'the freedom to adjust the weights based on the evaluation goals.'
- Section V: new players get default ratings (1500 for Elo and Glicko, 25 for TrueSkill); 'These matches contain all or many ties in ratings that are randomly broken by rating systems.'
- Section VI.C: for Kendall's tau 'negative tau values observed at the early stages ... suggest that its evaluations are highly interrupted by the influence of new players to a degree that predicted ranks and observed ranks have the opposite order'; in the best-players set-up 'tau is unable to distinguish between the performance of the rating systems and PreviousRank'.
- Section VI.A: accuracy values settle 'around 2.5%' and 'accuracy cannot distinguish between the performance of the rating systems and our naive baseline' for the best-players set-up; MAE likewise cannot separate them there (section VI.B).
- Section VI.F: NDCG for frequent players 'TrueSkill shows a decreasing trend to a point that it is even outperformed by our naive baseline'; the authors conclude NDCG 'seems to be the best metric', judged from visual trend lines.
