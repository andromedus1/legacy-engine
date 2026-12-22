---
source_handle: mac3-bound-zhang-keegan-psi
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2207.02736
provenance: source-direct
substrate_confidence: source-direct
title: Characterizing disruptions in online gaming behavior following software patches (Zhang, Keegan; arXiv 2207.02736v1)
---

# Attestation: Zhang and Keegan — a patch severity index and behaviour change in a team strategy game

## Summary

Read from PDF text: abstract, introduction, data and measures (log data, cosine similarity, Gini), Patch Severity Index definition (Table 3, Table 4), results text for Figures 5-7, discussion and limitations. The survey result figures (Fig 2) were not read beyond the stated median weights. Defines a Patch Severity Index (PSI) as a weighted count of patch-note changes by category and relates it to changes in daily character-pick vectors in the 30 days around 11 patches.

## Key passages

- Abstract: survey of players, content analysis of patch notes, and analysis of "more than 53 million matches of Dota 2" over "a 30-month period" (the abstract's wording). The body states "532,057,466 matches, spanning from patch 6.78 (May 2013) to patch 6.88 (June 2016)" and "532 million matches" in the discussion; the abstract's 53 million and 30 months disagree with the body, which describes 36 months in the introduction. Record both; the body figure is used by the match counts in Table 4 (about 21.6 million to 60.1 million per patch window).
- Data: matches in four game modes without random hero assignment, 30 days before and after each of 11 major patches (6.78 to 6.88); skill level is available only after May 2015, so results are aggregated over skill. Survey of 437 players (Discussion).
- PSI definition (Sec "Patch severity index"): seven change categories with weights from the median of survey respondents' 100-point allocations: Hero 25, Item 15, Economy 10, Experience 10, Map 10, Neutral 5, Other 10 (Table 3). "The final PSI for each patch is calculated as the sum of total number of changes in each category weighted by the median survey response", normalised to the highest patch (6.86 = 1.00; 6.88 = 0.54; raw change counts range from 82 to 212, Table 4). Heroes and items are counted once per hero or item regardless of the number of bulleted changes.
- Behaviour measures: cosine similarity of the day's pick-frequency vector to the vector 30 days after the patch, and the Gini coefficient of picks, over 102 characters.
- Findings: "significant but temporary disruptions" in character selection after patches; four patches (6.80, 6.81, 6.82, 6.86) show an immediate drop in similarity. Severity versus behaviour change (Fig 7, n = 11 patches): cosine change from the day before the patch: beta = 0.17, p = 0.083, r = 0.54; from the day after: beta = 0.12, p = 0.393, r = 0.29; Gini change before: beta = 0.09, p = 0.369, r = 0.30; Gini after: beta = 0.09, p = 0.360, r = 0.31 (as printed). The abstract nonetheless says severity "is correlated with the magnitude of behavioral changes".
- Outliers named by the authors: 6.87 (changes to the drafting phase, low survey weight) is "a major outlier from the trend"; 6.88 has only Hero and Item changes so its PSI may be "over-deflating"; 6.78 and 6.79 appear over-inflated relative to behaviour.
- Limitations: "our primary unit of analysis were the 11 major patches"; many simultaneous changes make "precise causal identification difficult"; "alternative implementations of the Patch Severity Index ... might recover stronger relationships"; no claim of generalisation beyond this game.

## Notes

The index is a count-based measure from patch text and survey weights, not from outcomes; its validation set is eleven patches.
