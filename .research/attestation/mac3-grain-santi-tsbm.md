---
source_handle: mac3-grain-santi-tsbm
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2606.22148
provenance: source-direct
substrate_confidence: source-direct
title: Ordering Stochastic Block Models via prior transitivity (Santi, Friel, De Blasi; arXiv 2606.22148, 23 Jun 2026)
---

# Attestation: Santi, Friel, De Blasi — ordered blocks against an unconstrained degree-corrected block model

## Summary

Text extracted from the PDF; read: abstract, introduction, section 4.1, section 5 (simulation, Tables 1-2) and the first part of section 6 (Tables 3-4). Appendices and the model derivation not read in full. Compares two order-restricted block models (weak and strong stochastic transitivity) against the unconstrained degree-corrected stochastic block model (DC-SBM) on simulated networks and six small real directed networks.

## Key passages

- Abstract: "Simulation studies show that order-constrained priors improve prediction and partition recovery, especially in sparse networks. Across six empirical directed networks, the TSBM improves predictive performance in four cases". "The results also identify cases, such as nearly deterministic dominance networks or non-transitive citation networks, where imposing ordered blocks can harm prediction."
- Sec 4.1: model choice by leave-one-out expected log predictive density over dyads, Pareto-smoothed importance sampling; LOOIC = -2 ELPD.
- Sec 5.2, Table 1-2 (K* = 8): sparse, weak signal (kappa* 0.75, psi* 0.2): mean variation-of-information partition distance SST-generated data: WST 1.57, SST 1.61, DC-SBM 2.15; WST-generated: 1.70, 1.64, 2.25. LOOIC SST-generated: WST 5431, SST 5425, DC-SBM 5515 (paired difference 90.1 +/- 54.1). Dense, strong signal (kappa* 6.0, psi* 1.3): all three models recover the partition (VI 0.00 to 0.12). "nrep = 5" replicates per scenario, 36 scenarios per regime, 10,000 MCMC iterations.
- Sec 5.2 point (iii): "networks are generated with no global hierarchy at the block level, meaning with cycles built in. This is a misspecified scenario for the TSBM. The DC-SBM has a clear predictive advantage there and recovers the latent partition perfectly, while the two TSBM variants fail."
- Sec 6 Table 3: six networks, n nodes: bighorn sheep 28, spotted hyenas 35, mountain goats 45, statistics journal citations 47, Japanese macaques 62, Illinois high-school friendships 70.
- Sec 6 text: "The TSBMs perform best on four networks: SST on sheep, goats and high school, and WST on hyenas. The DC-SBM performs best on citations and macaques, although in the citation network it is not statistically different from WST." Macaques: reversals so few that the hierarchy is "almost perfect". Citations: "stochastic transitivity is not strongly supported by cross-journal citation patterns". Also a model with fewer backward edges "may still generate block-level cycles" (hyena network DC-SBM).
- Sec 1.1 (related work): "Recent work has extended Bradley-Terry and Plackett-Luce models to include a block structure (Pearce and Erosheva, 2025; Santi and Friel, 2025; Morel-Balbi and Kirkley, 2026) ... See also an antecedent of these papers (Basini et al., 2023) in the context of football modelling." The reference list gives Morel-Balbi and Kirkley as "Estimation of Partial Rankings from Sparse, Noisy Comparisons", Communications Physics 9.30, and Pearce and Erosheva as Psychometrika 90.3, 904-931.
