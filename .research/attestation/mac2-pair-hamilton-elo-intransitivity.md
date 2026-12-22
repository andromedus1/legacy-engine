---
source_handle: mac2-pair-hamilton-elo-intransitivity
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2412.14427
provenance: source-direct
substrate_confidence: source-direct
---
# Hamilton et al. — Elo ratings in the presence of intransitivity (arXiv:2412.14427)

Sections read in extracted text: 1 (intro), 4 (dependence on the selection matrix, headline statement), 7 (measure of intransitivity) including 7.1 Rock-Paper-Scissors validation, and 8 Conclusion. Existence and uniqueness proofs (5, 6) not read.

## Summary
Shows that Elo converges to a final rating that depends on how often each pair plays (the selection matrix) when the advantage matrix has a cyclic part. Defines an intransitivity measure as the ratio of the cyclic to the transitive component norms of the empirical advantage matrix, and checks it on simulated rock-paper-scissors populations.

## Key passages
- Sec 4: "the final Elo score depends on the selection matrix" when the game is intransitive; Sec 8: with intransitivity Elo "can still provide unique solutions" but the "final Elo score depends on the selection matrix, with different selections leading to different final Elo scores".
- Sec 7, Eq 8: I(A) = (1 + ||A - grad(div(A))||)/(1 + ||grad(div(A))||), ratio of cyclic to transitive component; below 1 predominantly transitive, above 1 effectively intransitive.
- Sec 7: "the method requires a large amount of data for accurate measures": estimating the cyclic and transitive components "we need to estimate the advantage matrix A, i.e., the probability of victories between every pair of players"; "no approach can circumvent the need for a large dataset because a measure of intransitivity cannot be based on the assumption of transitivity"; "This large data cost makes the approach hard to use directly on typical competition data".
- Sec 7.1: in three-player simulations "A substantial number of games are required for strong convergence (more than 1000 per pair) but we get a very clear indication much, much earlier"; convergence to the ground-truth value was slower for the more intransitive populations.
- Validation is on small simulated settings only.
