---
source_handle: mac2-pair-jiang-hodgerank
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/0811.1067
provenance: source-direct
substrate_confidence: source-direct
---
# Jiang, Lim, Yao, Ye — Statistical ranking and combinatorial Hodge theory (Math. Programming; arXiv:0811.1067)

Sections read in extracted text: abstract, 1 Introduction, 2 (statistical ranking on graphs, combinatorial gradient and curl, incl. 2.2.1 recommendation systems), 5.1-5.2 (structure theorem, local vs global consistency), start of 8 and 8.1 (Netflix). Sections 6-7 and parts of 8 not attested.

## Summary
Fits a global score by weighted least squares on the edge flow of pairwise comparisons on a (possibly incomplete) comparison graph. Hodge theory splits the data into a gradient (transitive, global ranking) part and a divergence-free residual; the residual splits into a curl (local, triangular) part and a harmonic part. The size of the residual is offered as a "certificate of reliability" for the global ranking.

## Key passages
- Abstract: data "may be incomplete and imbalanced"; the decomposition gives "a gradient flow that represents the l2-optimal global ranking and a divergence-free flow (cyclic) that measures the validity of the global ranking"; the cyclic part splits into a curl flow (locally cyclic) and a harmonic flow (locally acyclic but globally cyclic).
- Intro: "cyclic inconsistencies are not necessarily due to error or noise in the data but may very well be an inherent characteristic"; a large residual means the data are "plagued with cyclic inconsistencies".
- Sec 2.2.1: instead of estimating missing values of the rating matrix, the method learns a global ranking by aggregating pairwise differences over all voters; the Netflix prize matrix has 99% of values missing.
- Sec 5.2 Theorem 5.2: if the 3-clique complex has no 1-loops (beta_1 = 0), every locally consistent (curl-free) pairwise ranking is globally consistent; for complete graphs always. Theorem 5.3 (Kahle 2006): for Erdos-Renyi graphs beta_1 is almost always 0 except when 1/n^2 << p << 1/n.
- Sec 8: experiments on a Netflix subset (25 movies rated in all 74 months, pairwise differences formed within customer and month), currency exchange, and PageRank; described as "preliminary results". The section read gives no out-of-sample comparison against a one-score model and no hypothesis test for the size of the cyclic residual.
