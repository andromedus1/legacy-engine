---
source_handle: mac1-hyg-kapoor-leakage
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2207.07048
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-kapoor-leakage

## Summary

Sections read: Abstract, Section 1 (introduction and contributions), Section 2 (survey of leakage and taxonomy L1-L3 with definitions of L3.1 temporal leakage and L3.2 non-independence), Section 3.4 (limitations of model info sheets), and the lower-bound caveat in Section 2. Text extracted with pypdf (Kapoor and Narayanan). Appendices with per-field details not read.

Surveys data leakage across ML-based science: 17 fields and 329 papers with errors found, a taxonomy of 8 leakage types (no test set, preprocessing or feature selection on train and test, duplicates, illegitimate features, temporal leakage, non-independence between train and test, sampling bias in the test distribution, and others), model info sheets for reporting, and a reproducibility study of civil-war prediction where claimed ML superiority over logistic regression disappears after correcting leakage.

## Key passages

- **Abstract.** 'we find 17 fields where errors have been found, collectively affecting 329 papers'; in civil war prediction 'all papers claiming the superior performance of complex ML models compared to LR models fail to reproduce due to data leakage'; 'While none of these errors could have been caught by reading the papers, model info sheets would enable the detection of leakage'.
- **Section 2, L3.1.** 'Temporal leakage. When an ML model is used to make predictions about a future outcome of interest, the test set should not contain any data from a date before the training set.'
- **Section 2, L3.2.** Non-independence between train and test samples constitutes leakage, 'unless the scientific claim is about a distribution that has the same dependence structure'.
- **Section 2 caveat.** The survey is 'a lower bound of reproducibility issues' rather than a systematic meta-review, because fields use different terms.
- **Section 3.4.** Model info sheets 'cannot be verified in the absence of computational reproducibility'; incorrect claims in a sheet might give 'false assurances to reviewers'.
