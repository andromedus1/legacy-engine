---
source_handle: mac1-dval-pokemon-nash
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2607.08692
provenance: source-direct
substrate_confidence: source-direct
title: From Rules to Nash Equilibria: A Lean 4 Case Study in Game-Theoretic Analysis of a Competitive Trading Card Game (Ramos & Soria)
---

# Attestation: From Rules to Nash Equilibria: A Lean 4 Case Study in Game-Theoretic Analysis of a Competitive Trading Card Game (Ramos & Soria)

## Summary

Read the abstract, introduction, section VI (uncertainty and sensitivity, data provenance), section VII (Nash equilibrium, robustness of the Dragapult exclusion, the one-day predictive check) and the discussion of the 'suboptimal' qualification, from the PDF text. Uses a 14-archetype pairwise matchup matrix from Trainer Hill data (January-February 2026, events of 50+ players). Reports Wilson intervals per cell, then a 10,000-iteration resampling in which each cell is drawn from its Wilson interval and the equilibrium is recomputed. Reports which decks recur across resampled equilibria. A separate preliminary predictive check compares three directional predictions with trend data one day later. The authors say the paper is a methodological case study.

## Key passages

- Abstract: 'A 10,000-iteration sensitivity analysis confirms qualitative stability: core support decks appear in >96% of resampled equilibria.'
- Section VI.B: 'While the exact support set is fragile (recovered in only 2.1% of iterations), the core trio of Grimmsnarl (96.5% inclusion), Mega Absol (97.3%), and Raging Bolt (98.3%) appear in nearly every resampled equilibrium, and Dragapult receives zero Nash weight in 77.9% of iterations (Table II).'
- Section VI.B: Wilson intervals are about 1.8 percentage points for a 2,845-game cell and 9 points for cells of about 100 games, and 'are not propagated through the Nash equilibrium linear program; the sensitivity analysis below addresses equilibrium-level robustness separately.'
- Section VI.C: the matrix is third-party aggregated; 'Potential biases include self-selection in result reporting, platform-specific effects (e.g., online vs. in-person play), and the exclusion of tournaments with fewer than 50 players.'
- Section VII: 'The converse caveat is equally important: the exact composition of the remaining support is not robust'; a small entrywise perturbation can change which decks appear. 'Point-estimate support membership and perturbation-stable exclusion are distinct claims'.
- Section VII (predictive check): 'two of three directional predictions were confirmed against Trainer Hill trend data one day after the analysis window'; Grimmsnarl 'showed downward trending despite highest fitness', attributed to Mega Absol's rise.
- Discussion: 'suboptimal' means below-equilibrium expected win rate against the modelled field, 'not that choosing Dragapult is irrational'; the payoff model omits Swiss-format consistency incentives and pilot familiarity.
