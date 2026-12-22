---
source_handle: mac1-hyg-feldman-multiclass
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1905.10360
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-feldman-multiclass

## Summary

Sections read: Abstract and Section 1 (introduction). Text extracted with pypdf (Feldman, Frostig, Hardt, May 2019). Proofs and attack experiments were not read in full.

Theory and attacks on adaptive reuse of a test set for multiclass prediction. States that there is little concrete evidence of significant overfitting from holdout reuse in popular multiclass benchmarks and shows the worst-case attack bias shrinks with the number of classes.

## Key passages

- **Abstract.** 'there is little concrete evidence of significant overfitting due to holdout reuse in popular multiclass benchmarks today'; worst-case bias of Theta(sqrt(k/n)) for any binary prediction problem after k adaptively chosen classifier evaluations on n points; 'the additional uncertainty of prediction with a large number of classes indeed mitigates the effect of our best attacks'.
- **Section 1.** ILSVRC 2012 test set of 50,000 points has had hundreds of reported results and likely thousands of queries; replication studies found 'the best performing models transfer rather gracefully to a newly collected test set'.
