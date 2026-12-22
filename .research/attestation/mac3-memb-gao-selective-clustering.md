---
source_handle: mac3-memb-gao-selective-clustering
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2012.02936
provenance: source-direct
substrate_confidence: source-direct
title: Selective Inference for Hierarchical Clustering (Gao, Bien, Witten; arXiv 2012.02936v3, 31 Oct 2022)
---

# Attestation: Gao, Bien, Witten — testing a difference between groups that were defined by clustering the same data

## Summary

Read from the PDF text: abstract, introduction, the model and the test (Sec 2.1, Theorem 1), simulation sections 5.1-5.2 (design and prose), the penguin application opening (6.1) and the discussion. Proofs, the efficient computation (Sec 3) and the supplement were not read. Setting: n observations in q continuous features with independent Gaussian noise of known variance; clusters from agglomerative hierarchical clustering; the null is "no difference in means between two estimated clusters." This concerns inference **on** groups whose boundaries were drawn from the same data; it is not about labels of observations used in a different outcome model, so applying it to a win-rate comparison between data-derived groups is an extension.

## Key passages

- Abstract (p1): "when the groups are instead defined via clustering, then applying a classical test yields an extremely inflated type I error rate. Notably, this problem persists even if two separate and independent data sets are used to define the groups and to test for a difference in their means."
- Sec 1 (pp2-3): "the problem is that we used the data to select a null hypothesis to test"; a Wald test of the difference between estimated cluster means "is extremely anti-conservative"; sample splitting (cluster a training set, assign test observations to the clusters, test on the test set) is shown not to resolve it because assigning test observations to clusters again uses the test data.
- Theorem 1 (p7-8): the proposed p-value conditions on the event that the two groups are produced by the clustering; it controls the selective type I error rate. The authors note "the extra conditioning may lead to lower power than a test based on (5)".
- Sec 5.1 (pp20-21): global null, n = 150, sigma in {1, 2, 10}, q in {2, 10, 100}, 2,000 data sets, average, centroid, single and complete linkage: the proposed p-values are uniform.
- Sec 5.2 (pp21-23): n = 30 with three equidistant true clusters, sigma = 1, q = 10, 300,000 data sets, delta from 4 to 7; "conditional power" is the rejection probability given that the tested pair corresponds to two true clusters; "recovery probability" is the probability that a randomly chosen pair of estimated clusters corresponds to two true clusters. Both increase with delta; "Average and complete linkage have the highest conditional power, and single linkage has the lowest"; "Average, centroid, and complete linkage have substantially higher recovery probabilities than single linkage." (Values are in Figure 5; not recorded.)
- Sec 6.1 (p23): 107 female penguins from 2007-2008 clustered into five clusters on bill length and flipper length; with the Wald test "The Wald p-values are small, even when testing for a difference in means between a single species" (that is, a split of one real species into two estimated clusters).
- Discussion (p27): the framework assumes known sigma and Gaussian noise; both are replaced by estimates in the applications.
