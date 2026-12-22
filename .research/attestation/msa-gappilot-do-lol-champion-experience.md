---
source_handle: msa-gappilot-do-lol-champion-experience
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/2108.02799
provenance: source-direct
substrate_confidence: source-direct
---
# Do et al. — Predicting game outcomes from player-champion experience in League of Legends (FDG 2021)

Read in full (5-page PDF, text extracted).

## Summary
Predicts ranked League of Legends match outcomes before play, from features of each player's experience with the champion they selected (champion mastery points and ranked win rate on that champion), using a deep neural network, gradient boosting and other models. NA server, ranked matches in 2020, Iron to Diamond only.

## Key passages
- Abstract: players' skill "vary widely depending on which champion" they play; DNN predicts outcomes with 75.1% accuracy after champion selection; conclusion drawn: individual champion skill matters "regardless of team composition".
- Related work (Sec 2): cites Chen et al. who combined player-champion, champion and player experience (logistic regression, 60.24% accuracy) and found "player-champion experience was more influential than both champion and player experience".
- Sec 4 Conclusion: only champion mastery points and ranked win rate on the selected champion were suitable predictors of the features tried; GBOOST 75.4% accuracy with larger standard error than the DNN.
- Sec 5 Limitations: limited to NA ranked 2020, Iron-Diamond; may not reflect top 1% play; the player base may change over time.
