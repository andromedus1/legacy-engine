---
source_handle: mac1-strat-balduzzi-nontransitive
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1901.08106
provenance: source-direct
substrate_confidence: source-direct
---
# Balduzzi et al., Open-ended Learning in Symmetric Zero-sum Games (ICML 2019; arXiv:1901.08106v2)

Read (PDF text extracted): abstract, introduction and the overview of contributions (first two pages). Sections on gamescapes, the algorithm and experiments were not read in detail.

## Summary
Treats a symmetric zero-sum game as a function evaluating pairs of agents and separates transitive structure (a ranking exists) from cyclic structure (rock-paper-scissors-like), then builds algorithms that grow a population of diverse agents for nontransitive games.

## Key passages
- Abstract: "If the game is approximately transitive, then self-play generates sequences of agents of increasing strength. However, nontransitive games, such as rock-paper-scissors, can exhibit strategic cycles, and there is no longer a clear objective".
- Introduction overview: "Theorem 1 decomposes any FFG [functional-form game] into a sum of transitive and cyclic components. Transitive games, and closely related monotonic games, are the natural setting for self-play, but the cyclic components, present in non-transitive games, require more sophisticated algorithms".
- Introduction: in nontransitive games "self-play cycles through agents without improving overall agent strength - simultaneously improving against one opponent and worsening against another"; performance of a single agent is "vexed", so population-level performance measures are developed.
- Evaluation is on two highly nontransitive resource-allocation games with learned agents, not on human or tournament data (per the abstract).
