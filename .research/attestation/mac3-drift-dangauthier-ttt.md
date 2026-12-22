---
source_handle: mac3-drift-dangauthier-ttt
fetched: 2026-12-21
source_url: https://microsoft.com/en-us/research/wp-content/uploads/2008/01/NIPS2007_0931.pdf
provenance: source-direct
substrate_confidence: search-summary
title: Dangauthier, Herbrich, Minka, Graepel, TrueSkill Through Time: Revisiting the History of Chess (NIPS 2007)
---

# Attestation: Dangauthier et al. — smoothing versus filtering of skill

## Summary

Read from PDF text: abstract and introduction (pages 1 to 2) only. The factor-graph, inference and chess-analysis sections were not read. Included for its statement of the difference between filtering and smoothing in rating systems.

## Key passages

- Abstract: "We extend the Bayesian skill rating system TrueSkill to infer entire time series of skills of players by smoothing through time instead of filtering. The skill of each participating player, say, every year is represented by a latent skill variable which is affected by the relevant game outcomes that year, and coupled with the skill variables of the previous and subsequent year."
- Intro: "skill rating systems have traditionally been designed as filters that combine a new game outcome with knowledge about a player's skill from the past to obtain a new estimate. In contrast, when taking a historical view we would like to infer the skill of a player at a given point in the past when both their past as well as their future achievements are known."
- Intro gives the linearised Elo update with a "K factor" weighting new evidence against the old estimate.
- Abstract finding: modelling a player's "ability to force a draw provides significantly better predictive power" (a draw-margin result, not a drift result).
