---
source_handle: mac2-unit-lin-counter-tables
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2408.17180
provenance: source-direct
substrate_confidence: source-direct
title: Identifying and Clustering Counter Relationships of Team Compositions in PvP Games for Efficient Balance Analysis (Lin, Shih, Kuo, Chen, Chen, Chiu, Wu; TMLR 09/2024; arXiv 2408.17180)
---

# Attestation: Lin et al. — Bradley-Terry strength plus a clustered counter table, on decks and civilisations

## Summary

Read from PDF: abstract, introduction, sections 4.1 (datasets) to 4.4 (tabular baselines), the start of section 5 (balance measures). Appendices and sections 2-3 (formal definitions of the vector-quantisation training) not read. The method (Neural Rating Table, NRT) fits a Bradley-Terry strength per composition through a Siamese network; the Neural Counter Table (NCT) clusters the residuals between observed win values and the Bradley-Terry prediction into M counter categories with an M x M table. Evaluated on synthetic games and four real games, including 91 named Hearthstone decks (10,154,929 matches from HSReplay, Gold rank, standard) and 45 Age of Empires II civilisations (1,261,288 matches).

## Key passages

- Abstract (p1): rating by Bradley-Terry plus "counter relationship approximations via vector quantization"; "The accuracy of the observed strength relations in these games is comparable to traditional pairwise win value predictions, while also offering a more manageable complexity".
- Introduction (p2): "a single scalar strength often fails to provide precise predictions due to players potentially altering their playstyle under different states ... or the inherent intransitivity present in competitive scenarios ... Accurate predictions often consider cyclic dominance, such as the Rock-Paper-Scissors dynamic, which the Bradley-Terry model does not capture."; space for strength relations falls from O(N^2) to O(N + M^2) (p2-3).
- Sec 4.2 (p10): evaluation is a classification of "weaker / same / stronger" for each pair, with ground truth taken from "the average pairwise win value in the dataset" and a +/-0.1% band for "same"; 5-fold cross-validation; methods: WinValue (a composition's overall win value, compared between the two compositions), PairWin (direct pairwise win value; "If we have sufficient match results, this method represents the upper bound of strength relation accuracy"), BT (linear Bradley-Terry), NRT (non-linear Bradley-Terry), NCT.
- Table 1 (p11), testing accuracy (%) WinValue / PairWin / BT / NRT / NCT(M=81): Hearthstone 80.9 / 95.4 / 81.1 / 81.2 / 94.8; Age of Empires II 64.5 / 75.7 / 64.5 / 64.5 / 75.4; Rock-Paper-Scissors 51.1 / 100 / 51.1 / 51.1 / 100; Advanced Combination 56.5 / 79.1 / 57.5 / 56.5 / 79.7; Simple Combination 64.7 / 61.8 / 65.5 / 64.9 / 63.9; Brawl Stars 79.7 / 82.4 / 53.0 / 82.8 / 83.4; League of Legends 51.1 / 50.9 / 53.6 / 51.1 / 51.0.
- Table 2 (p12): Hearthstone test accuracy with counter-table size M = 3, 9, 27, 81: 81.3, 85.2, 91.3, 94.8; "we can use the difference in accuracy between PairWin and NRT to identify the magnitude of counter relationships in the game, as these are cases that a single scalar rating system cannot handle."
- p12: where training and testing accuracy diverge (League of Legends) "it suggests the need for more match results to generalize the known strength relations to unknown scenarios."
- Sec 4.4, Table 5 (p13-14): tabular versions (no generalisation to unseen pairs; unseen pairs scored as wrong): tabular PairWin test accuracy Hearthstone 95.0 but Brawl Stars 69.3 and League of Legends 0; Simple Combination 6.5 and Advanced Combination 8.2; tabular Elo on Hearthstone 74.9 and mElo2 61.1 (test). Authors: tabular methods "do not have generalizability and may fall into severe overfitting".
- Caveat visible in the protocol: in the Hearthstone data (about 10.2 million matches for 91 decks) pairs are densely observed, and the evaluation label is itself the dataset's average pairwise win value rather than later matches.
