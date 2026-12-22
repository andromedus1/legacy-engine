---
source_handle: mac2-pair-singh-davidov-lof
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2604.00426
provenance: source-direct
substrate_confidence: source-direct
---
# Singh and Davidov — Testing for lack of fit in paired comparison data (arXiv:2604.00426v1, April 2026)

Sections read in extracted text: abstract, 1 Introduction, the detectability proposition and Theorems 3.2-3.3 in Section 3, and Section 6 Discussion (binary data and limitations). Section 2 derivations and Section 5 example not read in detail. Preprint (not peer reviewed at the time of fetch).

## Summary
Tests the null that cardinal paired comparison means are differences of item merits (linear stochastic transitivity) against cyclic alternatives, using the orthogonal linear + cyclic decomposition of the profile. Considers fixed numbers of items with repeated comparisons per pair and sparse graphs where each pair has at most one comparison.

## Key passages
- Abstract: "Formal methods for assessing whether (3) holds have been lacking"; tests have "substantially improved power relative to the classical Kendall-Smith test and its cardinal analogue"; extends to "high-dimensional, sparse comparison graphs near the connectivity threshold"; "limits of detectability".
- Sec 3 Proposition 3.1: if the number of cyclical triads grows more slowly than the number of items, departures from the null are not detectable.
- Theorem 3.3 and text: lack of fit "can be detected even on very sparse graphs, a somewhat unexpected phenomenon, provided the subset U on which departures from (3) may occur is known"; this needs p_K >= c (log J)^{1+eps}/J.
- Sec 6: "when all n_ij <= 1 additional information is required, either in the form of the localization of the set of cyclic items or knowledge of sigma^2"; identifying the cyclic subset is "as difficult as detecting lack of fit in sparse regimes" and screening is "inherently low-powered".
- Sec 6, binary data: a Bradley-Terry analogue of the statistic is written (sum over pairs of n_ij (S_ij/n_ij - fitted probability)^2), "preliminary numerical experiments indicate that these tests are effective in practice", but the procedures "do not account for the binary nature of the observations and are therefore not fully satisfactory"; principled tests for binary data "remain an open and important problem".
