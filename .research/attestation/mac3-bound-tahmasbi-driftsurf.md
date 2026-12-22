---
source_handle: mac3-bound-tahmasbi-driftsurf
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2003.06508
provenance: source-direct
substrate_confidence: source-direct
title: DriftSurf: A Risk-competitive Learning Algorithm under Concept Drift (Tahmasbi, Jothimurugesan, Tirthapura, Gibbons; arXiv 2003.06508v2)
---

# Attestation: Tahmasbi et al. — a stable state, a reactive state, and a switch only if the new model wins

## Summary

Read from PDF text: abstract, introduction, algorithm overview, the risk-competitiveness definition and theorem statement, the experiment table (Table 1) and its discussion; assumptions in the appendix notation. Proofs not read.

## Key passages

- Abstract: aggressive drift detection in a stable state gives "a high detection rate, but mitigate the false positive rate of standalone drift detection via a reactive state that reacts quickly to true drifts while eliminating most false positives"; "the risk of the algorithm is competitive to an algorithm with oracle knowledge of when (abrupt) drifts occur".
- Sec 1: for plain drift detection there is "a significant cost in prediction accuracy when a false positive results in the discarding of a long-trained model and data that are still relevant"; "most drift detection tests have a user-defined parameter that governs a trade-off between the detection accuracy and speed".
- Analysis assumptions (Sec 4 and notation appendix): drifts are abrupt (change in one time step, "solely for the analysis"); statistical error bound H(n) = h n^{-alpha} with 1/2 <= alpha <= 1; convex losses with Lipschitz gradients and a strongly convex empirical risk; a bounded condition number; a fixed gradient budget per step.
- Table 1 (total average misclassification rate over time; Aware = oracle that knows drift times, DriftSurf, MDDM detector, AUE ensemble): SEA0 0.137, 0.088, 0.088, 0.094; SEA20 0.264, 0.246, 0.293, 0.247; HYPER-FAST 0.191, 0.174, 0.162, 0.179; SINE1 0.171, 0.197, 0.179, 0.211; MIXED 0.192, 0.204, 0.204, 0.211; CIRCLES 0.368, 0.371, 0.376, 0.380; COVERTYPE 0.267, 0.268, 0.313, 0.278; ELECTRICITY 0.315, 0.306, 0.341, 0.303. DriftSurf is best on "a majority" of 13 datasets; AUE is better on some (Electricity, Hyper-Slow), and the oracle Aware is not always the lowest.
- The 20% additive noise setting (SEA20) is where the detector alone (MDDM) is worse (0.293) because of false positives.

## Notes

Classification risk with large streams, not rate estimation with counts; the "reset" action is a retrain on a recent window.
