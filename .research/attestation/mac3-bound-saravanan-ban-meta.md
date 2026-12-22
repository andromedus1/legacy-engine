---
source_handle: mac3-bound-saravanan-ban-meta
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2409.07340
provenance: source-direct
substrate_confidence: source-direct
title: A Framework for Predicting the Impact of Game Balance Changes through Meta Discovery (Saravanan, Guzdial; arXiv 2409.07340; IEEE Transactions on Games)
---

# Attestation: Saravanan and Guzdial — predicting the metagame after a single ban

## Summary

Read from PDF text: abstract, introduction, task definition for the single-ban scenarios, baselines, results (Tables I-IV). The reinforcement-learning and team-building methods were not read in detail. Predicts the post-change set of top-40 used strategies in an online tier system after one ban, with a "naive baseline" that deletes the banned strategy from the previous ranking.

## Key passages

- Sec VII: four single-ban scenarios (Table I: OU 2021-12, UU 2022-06, NU 2022-09, PU 2022-08); the initial metagame is the equally weighted average of weighted usage over the three months before the ban; the 40 most popular are the "meta"; truth is the three months after the ban.
- Table II (overlap with the true post-ban top 40; 1.00 perfect): naive baseline 0.950, 0.975, 0.925, 0.925; the authors' discovery method 0.975, 1.000, 0.950, 0.925 (RL agent). Text: "The naive baseline performs well since the bans caused small shifts in the meta that moved a few Pokemon in and out of the meta."
- Table III (edit distance delta from the true meta, lower better): naive 3.04, 4.60, 5.57, 6.84; discovery (RL) 1.03, 1.30, 2.74, 0.33.
- Table IV: Spearman correlations between edit distances of the true and discovered metas are weak, between about -0.15 and 0.19, with p-values from 0.25 to 0.70 (rows for OU, UU, NU read).
- The authors state the discovery approach "is still some way from the True Meta".

## Notes

The ban events are chosen as instances where "only a single ban is applied" with three stable months before; usage rates come from large public tier statistics rather than small tournament counts.
