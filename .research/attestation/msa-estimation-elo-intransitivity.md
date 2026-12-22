---
source_handle: msa-estimation-elo-intransitivity
fetched: 2026-12-19
source_url: https://arxiv.org/html/2412.14427v1
provenance: source-direct
substrate_confidence: search-summary
---
# Elo ratings in the presence of intransitivity (arXiv 2412.14427)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Studies whether Elo ratings settle on well-defined values when the game is not transitive. Builds on Balduzzi et al., who claimed without proof that Elo fails under intransitivity; this paper says Elo succeeds in one sense (a final rating exists and is unique for connected pairing graph) but fails in another (the final rating depends on the selection matrix Q, i.e. how often each pair plays, not only on skill).
## Key passages (anchors)
- Sec. 4, Thm 4.1: if the advantage matrix is not a strongly transitive additive comparison matrix, at least two selection matrices yield different final ratings.
- Sec. 5 Thm 5.1 existence; Sec. 6 Thm 6.1 uniqueness (connected Q).
- Sec. 7, Eq. 8: intransitivity measure = ratio of transitive to cyclic components of the advantage matrix (+1 each); validated on simulated 3-player Rock-Paper-Scissors.
- Assumptions: P and Q fixed over time; outcomes independent given abilities; no draws; connected interaction graph; logistic link.
- Limitations: adaptive pairing not covered; intransitivity measure needs a lot of data; validation only small simulated settings.
