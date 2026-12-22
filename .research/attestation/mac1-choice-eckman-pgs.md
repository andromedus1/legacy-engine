---
source_handle: mac1-choice-eckman-pgs
fetched: 2026-12-20
source_url: https://eckman.engr.tamu.edu/wp-content/uploads/sites/233/2020/01/PGS-tutorial-paper.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Eckman and Henderson, Guarantees on the Probability of Good Selection (Winter Simulation Conference 2018 tutorial)

Sections read: abstract, 1 Introduction, and the opening of 2 (connections to the indifference-zone formulation). Sections 3-5 (procedures, bootstrap and Bayesian PGS, open questions) not read.

## Summary
Tutorial on ranking and selection (R&S): choosing among a finite number of alternatives whose performance is estimated with noise. It contrasts probability of correct selection (PCS) with probability of good selection (PGS: choosing an option within tolerance delta of the best) and with opportunity cost (linear loss) and ordinal criteria.

## Key passages
- Definitions: L_CS = 1{theta_D != theta_[k]}; L_GS,delta = 1{theta_D <= theta_[k] - delta}; opportunity cost L_OC = theta_[k] - theta_D, "analogous to simple regret in the pure exploration problem for multi-armed bandits".
- "Requiring that the best alternative is selected with high probability could entail detecting infinitesimal differences in the performances of alternatives", so PCS guarantees for any problem instance are uncommon; the indifference-zone approach (Bechhofer 1954) restricts the guarantee to configurations where the best is at least delta better.
- Expected opportunity cost bounds PGS only loosely via Markov's inequality: PGS >= 1 - E[L_OC]/delta.
- Authors "advocate for the cardinal criterion" (within a tolerance in the units of the objective) over ordinal top-m criteria, because it gives better control on the performance of a good alternative.
- Motivation for leniency: a simulation model is "an imprecise representation of reality", so the model's best need not be the real-world best, and small differences may not matter.
- Assumptions: R&S procedures commonly assume normal observations (approximately met by batching); multi-armed-bandit analyses assume bounded or sub-Gaussian rewards; without regularity conditions fixed-confidence guarantees "appear hopeless."
- The same guarantee appears in bandit work as "probably approximately correct" (PAC) selection.
