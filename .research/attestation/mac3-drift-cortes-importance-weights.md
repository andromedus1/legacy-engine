---
source_handle: mac3-drift-cortes-importance-weights
fetched: 2026-12-21
source_url: https://papers.nips.cc/paper_files/paper/2010/file/59c33016884a62116be975a9bb8257e3-Paper.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Cortes, Mansour, Mohri, Learning Bounds for Importance Weighting (NIPS 2010)
---

# Attestation: Cortes, Mansour, Mohri — importance weights in finite samples

## Summary

Read from PDF text: abstract, introduction, the statement of the problem, Lemma 1 on the moments of the weights, and the section heads for the bounded and unbounded cases; the proofs and the experiments were not read. A theoretical paper on learning with importance-weighted samples when training and test distributions differ.

## Key passages

- Abstract: "We point out simple cases where importance weighting can fail"; guarantees are given for bounded weights and "for the more common case of unbounded importance weights under the weak assumption that the second moment is bounded, a condition related to the Renyi divergence of the training and test distributions."
- Intro: a Gaussian example is given in which, for one ratio of the two standard deviations, convergence is slow and learning is poor, and for sigma_P / sigma_Q = 0.75 "convergence occurs relatively rapidly and learning is successful".
- Intro: "importance weighting can succeed when the weights are bounded. However, this condition often does not hold in practice."
- Lemma 1: the variance of the weight w equals d_2(P||Q) - 1, with d_2 the exponential of the order-2 Renyi divergence.
- The weight function is assumed known throughout; the paper does not treat estimating it. No sport or game data; the setting is classification or regression with a loss function.
