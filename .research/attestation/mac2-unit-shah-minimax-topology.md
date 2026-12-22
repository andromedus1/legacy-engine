---
source_handle: mac2-unit-shah-minimax-topology
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1505.01462
provenance: source-direct
substrate_confidence: source-direct
title: Estimation from Pairwise Comparisons — Sharp Minimax Bounds with Topology Dependence (Shah, Balakrishnan, Bradley, Parekh, Ramchandran, Wainwright; arXiv 1505.01462v1, JMLR 2016)
---

# Attestation: Shah et al. — minimax error of BTL/Thurstone estimation by comparison-graph topology

## Summary

Read from PDF: abstract, introduction, sections 2–4 (model, fixed-design Laplacian, Theorems 1–3, graph-topology section with examples, simulations and the start of the Mechanical Turk experiments). Appendices (proofs) not read. Models: BTL and Thurstone with a latent quality vector w* in R^d with bounded entries; n comparisons on a fixed graph whose weighted Laplacian L governs the error.

## Key passages

- Sec 2.2 (p6): "we assume that the comparison graph is connected, since otherwise, the quality score vector w* is not identifiable"; the error in the Laplacian semi-norm "arises naturally when one is interested in predicting the probability of a certain outcome for a new comparison".
- Theorem 1 (p7): error in the squared Laplacian semi-norm is of order sigma^2 d / n up to constants for the minimax risk and the maximum likelihood estimator, independent of graph topology (given a minimal n).
- Theorem 2 (p7): squared Euclidean error of the MLE is bounded by a constant times sigma^2 d / (lambda_2(L) n); the lower bound involves the sum of inverse small eigenvalues of L, at least of order d^2/n.
- Sec 4.1 (p11-13): with samples spread evenly over an unweighted graph, risk is Theta(d^2/n) (optimal) for the complete graph, constant-degree expanders, complete bipartite and star graphs; for path and cycle graphs it is between d^3/n and d^4/n; for a barbell graph (two dense halves joined by one edge) between d^3/n and d^4/n ("strictly suboptimal"); for a 2D lattice upper bound d^3/n, lower bound d^2/n.
- Sec 4.2 (p13-14): simulations: error scales as d^2/n for complete and star graphs and at least d^3/n in the worst case for path and barbell graphs; "the (constant) multiplicative factors to the term d^2/n in the error turn out to be rather small, in the range of 0 to 9".
- Sec 3.2 (p8): in simulation (Thurstone, complete graph) the squared error reduces linearly with n, error scaled by n/d^2 collapses to one curve across d = 8 to 64.
