---
source_handle: mac2-unit-lin-elo-rcc
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2502.03998
provenance: source-direct
substrate_confidence: source-direct
title: Online Learning of Counter Categories and Ratings in PvP Games (Lin and Wu; arXiv 2502.03998v1)
---

# Attestation: Lin and Wu — Elo with learned counter categories (Elo-RCC)

## Summary

Read from PDF: abstract, introduction, background, dataset and evaluation descriptions, Tables 1-2 and the results discussion (the first six to seven pages of an eight-page paper). Extends Elo with an online expectation-maximisation update of counter-category probabilities so that scalar ratings are kept and an M x M counter table is learned match by match. Same data and evaluation protocol as the TMLR counter-table paper.

## Key passages

- Abstract (p1): scalar ratings "cannot handle complex intransitive relationships, such as counter strategies seen in Rock-Paper-Scissors"; the online method "preserv[es] the explainability of scalar ratings while addressing intransitivity" and works "particularly in scenarios without complex team compositions".
- Intro (p1): "in card games like Hearthstone, the presence of diverse deck types leads to matchups with non-transitive outcomes, making it difficult for scalar ratings to fully capture the complexity of these interactions" (an assertion of the authors, supported through the experiments on HSReplay named decks).
- Sec 2 (p2): the TMLR counter-table method "address[es] intransitive win relationships by clustering residuals from scalar rating predictions into a smaller, enumerable counter table", motivated by the cost of "constructing a pairwise N x N win rate table".
- Sec 4.1 (p5): Hearthstone: 91 named decks, 10,154,929 matches, Gold standard ranked, January 2024; Age of Empires II: 45 civilisations, 1,261,288 matches. Evaluation = classify each pair as stronger/weaker/equal against the dataset's pairwise win rate, 5-fold cross-validation.
- Table 1 (p6), test accuracy (%): Hearthstone NRT 81.2, plain Elo 74.9, mElo2 61.1, Elo (K = 0.1) 81.3, NCT(M=81) 94.8, Elo-RCC(M=81) 94.4; Age of Empires II NRT 64.5, Elo 52.4, Elo K=0.1 64.7, NCT 75.4, Elo-RCC 75.0; Advanced Combination: NCT 79.7 versus Elo-RCC 65.3. The authors note the online method is comparable to the neural one "in games without complex synergy".
- Table 2 (p6): Hearthstone M = 3, 9, 27: NCT 81.3 / 85.2 / 91.3, Elo-RCC 81.5 / 85.7 / 90.9 (test).
- Sensitivity: plain Elo's result depends on its step size K (K = 16 gave 74.9; K = 0.1 gave 81.3 on Hearthstone).
