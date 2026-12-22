---
source_handle: mac2-pair-davenport-onebit
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1209.3672
provenance: source-direct
substrate_confidence: source-direct
---
# Davenport, Plan, van den Berg, Wootters — 1-Bit Matrix Completion (arXiv:1209.3672v3)

Sections read in extracted text: abstract, 1 (introduction), 2 (model, approximately low rank), 3.1-3.3 (Theorems 1-2 and remarks), start of 3.4 (lower bounds), 4 (experiments, MovieLens table), 5 Discussion. Proofs (appendix) not read.

## Summary
Theory for recovering a low-rank matrix of parameters from single-bit observations, each entry observed with a sign drawn from a link function (logistic or probit) of the entry. Observation positions are sampled at random.

## Key passages
- Abstract / intro: "O(rd) binary observations are sufficient to accurately recover a d x d, rank-r matrix by convex programming"; typical noiseless results need "O(rd polylog(d)) randomly chosen entries".
- Sec 2.1: Omega follows a binomial model, "each entry (i,j) is included in Omega with probability n/(d1 d2), independently"; Y_ij = +1 with probability f(M_ij).
- Sec 2.2: assumption ||M||_* <= alpha sqrt(r d1 d2) and ||M||_inf <= alpha; the bound on entries "essentially means that the probability of seeing a +1 or -1 does not depend on the dimension" and is a non-"spikiness" condition.
- Theorem 1: with probability at least 1 - C1/(d1+d2), (1/(d1 d2)) ||M-hat - M||_F^2 <= C_alpha sqrt(r(d1+d2)/n) when n >= (d1+d2) log(d1 d2); constants L_alpha and beta_alpha depend on the flatness of the link on [-alpha, alpha]; for the logistic model beta_alpha is about e^alpha. Lower bounds (Theorems 3-5) show near-optimality.
- Sec 4: on MovieLens 100k, the one-bit method predicted above/below-average status with 73% accuracy against 60% for a standard nuclear-norm completion given the raw 1-5 ratings; error in synthetic runs decays roughly as n^{-1/2}.
- The matrix considered is a general d1 x d2 matrix; skew-symmetry is not treated.
