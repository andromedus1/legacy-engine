---
source_handle: mac2-pair-lin-counter-tables
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2408.17180
provenance: source-direct
substrate_confidence: source-direct
---
# Lin et al. — Identifying and Clustering Counter Relationships of Team Compositions in PvP Games for Efficient Balance Analysis (TMLR 2024; arXiv:2408.17180)

Read in extracted text: abstract, 1-3 (framework), 4.1-4.4 (datasets, Tables 1, 2 and 5, overfitting discussion), start of 5. Appendix and balance-measure derivations not read.

## Summary
Fits a Bradley-Terry-style neural rating for each team composition, then a small "counter table" (a learned M x M table over vector-quantised categories) on the residual between direct pairwise win values and the rating-based prediction. Aimed at game designers; evaluated on the accuracy of the weaker/same/stronger relation, with labels computed from average pairwise win value in the dataset.

## Key passages
- Sec 3: the counter table is learned from "the residuals between direct win predictions and those derived from the Bradley-Terry model"; the rating table must be learned first.
- Sec 4.1 datasets: Age of Empires II 45 civilisations, 1,261,288 matches; Hearthstone 91 named decks, 10,154,929 matches (Gold level); Brawl Stars 179,995 matches with 94,235 unique compositions; League of Legends 182,527 games with 348,498 unique compositions; plus synthetic games (100,000 matches).
- Sec 4.2 Table 1 (test accuracy, %): Hearthstone WinValue 80.9, PairWin 95.4, BT 81.1, NRT 81.2, NCT(M=81) 94.8; AoE2 64.5, 75.7, 64.5, 64.5, 75.4; Brawl Stars 79.7, 82.4, 53.0, 82.8, 83.4; League of Legends 51.1, 50.9, 53.6, 51.1, 51.0; Rock-paper-scissors NCT 100 vs 51.1 for rating-only.
- Sec 4.2 text: for League of Legends "clear overfitting ... it suggests the need for more match results to generalize the known strength relations to unknown scenarios"; "players tend to prefer compositions that can counter their opponents", which "increases the difficulty of win rate prediction for unobserved cases".
- Sec 4.4 Table 5 (tabular baselines): tabular PairWin generalises badly (test 6.5 and 8.2 on two synthetic games; 0 on League of Legends because unseen pairs count as wrong); the authors' mElo2 implementation reaches test 61.1 on Hearthstone and 51.0 on AoE2 against 94.8 and 75.4 for NCT. Text: tabular methods "do not have generalizability and may fall into severe overfitting".
- Caveat from Sec 4.2: the "same/stronger/weaker" label is "calculated based on the average pairwise win value in the dataset" (the same dataset's observed average, not an independent oracle).

## Added on re-read of the fetched text, 2026-12-21

- Sec 4.4: "In Section 4.2, all baselines we used are trained from neural networks for better generalizing unseen compositions." The tabular versions have no prediction for an unseen composition or unseen pair: "we set the prediction to undefined and always get a wrong prediction since there is no default strength value in the method".
