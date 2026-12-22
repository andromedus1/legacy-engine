---
source_handle: mac3-drift-bong-nonparam-dbt
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2003.00083
provenance: source-direct
substrate_confidence: source-direct
title: Bong, Li, Shrotriya, Rinaldo, Nonparametric Estimation in the Dynamic Bradley-Terry Model (AISTATS 2020; arXiv 2003.00083)
---

# Attestation: Bong et al. — kernel-smoothed dynamic Bradley-Terry

## Summary

Read from PDF text: abstract, introduction, section 2.2 on the kernel estimator, section 6 experiments (Tables 1 and 2, Remarks 5 and 6), the start of section 7 (NFL); the theory sections (oracle bounds) and appendix were not read. The method smooths the observed comparisons over time with a kernel of bandwidth h before fitting a Bradley-Terry model, so the "window" is a kernel whose width is chosen by cross-validation.

## Key passages

- Abstract: the estimator "relies on kernel smoothing to pre-process the pairwise comparisons over time and is applicable in sparse settings where the Bradley-Terry may not be fit"; oracle bounds are derived "in the model-agnostic setting where the Bradley-Terry model is not necessarily the true data generating process".
- Sec 6.1 (Table 1, 20 repeats, sparse simulated data): rank difference to the true ranking 3.75 for win rate, 3.75 for "Original BT", 2.29 for dynamic BT; leave-one-out win/loss error 0.44, 0.37, 0.37; leave-one-out negative log-likelihood 0.56 for original BT and 0.55 for dynamic BT. "Original BT" is the static model fitted at each time point; no fixed-window or decay baseline.
- Sec 6.2 (Table 2, model-agnostic, M = 50 time points, N = 50 items, [p_l, p_u] = [0.05, 0.95], n_ij(t) = 1): rank difference 10.68 (win rate), 10.70 (original BT), 5.48 (dynamic BT); leave-one-out error 0.49 in all three; leave-one-out negative log-likelihood 0.71 (original BT) and 0.68 (dynamic BT). The win/loss error is equal for all three methods.
- Remark 5: with few comparisons per time point "Condition 4.1 can fail to hold at some time points, whence the MLE does not exist; ... even when the MLE exists, it can fluctuate significantly over time". Remark 6: the smoother "may fail to capture some changes in rankings, especially when these changes are relatively small".
- Sec 7 and appendix 9.2: NFL data used as an application; kernel bandwidth chosen by cross-validation on negative log-likelihood (best bandwidth h* = 0.03 in the appendix example) {not further read}.
- All comparisons are against per-time-point estimators on simulated data; the only real-data use is NFL ranking.
