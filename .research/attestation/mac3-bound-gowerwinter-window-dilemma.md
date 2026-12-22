---
source_handle: mac3-bound-gowerwinter-window-dilemma
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2602.06456
provenance: source-direct
substrate_confidence: source-direct
title: The Window Dilemma: Why Concept Drift Detection is Ill-Posed (Gower-Winter, Groen, Krempl; arXiv 2602.06456)
---

# Attestation: Gower-Winter et al. — full-text extension

## Summary

Extends msa-temporal-window-dilemma (abstract-level). Read now from PDF text: abstract, Section 3 (the window dilemma), the detectability discussion, Section 5 (experiments, Tables 1-2) and conclusions; appendices A and B partly (dataset reset/retrain schedule). 

## Key passages

- Sec 3: a drift detector compares windows W(i,k) and W(k,j); "selecting the right k is unlikely without access to the underlying data generating processes"; in practice a window is "simply subdivided in half or an adaptive windowing technique"; "any conclusions drawn from drift detection or analysis are conditioned on the instances selected and how they are partitioned, not necessarily the underlying data generating process."
- Sec 3 (detectability): persistence, sample size and sample rate; "a concept with a low sample rate may be fundamentally undetectable (this is known as blip drift)"; "it is not clear how useful such ideas are without access to the ground truth drift labels."
- Sec 5 design: 11 real benchmark streams (labelled EL, FC, IA, II, KS, LX, MR, NW, OZ, RT, YG; 1,600 to 581,012 samples), no synthetic data; detectors DDM, ADWIN, D3 (two variants), IBDD each paired with Naive Bayes or Hoeffding Tree with reset on detection; periodic resetting; adaptive tree and forest learners; batch random forests: static (trained on the first N = 100 instances), resetting (retrained every N = 50 on the past 50 instances) and incremental (retrained every N = 50 on all data seen); prequential accuracy; default hyper-parameters, no tuning.
- Table 1 (accuracy per stream, with median rank across streams, lower better): ARF median rank 2, AMF 3, I-RF 3, R-RF 4, static S-RF 14 (per-stream accuracies not transcribed except EL: ARF 88.3, R-RF 81.9, I-RF 78.2). Table 2: when the online forests AMF and ARF are updated on the same N = 50 schedule as the batch forests, their accuracy falls on several streams (EL: AMF 85.0 to 76.9, ARF 88.3 to 81.1 when moved to the batch schedule).
- Quotes (Sec 5.2): "it is often better to have some form of retraining or resetting when a data stream is involved"; "our results suggest that keeping past data is often useful and periodically retraining a model on increasingly large training sets is often an effective strategy"; "drift-aware stream learners are often inferior to simple batch learning procedures provided an appropriate classifier is chosen."
- Reset schedules in some streams use domain knowledge ("N = 32 captures one month", "N = 84 ... one month", "N = 120 ... one season", Appendix A).

## Notes

Classification accuracy on large streams (1,600 to 581,012 samples); detectors are the stream-learning ones, not binomial or multinomial change-point detectors.
