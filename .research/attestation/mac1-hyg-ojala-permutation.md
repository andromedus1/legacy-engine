---
source_handle: mac1-hyg-ojala-permutation
fetched: 2026-12-20
source_url: https://www.jmlr.org/papers/volume11/ojala10a/ojala10a.pdf
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-ojala-permutation

## Summary

Sections read: Abstract, Section 1 (introduction), and the statements of Test 1 and Test 2 (Section 2). Text extracted with pypdf (Ojala and Garriga, JMLR 11, 2010). The empirical evaluation tables were not read.

Describes two permutation tests for classifier performance: Test 1 permutes labels to build a null distribution for 'no real connection between data and labels'; Test 2 permutes features within classes to ask whether the classifier exploits feature dependencies. Reports that the label-permutation null tends to yield very low p-values even when class structure is weak.

## Key passages

- **Abstract.** The first test 'assess whether the classifier has found a real class structure in the data; the corresponding null distribution is estimated by permuting the labels'.
- **Section 1.** 'Our experimental studies suggest that this traditional null hypothesis leads to very low p-values, thus rendering the classifier significant most of the time even if the class structure is weak.'
- **Test 1 null.** The null assumes the data X and labels y are independent, p(X,y) = p(X)p(y), and 'is typically used to evaluate one single classifier at a time'.
- **Scope.** The paper treats data sets of labelled examples; it does not address time-ordered data or leakage between train and test.
