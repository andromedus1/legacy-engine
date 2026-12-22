---
source_handle: mac3-grain-heo-clashroyale
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2605.21868
provenance: source-direct
substrate_confidence: source-direct
title: When to Switch, Not Just What: Transition Quality Prediction in Clash Royale (Heo and Kim; arXiv 2605.21868v1, 21 May 2026)
---

# Attestation: Heo and Kim — functional-ratio clustering of decks into strategic states

## Summary

Text extracted from the PDF; read: abstract, introduction, related work, sections 3.1-3.3 (data, strategy-state definition, player subtypes). Results sections not read. Decks are grouped into 13 "strategic states" by clustering seven structural indicators; the states are then used as origins and destinations of strategy switches. No comparison of this grouping with another grouping was found in the sections read.

## Key passages

- Abstract: "926,334 match records from 34,619 Clash Royale players"; "switching frequency is inversely associated with the win rate, with effects that vary substantially across players".
- Sec 3.2: "we performed archetype clustering using seven structural indicators, including average elixir cost, cost standard deviation, and four functional card-type ratios. After normalization with a QuantileTransformer, we applied domain-specific weights and derived 13 strategic states (k = 13, Silhouette = 0.54). High clustering stability was confirmed through repeated experiments, yielding an ARI of 0.88 and an NMI of 0.95. The resulting 13 clusters correspond to major in-game archetype categories such as Cycle, Control, and Beatdown."
- Table 1: the 13 states grouped under Cycle (3), Control (3), Beatdown (5) and Specialist (2) families.
- Sec 2: cites prior work that unsupervised trajectory clustering identifies "distinct play styles" and that "performance-based clustering studies in competitive games have shown that behavioral groups diverge markedly in their performance trajectories" (attributed to its references 7-12).
