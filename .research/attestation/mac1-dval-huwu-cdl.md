---
source_handle: mac1-dval-huwu-cdl
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2404.13503
provenance: source-direct
substrate_confidence: source-direct
title: Calibration Error for Decision Making (Hu & Wu, arXiv v5; FOCS 2024)
---

# Attestation: Calibration Error for Decision Making (Hu & Wu, arXiv v5; FOCS 2024)

## Summary

Read the abstract and introduction (sections 1 and 1.1 with Examples 1.1 and 1.2 and Figure 1) from the PDF; proofs and the online-calibration algorithm were not read. Defines the Calibration Decision Loss (CDL): the largest improvement in decision payoff obtainable by recalibrating predictions, over all payoff-bounded decision tasks. Shows by example that expected calibration error (ECE) can be positive while the payoff loss for a given decision task is zero, because the action does not change when predictions are recalibrated. Theoretical; no tournament, sport or game data.

## Key passages

- Abstract: 'the Calibration Decision Loss (CDL), defined as the maximum improvement in decision payoff obtained by calibrating the predictions, where the maximum is over all payoff-bounded decision tasks ... We show separations between CDL and existing calibration error metrics, including ... ECE.'
- Section 1.1: 'Our main result reveals a fundamental gap between ECE and the value of calibration for decision making. In fact, ECE overestimates the decision loss from miscalibration.'
- Example 1.1 and Figure 1: predictions 0.4 occur with empirical frequency 0.2 and 0.6 with 0.8; ECE is 0.2, 'However, the decision maker's payoff loss from this miscalibration is actually 0 ... because the decision maker would take the same actions even if the predictions are recalibrated' (threshold 0.5).
- Section 1: 'the value of predictions is quantified by the payoff from decision making'; the decision maker 'best responds to the prediction as if the predictions were correct'.
