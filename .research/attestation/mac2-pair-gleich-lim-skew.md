---
source_handle: mac2-pair-gleich-lim-skew
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1102.4821
provenance: source-direct
substrate_confidence: source-direct
---
# Gleich and Lim — Rank Aggregation via Nuclear Norm Minimization (KDD 2011; arXiv:1102.4821)

Sections read in extracted text: abstract, 1-2 (framing, rank-2 view), 5 (recovery result: Theorems 4-5 with the coherence calculation), 6.1-6.3 (recovery experiments, synthetic, Netflix). SVP algorithm details skimmed.

## Summary
A rank aggregation is treated as a partially filled skew-symmetric matrix Y = s e^T - e s^T built from a score vector s; this matrix has rank 2, and matrix completion (singular value projection / nuclear norm) recovers the scores from sampled entries. The target is a transitive ranking, not a cyclic structure.

## Key passages
- Sec 2: the natural target is a rank-2 factorisation of Y (a skew-symmetric matrix has even rank).
- Sec 5 Theorem 5 (noiseless, via Gross 2010): recovery with probability at least 1 - n^-beta from a random set of size O(2 n nu (1+beta)(log n)^2), where nu = max((n theta + 1)/4, n rho^2) depends on the spread of the scores; "this theorem provides little practical benefit unless both theta and rho are O(1/n), which occurs when s is nearly uniform". The authors "view the following theorem as providing intuition for the noisy problem" and treat the noiseless case only.
- Sec 6.1: n = 100 items; "once the number of samples is about 6 n log n, the correct s is recovered in nearly all the 50 trials" (noiseless); with Gaussian noise the order of the score vector is recovered at moderate noise "when the number of samples is larger than 6 n log n".
- Sec 6.3 Netflix: excluding comparisons backed by few raters "leads to overfitting in the svp residual"; the authors caution that the minimum-support parameter c "should be done with care and good checks on the residual norms"; rank-2 relative residual 0.2838 vs 0.2514 at rank 4 for one construction.
