---
source_handle: msa-gappilot-ji-march-madness-mc
fetched: 2026-12-19
source_url: https://vccjihao.github.io/assets/publications/MarchMadness_C/MarchMadnessPrediction.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Ji et al. — March Madness Prediction: A Matrix Completion Approach

Read in full (8-page PDF, text extracted).

## Summary
Applies low-rank matrix completion (Singular Value Thresholding) to team-by-team matrices of game performance statistics (e.g. field goals attempted) from the regular season, where most team pairs never played, then a neural network and probability adjustments convert completed statistics to win probabilities for tournament matchups. Entered in Kaggle's March Machine Learning Mania.

## Key passages
- Sec 2: only 3771 matches in regular season 2015, so "the matrix of games is sparse with most of entries are unknown"; recovering missing entries gives estimated results for potential matchups.
- Sec 3.1: SVT minimises a nuclear-norm plus Frobenius penalty; the weight parameter omega matters: at small omega the completed matrix has negative values; authors average 50 completions over omega 101-150.
- Abstract / Sec 4: stage-one (2011-2014) log loss 0.56915, rank 61 of 347, vs seed-based benchmark 0.59071; 2015 tournament log loss 0.529547; 49 of 63 games predicted correctly; heavily penalised by upsets (e.g. 0.95 on a 3-seed that lost to a 14-seed).
- The completed matrices are performance statistics, not win-probability cells directly.
