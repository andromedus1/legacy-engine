---
source_handle: mac3-drift-li-abrupt-btl
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2205.12431
provenance: source-direct
substrate_confidence: source-direct
title: Li, Wang, Rinaldo, Detecting Abrupt Changes in Sequential Pairwise Comparison Data (NeurIPS 2022; arXiv 2205.12431)
---

# Attestation: Li, Wang, Rinaldo — change points in Bradley-Terry-Luce data

## Summary

Read from PDF text: abstract, introduction, model setup (section 2, eq 2.2 to 2.5), the NBA application (section 5) and its pointer to the appendix tables; the consistency theorems and proofs were not read. Models a high-dimensional Bradley-Terry-Luce process whose parameter vector is piecewise constant in time and localises the change points by dynamic programming.

## Key passages

- Abstract: "In applications in which the comparison outcomes are observed as a time series, it is often the case that data are non-stationary, in the sense that the true underlying ranking changes over time." The method "can consistently estimate the unknown locations of the change points"; consistency rates "depend explicitly on the model parameters, the temporal spacing between two consecutive change points and the magnitude of the change".
- Sec 2: the parameter vector is for all items at once at each time; the comparison graph is a connected random graph and a lower bound p_lb on the smallest winning probability is tracked, because a small p_lb "is known to lead to non-existence of the MLE".
- Sec 4 and Table 1: the dynamic-programming method (DPLR) localises more accurately than WBS-GLR "with similar running time" on simulated data {numbers not read}.
- Sec 5 (NBA, 24 teams founded before 1990, seasons 1980-81 to 2015-16): odd time indices used as training data and even as test data, with cross-validation to choose the tuning parameter; the estimated change points are interpreted against remembered facts of NBA history (the authors name the Bulls dynasty from 1991).
- The model has no component that restricts a change to a subset of items; every item's score may change at a change point. {inferred: from the model statement}
