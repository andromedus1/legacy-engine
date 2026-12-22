---
source_handle: mac2-unit-herbrich-trueskill
fetched: 2026-12-20
source_url: https://papers.nips.cc/paper_files/paper/2006/file/f44ee263952e65b3610b8ba51229d1f9-Paper.pdf
provenance: source-direct
substrate_confidence: source-direct
title: TrueSkill(TM) — A Bayesian Skill Rating System (Herbrich, Minka, Graepel; NIPS paper PDF)
---

# Attestation: Herbrich, Minka, Graepel — TrueSkill

## Summary

Text recovered from the PDF (the embedded font needed a glyph-code decode; reading was complete through the experiments, match-quality and conclusion sections, with some letter-spacing noise). TrueSkill is presented as a Bayesian generalisation of Elo: each player's skill is a Gaussian belief (mean and variance) updated by approximate message passing on a factor graph; it handles draws explicitly, any number of teams, and infers individual skill from team results. Evaluated on game outcomes from the Halo 2 beta test (Bungie), by the system's own authors.

## Key passages

- Abstract (p1): "a new Bayesian skill rating system which can be viewed as a generalisation of the Elo system used in Chess. The new system tracks the uncertainty about player skills, explicitly models draws, can deal with any number of competing entities and can infer individual skills from team results."
- Sec 1 (p1-2): the Elo model: performance normally distributed around skill with fixed variance; the probability player 1 wins is Phi((s1 - s2)/(sqrt(2) beta)); the linearised update is s1 += y * Delta with a K-factor-like weight.
- Sec 4.1 (p6): Halo 2 beta data with four game types (free for all 8 players; small teams 4 vs 4; head to head 1 vs 1; large teams 8 vs 8); draw margin set from the empirical draw fraction; Elo compared with a Gaussian performance distribution and weight 0.07 (K-factor 24); team games handled for Elo by a "duelling heuristic".
- Predictive performance table (p6): prediction error (fraction of teams predicted in the wrong order) Elo versus TrueSkill: free for all 32.14% vs 30.82%; small teams 34.92% vs 35.23%; head to head 33.24% vs 32.44%; large teams 39.49% vs 38.15%. The authors state the measure "is difficult to interpret ... the smallest achievable prediction error could be as big as 50%" and so ran a "challenge" on the 20% of games each system judged tightest: Elo 38.30% / 42.55% / 40.57% / 44.12% versus TrueSkill 35.64% / 37.17% / 30.83% / 29.94%.
- p7: match-quality and "win probability" experiments (players with very few games got mostly fair matches under TrueSkill; the system fails in small-team capture-the-flag games, "possibly due to the violation of the additive team performance model"); convergence plots show TrueSkill "automatically chooses the correct learning rate" per player.
- The study is by the system's authors on one data set; no independent replication is in this paper.
