---
source_handle: mac3-bound-kica-lol-patches
fetched: 2026-12-21
source_url: https://web.cs.wpi.edu/~claypool/papers/lol-crawler/paper.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Nerfs, Buffs and Bugs - Analysis of the Impact of Patching on League of Legends (Kica, La Manna, O'Donnell, Paolillo, Claypool)
---

# Attestation: Kica et al. — patch taxonomy and champion win rates (full-text extension)

## Summary

Extends msa-temporal-lol-patch-claypool (snippet only). Read now from the PDF: abstract, introduction, Sections on patch data and game data, correlation analysis (Figures 7-8 text), conclusion. Figures not inspected.

## Key passages

- Abstract: "over 160 patches with over 7700 changes", classified by "a novel taxonomy"; game statistics from "over 11,000 players in over 465,000 games"; "Riot patches LoL gameplay an average of twice each day"; "Patches tend to keep all player-chosen champions close to a win rate of 50%"; "While most patch gameplay changes can be categorized and even quantified numerically, the impact of combined changes are not always straightforward and interpretation of patch text is required".
- Conclusion: 128 unique champions; "champions with win rates further from 50% are patched most, with buffs used to increase a champion's win rate or nerfs used to decrease it" (a best-fit quadratic of number of changes against win rate, computed on win rate after the patch).
- Outliers (Sec V): a champion with 8 buffs had a win-rate decrease of 29.5% in one patch (the authors attribute it to an influx of players new to the champion as pick rate doubled from 0.5% to 1%); another champion with three unambiguous nerfs had a win rate rise of 4.9% which the authors attribute "most likely" to changes to other champions.
- Game data before Season 4 is incomplete (footnote 8).

## Notes

A count of patch-note changes per champion is not shown to predict the direction of the win-rate change in the cases the authors examine.
