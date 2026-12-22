---
source_handle: mac2-unit-clegg-tennis-gnn
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2510.20454
provenance: source-direct
substrate_confidence: source-direct
title: Capturing Intransitive Dominance in Tennis Forecasting — A Graph Neural Network Approach (Clegg and Cartlidge; arXiv 2510.20454v3, accepted author manuscript, International Journal of Forecasting)
---

# Attestation: Clegg and Cartlidge — head-to-head graph model versus scalar ratings in tennis

## Summary

Read from PDF: abstract, introduction, sections 5–7 (general predictive performance, intransitivity and forecast complementarity including encompassing tests, robustness to sparse head-to-head records, conflict analysis, conclusion) and a part of Appendix D. The graph model (MagNet on temporal directed head-to-head graphs, players as nodes) is compared in walk-forward testing (early 2022 to October 2025, 12,052 matches) with Weighted Elo, Elo, a rolling-window ridge-regularised Bradley-Terry fit, and Pinnacle closing odds.

## Key passages

- Abstract (p1): "Our model (65.7% accuracy, 0.214 Brier score) forecasts competitively with established rating systems such as Weighted Elo. Although it does not improve on the baseline in unconditional accuracy, a forecast-encompassing test shows that it carries complementary information. A combined forecast significantly outperforms Weighted Elo".
- Sec 5 (p19-20): Weighted Elo 65.8% accuracy / 0.214 Brier; Elo 65.3% / 0.217; Bradley-Terry 64.6% / 0.219; bookmaker odds 68.7% / 0.198; calibration by Murphy decomposition: reliability < 0.0001 for the graph model versus 0.0012 for Weighted Elo.
- Sec 6.2 (p23-24): Weighted Elo recalibrated lowers Brier from 0.2142 to 0.2130; combined forecast Brier 0.2113 (Diebold-Mariano p < 0.001), combination weight 0.498 on the graph model; neither a surface-specific Elo nor the Bradley-Terry model adds to recalibrated Weighted Elo (p = 0.28 and 0.78); McNemar test on correctness finds no difference (p = 0.62); "the market itself encompasses our model" (adding the graph forecast to Pinnacle gives no Brier improvement).
- Sec 6.3 (p25-26, Table 7): 24,374 unique pairs; the median pair has met once (67.4% of pairs once, 17.8% twice, 7.4% three times, 3.9% five or more); 58.2% of test matches are between players with no prior meeting, 20.3% with one prior meeting, 9.7% with two, 4.1% with five or more; tennis games within a match are close to independent (intra-match correlation 0.0075 men, 0.0333 women).
- Sec 6.4 (p28-29): a "conflict" is a match where the Weighted Elo favourite differs from the leader of the prior head-to-head record; 98% of conflicts occur on intransitive matchups; "On conflicts, a head-to-head direction indicator added to the WElo recalibration ... is insignificant on both the validation and test sets: the record predicts the winner no better than WElo alone, and our model, like the market, discounts it."; the encompassing gain "disappears on the conflict subset itself (DM p = 0.40)" and the authors attribute the gain to "global propagation of dominance structure across the graph".
- Sec 7 (p29-30): "most edges rest on a single meeting ... one meeting cannot establish that a head-to-head relationship persists"; the model "adds nothing to the market".
