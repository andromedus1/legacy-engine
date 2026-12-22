---
source_handle: msa-estimation-mnar-ranking
fetched: 2026-12-19
source_url: https://arxiv.org/html/2410.18272v2
provenance: source-direct
substrate_confidence: search-summary
---
# Ranking from pairwise outcomes with non-random missing interactions: partial identification (arXiv 2410.18272)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Ranks q objects from binary pairwise outcomes on a tournament graph G; the graph and games per edge are not assumed random (Sec. 2), so stronger teams may meet more often. Linear known link (Bradley-Terry-Luce): ranking point-identified iff G connected (Thm 1). Nonparametric strong-stochastic-transitivity model: point identification only if every pair linked by a path of length at most two (Thm 2b); sparse graphs give only partial identification, with a sharp identified set via moment inequalities (Thm 2a, Cor 1); Example 4: of 24 rankings two remain.
## Uncertainty
Likelihood-ratio test of whether a candidate ranking lies in the identified set; exact p-value (least favorable distribution, Sec. 4.3.1) NP-hard for larger tournaments; approximate p-value needs equal or large game counts per edge (Sec. 4.3.2). With small samples power is low, confidence sets wide (Sec. 5.1).
## Limitations
i.i.d. outcomes within pairs, one-dimensional merits, binary outcomes; no home advantage or time variation.
