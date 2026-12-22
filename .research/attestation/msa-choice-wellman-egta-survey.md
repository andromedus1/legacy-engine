---
source_handle: msa-choice-wellman-egta-survey
fetched: 2026-12-19
source_url: https://ar5iv.labs.arxiv.org/html/2403.04018
provenance: source-direct
substrate_confidence: search-summary
---
# Wellman, Tuyls, Greenwald — Empirical Game-Theoretic Analysis: A Survey (arXiv 2403.04018; JAIR 2025)

Substrate note: first ~100k of ~221k characters read via tool-processed extract; sections 6 (statistical reasoning) and 7 (strategy exploration) not seen.

## Summary
Survey of EGTA, in which a game model is induced from simulation data and analysed with game-theoretic solution concepts.

## Key passages (section anchors)
- Sec 1: payoffs "are induced from noisy and/or sparse simulation data"; the empirical game "departs in important ways" from the underlying game.
- Sec 3.2: each run yields "a noisy sample of the payoff vector"; default estimator is the sample average. Footnote 8 (Sec 5): evaluated/unevaluated binary is "overly coarse" since profiles can be evaluated to varying accuracy; fuller statistical treatment deferred to Sec 6.
- Sec 2.2.4: Nash equilibrium is "By far the most commonly employed solution concept in EGTA"; choice of concept "generally orthogonal" to data source. Sec 2.2.1: regret measures gain from unilateral deviation; epsilon-Nash bounds it.
- Sec 3.4: strategies can be ranked by NE-regret; Nash-averaging "technically equivalent to ranking by NE-regret"; α-Rank used for evaluating learning strategies; except in zero-sum games, worst-case assumptions "do not capture the interests of other players."
- Sec 4.3: Nash equilibria hard to compute in general-sum games and non-uniqueness "leads to an equilibrium selection problem"; stochastically stable distribution is unique and tractable.
- Sec 4.4: replicator dynamics "may cycle or otherwise fail to converge".
- Sec 5.1: minimum-regret-first search "identifies and confirms low-regret profiles after exploring only a small fraction" of the profile space.
- Introduction: PSRO "today is one of the most popular approaches to EGTA."
