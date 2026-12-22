---
source_handle: mac2-unit-glickman-glicko2
fetched: 2026-12-20
source_url: http://www.glicko.net/glicko/glicko2.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Example of the Glicko-2 system (Glickman, March 22, 2022 version)
---

# Attestation: Glickman — Example of the Glicko-2 system

## Summary

First two of six pages read in full (definitions, guidance on rating periods and the system constant, steps 1 to 4); later steps (iterative volatility solution) not read in detail.

## Key passages

- p1: "Every player in the Glicko-2 system has a rating, r, a rating deviation, RD, and a rating volatility sigma"; volatility "is high when a player has erratic performances ... and low when the player performs at a consistent level"; the 95% interval uses RD and "The volatility measure does not appear in the calculation of this interval."
- p1: "The Glicko-2 system works best when the number of games in a rating period is moderate to large, say an average of at least 10-15 games per player in a rating period."
- p1-2: the system constant tau constrains volatility change; "Reasonable choices are between 0.3 and 1.2, though the system should be tested to decide which value results in greatest predictive accuracy"; smaller tau (as low as 0.2) prevents large rating changes after very improbable results.
- p2: an unrated player starts at rating 1500, RD 350, volatility 0.06 ("this value depends on the particular application").
