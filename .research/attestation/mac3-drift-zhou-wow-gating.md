---
source_handle: mac3-drift-zhou-wow-gating
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2510.05085
provenance: source-direct
substrate_confidence: source-direct
title: Zhou, Gao, Fu, Xu, WAIC-Optimized Weight Gating for Mixture Priors in External Data Borrowing (arXiv 2510.05085v2, June 2026)
---

# Attestation: Zhou et al. — gating before borrowing

## Summary

Read from PDF text: abstract, introduction, section 2 (mixture-prior framework and the illustrative example's framing), section 5 (simulation design and results text); proofs, the real-data example and supplement not read. Proposes a gate based on the widely applicable information criterion (WAIC) that decides whether external data may be borrowed at all, before a downstream fixed- or adaptive-weight mixture prior sets the amount. A proposal paper with the authors' own simulations.

## Key passages

- Abstract: existing mixture-prior methods "often presume borrowing without rigorously assessing whether external information is appropriate to incorporate. When external and concurrent data are discordant, excessive borrowing can bias estimation and lead to misleading conclusions."
- Sec 1: existing adaptive methods "primarily focus on adjusting the amount of borrowing after external information has entered the mixture-prior framework, rather than first evaluating whether its inclusion improves estimation or predictive performance"; WOW "separates borrowing eligibility from borrowing magnitude".
- Sec 2: the authors present "an illustrative example highlighting how adaptive weighting methods can still lead to overly aggressive borrowing under prior-data conflict"; the methods named are PIP, SAM and EB-rMAP (adaptive) and Mix50 (fixed weight 0.5).
- Sec 5.1 design: binary endpoint; concurrent control n = 150 with 2:1 randomisation (treatment n = 300); historical control rate fixed at 0.3; historical sample sizes 150, 600 and 1500; concurrent rate varied from 0.1 to 0.5; 2000 replicates per setting; benchmarks "no borrowing (NP) and test-then-pool (TTP)".
- Sec 5.2 results text: "Non-gated methods generally exhibit larger relative bias as theta departs from theta_h, particularly in moderate-conflict regions where borrowing remains non-negligible despite increasing incompatibility"; "The benefit of WOW gating becomes more pronounced as n_h increases"; gated methods "reduce MSE under prior-data conflict while maintaining comparable performance when theta is close to theta_h". Figures 3 and 4 carry the numbers and were not transcribed.
- Independence: the authors propose and evaluate their own method; the claims about other methods' over-borrowing are the authors' simulations.
