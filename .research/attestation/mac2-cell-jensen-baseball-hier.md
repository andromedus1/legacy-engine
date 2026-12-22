---
source_handle: mac2-cell-jensen-baseball-hier
fetched: 2026-12-20
source_url: https://faculty.wharton.upenn.edu/wp-content/uploads/2009/11/Shanejensen.traj09.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Jensen, McShane, Wyner, Hierarchical Bayesian Modeling of Hitting Performance in Baseball (Bayesian Analysis; the PDF's running header reads "(2004) 1, Number 1, pp. 1-17")

Sections read: abstract, 1 Introduction and motivation (including the description of MARCEL), 3.1 internal comparison (Table 1) and 3.2 external comparison (Table 2) with surrounding text. The model specification (section 2), the posterior computation and the discussion were not read. Home-run counts, not win/loss proportions; the authors' own model.

## Summary
A fully Bayesian hierarchical model of baseball hitters' home-run performance that shares information across players and seasons, with position and age covariates and a mixture distribution that controls shrinkage. Compared on a held-out season with the practitioner systems MARCEL (a fixed recipe that shrinks a weighted three-year average toward the league mean by plate appearances) and PECOTA (a proprietary, manually curated system).

## Key passages
- Section 1: MARCEL "is a simple two-stage system for prediction. First, MARCEL takes a weighted average of the performance of the player over the previous three years ... Then, it shrinks this weighted average to the overall league mean based on the number of plate appearances. Thus, the more data for a given player, the less shrinkage"; "Over several seasons, MARCEL has performed well against more elaborate competitors (Tango 2004), but should be outperformed by our principled approach."
- Section 3.1, Table 1 (559 players, 2006 holdout): full model RMSE 5.30 with 80% predictive interval coverage 0.855 (width 9.81); a version without position or elite-indicator structure RMSE 6.87, coverage 0.644 (width 6.56); strawman of last year's total RMSE 8.24; player-specific transitions RMSE 5.45, coverage 0.871.
- Section 3.2, Table 2 (118 top home-run hitters; external comparison on the same held-out season): all players, RMSE and MAE: the authors' model 7.33 and 4.40; PECOTA 7.11 and 4.68; MARCEL 7.82 and 4.41. Young players (8 of 118): model RMSE 2.62, PECOTA 4.62, MARCEL 4.15. Older players: model 7.56, PECOTA 7.26, MARCEL 8.02. The authors state "our method is not completely dominant: we have a larger root mean square error than PECOTA for older players (and overall)", and note over-shrinkage for the designated-hitter position.
- Section 3.2: the external systems "do not produce comparable intervals, so we only compare ... in terms of prediction accuracy".
- Section 3.1: extending the model with player-specific transition parameters did not noticeably improve predictions ("not enough additional information in the personal history of most players") and did not narrow the predictive intervals.
