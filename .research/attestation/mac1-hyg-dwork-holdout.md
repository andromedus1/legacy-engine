---
source_handle: mac1-hyg-dwork-holdout
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1506.02629
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-dwork-holdout

## Summary

Sections read: Abstract, Section 1 (introduction), Section 4.1 (Thresholdout and its guarantees), Section 5 (experiments on synthetic data with Figures 2-4). Full PDF text extracted with pypdf (Dwork, Feldman, Hardt, Pitassi, Reingold, Roth, v2 September 2015).

Gives an algorithm, Thresholdout, that lets an analyst reuse a holdout set many times: it answers a query with the training-set value unless the training and holdout values differ by more than a threshold, in which case it returns a noised holdout value and spends one unit of an 'overfitting' budget B; once B is exhausted it stops answering. Guarantees come from differential privacy and depend on holdout size n. The empirical demonstration is a synthetic experiment of a Freedman-style variable-selection analyst.

## Key passages

- **Section 1, guarantee.** 'The number of queries that Thresholdout can answer is exponential in n as long as the number of times that the analyst overfits is at most quadratic in n.'
- **Section 4.1.** Thresholdout takes a training set, a holdout set, a threshold T, a noise rate sigma and a budget B; 'Each time the difference is above threshold the overfitting budget B is reduced by one. Once it is exhausted, Thresholdout stops answering queries.'
- **Section 5, no-signal experiment.** n = 10,000, d = 10,000 attributes, labels random so true accuracy cannot exceed 50%: 'reusing a standard holdout results in reported accuracy of over 63% for k = 500 on both the training set and the holdout set' (100 repetitions); Thresholdout 'gives a valid estimate of classifier accuracy'. Thresholdout parameters used (T = 0.04, tau = 0.01) were 'lower than the values necessary for the proof (and which are not intended for direct application)', with Gaussian instead of Laplace noise.
- **Section 5 discussion.** 'neither cross-validation nor bootstrap resolve this issue' when the holdout is reused after being used to select variables.
- **Scope.** Evidence is a simple synthetic experiment and theory; no real-data application, and no sports or tournament data, appears in the sections read.
