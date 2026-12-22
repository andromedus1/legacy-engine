---
source_handle: msa-gap2-bgk-datadriven-ro
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1401.0212
provenance: source-direct
substrate_confidence: source-direct
---

Bertsimas, Gupta, Kallus, 'Data-Driven Robust Optimization' (arXiv 1401.0212; manuscript submitted to Operations Research). Sections read: Abstract, 1 Introduction through Table 1 (assumption/test pairings).

## Summary

Proposes constructing uncertainty sets for robust optimization from data using the confidence region of a statistical hypothesis test; optimum has a finite-sample probabilistic guarantee.

## Key passages

- Intro: 'The key idea is to define an uncertainty set of possible realizations of the uncertain parameters and then optimize against worst-case realizations within this set.' 'With poorly chosen sets, however, robust models may be overly-conservative or computationally intractable.'
- Traditional sets 'combine a priori reasoning with mild assumptions on the uncertainty'.
- 'The key to our schema is using the confidence region of a statistical hypothesis test to quantify what we learn about P* from the data.' Three ingredients: a priori assumptions on P*, the data, a hypothesis test; pairings include independent marginals with KS, CvM, Anderson-Darling tests (polyhedral/SOC sets), finite discrete support, asynchronous marginals (missing values), general joint distribution.
- Abstract: computational evidence in portfolio management and queuing: 'our data-driven sets significantly outperform traditional robust optimization techniques whenever data is available' (proposers' own experiments). List of pairings is 'non-exhaustive'.
- No game or tournament application.
