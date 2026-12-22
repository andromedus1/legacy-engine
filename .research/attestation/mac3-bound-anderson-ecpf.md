---
source_handle: mac3-bound-anderson-ecpf
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1905.08848
provenance: source-direct
substrate_confidence: source-direct
title: Recurring Concept Meta-learning for Evolving Data Streams (Anderson, Koh, Dobbie, Bifet; arXiv 1905.08848; the Enhanced Concept Profiling Framework, ECPF)
---

# Attestation: Anderson et al. — reuse of a stored classifier when a concept recurs

## Summary

Read from PDF text: abstract, Sections on the framework's decision rule, the experimental section header, Table 1-3 and the real-data discussion. Algorithm pseudo-code and the worked example read in skim. A data-stream classifier framework that keeps a pool of classifiers, on drift trains a new classifier and also picks a stored one by comparing predictions on a buffer, and keeps whichever is more accurate afterwards.

## Key passages

- Abstract: ECPF "always trains both a new classifier and a reused classifier, and retains the more accurate classifier when concept drift occurs"; it "classifies significantly more accurately than a state-of-the-art classifier reuse framework (Diversity Pool) and a state-of-the-art ensemble technique (Adaptive Random Forest) on synthetic datasets with recurring concepts"; on real-world datasets "five times faster than Diversity Pool, and six times faster than Adaptive Random Forest and is not significantly less accurate than either".
- Table 1 (synthetic): five generators with 3 to 5 concepts each (Agrawal, CIRCLES, LED, RandomRBF, STAGGER), concepts recurring regularly ("ideal for frameworks with classifier reuse").
- Table 3 (accuracy, ECPF vs ARF): Agrawal 82.2% vs 69.9%; CIRCLES 93.4% vs 94.9%; LED 72.1% vs 61.8%; RandomRBF 83.1% vs 89.4%; STAGGER 99.7% vs 99.0%. ECPF is below ARF on two of the five synthetic streams (CIRCLES, RandomRBF) as printed; the text says ECPF was "statistically the highest ranked in terms of accuracy and Kappa measure across datasets" (Nemenyi test).
- Real data (Table 2, eight streams of 29,928 to 2,219,803 instances): "These datasets did not reliably contain recurring concepts"; "ARF was generally the most accurate, with ECPF the second most. ECPF achieved within 4% of ARF's accuracy across all datasets."
- The reuse step operates on classifiers trained on labelled streams; no tournament or game data appear.

## Notes

The framework's own rule keeps a freshly trained model alongside the reused one, so reuse is a candidate evaluated against retraining, not a replacement for it.
