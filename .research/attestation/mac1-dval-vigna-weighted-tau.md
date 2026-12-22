---
source_handle: mac1-dval-vigna-weighted-tau
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1404.3325
provenance: source-direct
substrate_confidence: source-direct
title: A Weighted Correlation Index for Rankings with Ties (Vigna, arXiv v3)
---

# Attestation: A Weighted Correlation Index for Rankings with Ties (Vigna, arXiv v3)

## Summary

Read the abstract, introduction, related-work and motivation sections of the PDF; the definition of the weighted tau, its properties and the experiments were not read in detail. Argues that Kendall's tau gives equal importance to disagreements at every rank, that average-precision correlation assumes no ties, and proposes a weighted generalisation of Kendall's tau that treats ties as first-class. Related-work paragraph contrasts rank-biased overlap (defined on indefinite, possibly different-length lists, not a correlation index) and notes that exponentially decaying weights suit very short lists.

## Key passages

- Abstract: 'the standard definition [of Kendall's tau] fails to capture that discordances between items with high rank are more important than those between items with low rank ... like many alternative proposals in the literature it assumes that there are no ties in the scores.'
- Section 1: a striking difference often emerges between the top elements of different scores being almost the same and a low tau, because 'most of the remaining items are ranked in slightly different ways, introducing a large amount of noise'.
- Section 2: Webber, Moffat and Zobel's measure 'is not technically a correlation index'; exponentially decreasing weight 'is a reasonable framework for very short lists, or when only very first elements are relevant'.
- Section 2: Kumar and Vassilvitskii and others 'assume that ties are broken arbitrarily, which is an unacceptable assumption if large sets of elements have the same score.'
