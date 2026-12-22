---
source_handle: mac1-obs-ramos-pokemon-provenance
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2607.08692
provenance: source-direct
substrate_confidence: source-direct
---
# Ramos & Soria — From Rules to Nash Equilibria: A Lean 4 Case Study in Game-Theoretic Analysis of a Competitive Trading Card Game (arXiv:2607.08692), full-text read of the data-provenance, sensitivity and limitations passages

Read from extracted full text: abstract, the sensitivity-analysis description, the "Data Provenance" subsection and the threats/limitations passage on skill confounding and archetype reclassification. Lean proof sections were not read.

## Summary
A Pokémon TCG metagame analysis over a published matchup matrix, with a stated provenance limit and two explicit sensitivity analyses (resampling matchup cells from Wilson intervals; bounding a uniform skill-bias correction) in place of any correction for how results are published.

## Key passages
- Data (abstract): Trainer Hill data, January-February 2026, "50+ player events", 14 archetypes and their full pairwise matchup matrix.
- Provenance (s III.C): "the matrix itself is sourced from Trainer Hill, a third-party platform aggregating results from Limitless TCG tournaments. Potential biases include self-selection in result reporting, platform-specific effects (e.g., online vs. in-person play), and the exclusion of tournaments with fewer than 50 players. We treat it as an empirical input parameter ... the pipeline transforms data faithfully, but does not vouch for the data's ultimate accuracy."
- Resampling sensitivity (preceding methods subsection): "samples each matchup cell from its Wilson interval and recomputes the Nash equilibrium. While the exact support set is fragile (recovered in only 2.1% of iterations), the core trio ... appear in nearly every resampled equilibrium, and Dragapult receives zero Nash weight in 77.9% of iterations".
- Bounded confound (limitations): "Dragapult would need a uniform skill-bias correction of at least 3.4pp across all matchups to reach 50% expected WR, and 6.1pp to match Grimmsnarl"; the authors judge a larger uniform skill deficit implausible "based on competitive experience and available tournament analytics" (a stated judgement, not a measurement).
- Reclassification band (s on archetype grouping): enumerating every defensible reassignment of borderline decks places an alignment rate "between 70.6% and 87.5%, with the 83.3% point estimate near the top of that band".
- Scope within the passages read: selection in reporting is named as a potential bias and the matrix is treated as an input; no correction or bound for how results come to be published was found in the passages read.
