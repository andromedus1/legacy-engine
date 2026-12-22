---
source_handle: mac3-bound-li-bt-cpd
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2205.12431
provenance: source-direct
substrate_confidence: source-direct
title: Detecting Abrupt Changes in Sequential Pairwise Comparison Data (Li, Wang, Rinaldo; arXiv 2205.12431v2, NeurIPS 2022)
---

# Attestation: Li, Wang, Rinaldo — change points in a Bradley-Terry-Luce model

## Summary

Read from PDF text extraction: abstract, Sections 1-6 (model, assumptions, Theorems 3.2 and 3.3, simulations, NBA application), Table 1, Table 2 header. Appendices (A.3 exploratory analysis, B proofs, simulation appendix) not read except the heading of the simulation settings. Time-varying BTL model with piecewise-constant parameters; a penalised-likelihood (l0) dynamic program ("DPLR", Algorithm 1) plus a local refinement (Algorithm 2) estimates the change points.

## Key passages

- Sec 2, eq. (2.1)-(2.2): at each time t one pair (i_t, j_t) is drawn uniformly from the edges of a connected comparison graph, independently over time, and one win/loss is observed with P(i beats j) = e^theta_i / (e^theta_i + e^theta_j), theta(t) piecewise constant. Dynamic range B bounds the parameters (eq. 2.3); minimal win probability p_lb = e^{-2B}/(1+e^{-2B}) (eq. 2.4).
- Sec 2, eq. (2.7): Delta = minimal spacing between consecutive change points; kappa = minimal jump size in l2 norm of theta.
- Sec 3, Assumption 3.1 (signal-to-noise): Delta * kappa^2 >= B_T p_lb^{-4} K |E| n d_max lambda_2(L_G)^{-2} log(Tn) (as printed after extraction; B_T a diverging sequence). Remark 2: for a complete graph this becomes Delta*kappa^2 >= B_T p_lb^{-4} K n^2 log(Tn) (3.4). Remark 3: authors argue the condition is "essentially equivalent" to the sample complexity of two-sample testing for BTL (single change point, complete graph: p_lb^{-2} n^2 log(Tn), eq. 3.5) and "conjecture" it is optimal.
- Theorem 3.2 (Algorithm 1, gamma = C_gamma p_lb^{-2}(K+1) n d_max lambda_2 log(Tn)... as printed): under Assumption 3.1, with probability at least 1 - 2(Tn)^{-2}, the estimated number of change points equals K and the localization error is bounded by C_P p_lb^{-4} K|E| n d_max kappa^{-2} lambda_2^{-2} log(Tn). Theorem 3.3 (with refinement): error bound C_R p_lb^{-2} ... without the factor K. Both are consistency statements as T grows; constants are not given numerically.
- Sec 3 after Theorem 3.2: with no change point the algorithm returns an empty set with high probability (Proposition B.6, appendix; not read).
- Sec 4, simulation design: complete comparison graph, T = (K+1)*Delta, change points at i*Delta; initial theta_i = theta_1 + (i-1)*delta with delta chosen so the maximum win probability is 0.9; three change types (I reverse, II block-reverse, III block exchange); tuning parameter gamma chosen by cross-validation (odd time indices train, even test); 100 trials per setting; comparator WBS-GLR (a wild-binary-segmentation method with 50 random intervals).
- Table 1 (100 trials each): Setting (i) n=10, K=3, Delta=500: DPLR localization error H = 9.2 (9.1), K-hat = K in 100 of 100 trials; WBS-GLR H = 15.2 (7.9), 100 of 100. Setting (ii) n=20, K=3, Delta=800: DPLR 9.0 (9.9), 100/100; WBS-GLR 240.5 (220.3), K-hat = K in 40, K-hat > K in 60. Setting (iii) n=100, K=2, Delta=1000: DPLR 13.4 (14.4), 100/100; WBS-GLR 111.9 (195.6), 79 correct, 21 over-estimated. Setting (iv) n=100, K=3, Delta=2000: DPLR 12.4 (12.1), 100/100; WBS-GLR 412.3 (495.5), 57 correct, 43 over-estimated. No setting has fewer than 500 observed comparisons between change points.
- Sec 5, NBA application: games of 24 teams founded before 1990, seasons 1980-81 to 2015-16; gamma by the same odd/even cross-validation; estimated change points are interpreted against narrative NBA history ("firmly supported by memorable facts in NBA history", Larry Bird era, Jordan's Bulls from 1991, retirement 1998, etc.); no external ground truth of change dates is used; the dataset is described as showing "strong evidence for multiple change points" in an exploratory analysis in Appendix A.3 (not read).
- Sec 1: the authors state change-point settings for pairwise comparison data "have not been considered in the literature" to their knowledge, and cite Hoehle (2010) as a numerical CUSUM study without guarantees.

## Notes for later readers

The BTL model has n free parameters, not one per pair; the guarantee is in terms of Delta (number of comparisons in a segment) and requires a connected comparison graph. The simulations use segments of 500 to 2000 comparisons.
