---
source_handle: mac2-pilot-crippa-partial-ident
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2410.18272
provenance: source-direct
substrate_confidence: source-direct
---
# Crippa & Fedchenko — Partially Identified Rankings from Pairwise Interactions (arXiv:2410.18272v3, 10 Sept 2026; earlier versions titled on ranking with non-random missing interactions)

Read from extracted text: abstract, introduction (pp.1-3), the data-generating-process section including Assumption 1 and the paragraph on what the framework excludes (pp.6-8), the related-literature comparison, and the opening of the empirical section. Proof sections and appendices were not read.

## Summary
Characterises when a ranking of objects by latent merit can be identified from binary pairwise outcomes on a fixed tournament graph, gives the identified set when it cannot, and proposes tests of whether a candidate ranking belongs to the set.

## Key passages
- Abstract: "identification of the ranking depends on a tradeoff between the tournament graph and the link function: in parametric models, such as the Bradley-Terry-Luce, rankings are point identified even with sparse graphs, whereas nonparametric link models require dense graphs."
- Introduction (pp.1-2): under a Bradley-Terry-Luce link the ranking is point identified "if and only if the tournament graph is connected." Under a nonparametric link (strong stochastic transitivity) "Point identification requires a denser tournament graph: each team must either compete directly against every other team or share a common opponent with it."
- Introduction (p.3): two tests of whether a ranking is in the identified set; one finite-sample valid but computationally intensive, one pointwise asymptotically valid.
- DGP (pp.6-7): "The tournament graph G and the vector n are treated as fixed features of the data generating process. They are not subject to restrictions and may be related to the teams' latent merits; for example, teams with similar merits may play more often. However, they are determined before the realizations of the outcomes... and do not depend on the realized values."
- DGP (p.8): "The framework therefore allows arbitrary deterministic incompleteness in G, but it does not allow G or n to be selected as a function of outcomes in the sample. Sequential elimination tournaments, such as playoff brackets in which later matchups depend on previous wins, are therefore not covered by the baseline assumption without an additional model for the selection of observed comparisons."
- Model scope (discussion of the model): outcomes are independent within pairs, merits one-dimensional, outcomes binary; "rules out features such as home-field advantage"; "Describing team merits with a single dimension cannot reflect temporal or strategic variation."
- Related literature: Shah et al. (2016) and others model missing comparisons as part of the sampling design (each observed with positive probability); here the graph is fixed and "pairs that are never observed" are allowed, which can lose point identification.
- Application: Brazilian employer-employee job-to-job transitions; the PageRank firm ordering is rejected as a member of the identified set, also with the ordering constructed on one random half and tested on the other.
