---
source_handle: mac3-bound-tian-spectral-dbt
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2307.16642
provenance: source-direct
substrate_confidence: source-direct
title: A Spectral Approach for the Dynamic Bradley-Terry Model (Tian, Shi; arXiv 2307.16642)
---

# Attestation: Tian and Shi — kernel rank centrality, NBA forecasting

## Summary

Read from PDF text: abstract and Section 6 (real data, Table 1). Theory sections and proofs not read. A kernel-smoothed ("KRC") rank-centrality estimator of time-varying strengths with a bandwidth h; compared on NBA forecasting with static rank centrality (RC), a static BT maximum likelihood estimate (MLE), the kernel-weighted MLE of Bong et al. (WMLE) and Elo ratings.

## Key passages

- Sec 6 design: ten NBA regular seasons 2009-10 to 2018-19; 82 games per team, 1230 games a season; the first seven seasons form the base and the last three (2016-17, 2017-18, 2018-19) are forecast game by game using only data before each game; accuracy is the proportion of games whose winner is predicted correctly. Elo ratings come from an openly available FiveThirtyEight series that "uses more feature data to adjust the margin of victory".
- Table 1 (forecasting accuracy, columns 2016-17, 2017-18, 2018-19, Total): RC 0.6114, 0.5732, 0.5935, 0.5927; KRC(h=0.1) total 0.6301; KRC(h=0.5) 0.6341; KRC(h=1) 0.6382; KRC(h=1.5) 0.6173; MLE total 0.5946; WMLE(h=0.1) 0.6236, (h=0.5) 0.6333, (h=1) 0.6355, (h=1.5) 0.6192; Elo 0.6309, 0.6325, 0.6431, total 0.6355.
- Text: "our method achieved comparable results to Elo and outperformed Elo when h = 1 in the average accuracy"; the static rank centrality "had the worst results in all seasons"; "season-length data is more informative for estimation and prediction". Bandwidth h values are on a scale where one season has length 1.
- The authors note factors such as injuries and referees "cause deviation from the dynamic Bradley-Terry model".

## Notes

Each season has about 1230 games among 30 teams, with every pair meeting several times. Differences in the third decimal place are reported without uncertainty intervals.
