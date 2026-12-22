---
source_handle: mac1-choice-feldman-reuse
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1905.10360
provenance: source-direct
substrate_confidence: source-direct
---
# Feldman, Frostig, Hardt, The advantages of multiple classes for reducing overfitting from test set reuse (arXiv 1905.10360, May 2019)

Sections read: abstract and 1 Introduction (first two pages). The attack constructions, bounds and experiments were not read. Statements about benchmark replications are the authors' report of other studies.

## Summary
Theory and stress tests on how much a test set can be overfit when many classifiers are chosen adaptively using its scores, as a function of number of classes. The introduction reports that despite heavy reuse of popular benchmark test sets, replication studies found little loss.

## Key passages
- Abstract: "there is little concrete evidence of significant overfitting due to holdout reuse in popular multiclass benchmarks today."
- Intro: for k non-adaptively chosen functions the maximum estimation error is O(sqrt(log(k)/n)), deteriorating to O(sqrt(k/n)) for adaptively chosen ones, and an attack achieving Omega(sqrt(k/n)) exists for binary problems.
- Intro: ImageNet test set has 50,000 points and hundreds of reported results, likely thousands of queries; "recent replication studies [RRSS18; RRSS19] have shown that the best performing models transfer rather gracefully to a newly collected test set."
- Abstract: for multiclass problems the worst-case bias bound improves with the number of classes m, and the authors' stress-test attacks are mitigated by "the additional uncertainty of prediction with a large number of classes".
