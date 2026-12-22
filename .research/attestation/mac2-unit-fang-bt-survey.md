---
source_handle: mac2-unit-fang-bt-survey
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2601.14727
provenance: source-direct
substrate_confidence: source-direct
title: Recent advances in the Bradley-Terry model — theory, algorithms, and applications (Fang, Han, Luo, Xu; arXiv 2601.14727v3, September 2026)
---

# Attestation: Fang, Han, Luo, Xu — survey of Bradley-Terry theory

## Summary

Read from PDF: abstract, introduction, the model and maximum-likelihood existence discussion (section 2), the consistency and asymptotic-normality sections (4.3 and 4.4, pages 13-15) and the applications section (page 19-20). Other algorithmic sections and the reference list were not read. A survey of statistical results: existence and identifiability of the maximum-likelihood estimate, uniform consistency under graph sparsity, asymptotic normality and inference, and where datasets sit between dense and sparse regimes.

## Key passages

- Sec 2 (p11): identifiability "provided that H_n is connected. However, this does not guarantee the existence of a finite solution ... if object i defeats every opponent it faces, its estimated utility will diverge to infinity". "A classical result by Ford (1957) says that the MLE uniquely exists and is finite if and only if the comparison graph, together with comparison outcomes, is strongly connected: for every partition of the objects [n] = I u I^c, there exists an object in I that defeats some object in I^c." "Alternatively, one may add regularization (e.g., ridge) to ensure the unique existence of a solution regardless of the comparison outcomes."
- Sec 4.3 (p13-14): uniform consistency of the MLE is proved for complete graphs (Simons and Yao, 1999), then for sparse random graphs with edge probability p_n of at least (log n)^3/n, and "can be sharpened to the optimal rate p_n >= (log n)/n for both the MLE ... and the regularized MLE"; this is the Erdos-Renyi connectivity threshold, so results hold for random, homogeneous graphs; "Shah et al. (2016) generalized this result to general graph topologies and established minimax bounds".
- Sec 4.4 (p14-15): asymptotic normality in the Erdos-Renyi setting needs sparsity of at least poly(log n)/n; for general (non-random) graph topologies it "is significantly more challenging"; inference directly on ranking positions is a harder problem than uncertainty for individual utilities.
- Sec 6 / Table 2 (p19-20): applications "span a spectrum from dense regimes where comparisons far exceed objects, say O(n^2), to sparse regimes where the number of comparisons is typically of O(n log n)"; NFL and NBA "are in the dense regime"; "datasets such as tennis (ATP), Chess, video games (Starcraft II and Pokemon), and Horse Racing fall into the sparse regime due to rapidly expanding player pools and evolving competitions"; temporal dynamics and covariate information may be "necessary" in sports.
