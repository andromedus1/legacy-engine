---
source_handle: mac3-bound-bong-dynamic-bt
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2003.00083
provenance: source-direct
substrate_confidence: source-direct
title: Nonparametric Estimation in the Dynamic Bradley-Terry Model (Bong, Li, Shrotriya, Rinaldo; AISTATS 2020; arXiv 2003.00083)
---

# Attestation: Bong et al. — kernel-smoothed time-varying Bradley-Terry

## Summary

Read from PDF text: abstract, Sections 2 (model, bandwidth), the sparse-data remark, Section 6 (experiments, Tables 1-2, Remarks 5-6), start of Section 7 (NFL). Theorems and appendix not read, except the appendix heading on bandwidth tuning. A kernel-weighted maximum likelihood estimator of smoothly time-varying Bradley-Terry parameters; bandwidth h chosen by leave-one-out cross-validation.

## Key passages

- Sec 1-2: the static Bradley-Terry MLE can fail to exist or be unstable when data are very sparse in time ("only one match" at a time point); bandwidth h controls how much neighbouring times contribute; as h grows the estimate reduces to the static model.
- Sec 6.1 design: Bradley-Terry is the true model; strengths are Gaussian-process paths; N = 50 teams, M = 50 time points, n_ij(t) = 1 (one comparison per pair per time point); 20 repeats. Table 1: rank difference (average absolute difference between estimated and true ranks) is 3.75 for raw win rate and 3.75 for the original (static) BT estimate against 2.29 for dynamic BT; leave-one-out predicted-win error 0.44 (win rate), 0.37 (static BT), 0.37 (dynamic BT); leave-one-out negative log-likelihood 0.56 (static BT) against 0.55 (dynamic BT).
- Sec 6.2 (model-agnostic, win probabilities from a Gaussian process, same N, M, n_ij(t) = 1): Table 2 rank difference 10.68 (win rate), 10.70 (static BT), 5.48 (dynamic BT); LOO error 0.49 for all three; negative log-likelihood 0.71 against 0.68.
- Remark 5: with few comparisons per time point the static MLE "can fluctuate significantly over time". Remark 6: the method "may fail to capture some changes in rankings, especially when these changes are relatively small", whereas win rate and static BT "appear to miss some true ranking changes while returning many false change points".
- Sec 7: NFL 2011-2015 (32 teams per season); season-end top-10 lists match 6 to 10 of the top 10 of an openly available NFL Elo series; no head-to-head accuracy table against Elo in the parts read.

## Notes

The smooth-change model has no abrupt-change component; the study's comparison is among estimators of the path, not of boundary detectors.
