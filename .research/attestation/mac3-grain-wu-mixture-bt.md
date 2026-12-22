---
source_handle: mac3-grain-wu-mixture-bt
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1502.04631
provenance: source-direct
substrate_confidence: source-direct
title: Clustering and Inference From Pairwise Comparisons (Wu, Xu, Srikant, Massoulie, Lelarge, Hajek; arXiv 1502.04631v2)
---

# Attestation: Wu et al. — mixture of Bradley-Terry models, clustering judges (not items)

## Summary

Text extracted from the PDF; read: abstract, introduction and the numerical appendix on clustering performance and estimating the number of clusters. Theory sections not read. The clusters are of users who compare m items; items are not grouped. Included because it states a result on approximately correct clusters and a heuristic for choosing the number of clusters.

## Key passages

- Abstract: users "of r types" provide comparisons "according to the Bradley-Terry model"; the algorithm "accurately estimates the individual preferences for almost all users, if there are r max{m, n} log m log^2 n pairwise comparisons per type" (extract-garbled exponents as read); three steps: net-win vector per user, cluster users, estimate one preference per cluster. "Moreover, we show that, when a cluster is only approximately correct, the maximum likelihood estimation for the Bradley-Terry model is still close to the true preference."
- Appendix A: success is "the smallest N such that the average fraction of misclustered users of an algorithm over 50 experiments is less than 5%", synthetic data.
- Appendix B: number of clusters unknown; cluster with K-means for each guessed number r~, fit by maximum likelihood, and "a good heuristic for identifying the number of clusters r is by looking for the r~ such that the change ||theta(r~) - theta(r~-1)||_2 is minimized" (synthetic data).
