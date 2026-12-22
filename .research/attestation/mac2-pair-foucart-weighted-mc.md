---
source_handle: mac2-pair-foucart-weighted-mc
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1910.13986
provenance: source-direct
substrate_confidence: source-direct
---
# Foucart, Needell, Pathak, Plan, Wootters — Weighted matrix completion from non-random, non-uniform sampling patterns (arXiv:1910.13986)

Sections read in extracted text: abstract, 1 Introduction and 1.1 Background and motivation. Theorems, proofs and numerical experiments not read.

## Summary
Studies completion when the observed positions are a fixed, possibly non-uniform pattern. Error is measured in a weighted norm determined by a rank-one weight matrix approximating the sampling pattern; a "debiased projection" estimator is analysed.

## Key passages
- Abstract: "the observation pattern is deterministic and possibly non-uniform"; error "under a suitable weighted metric"; "debiasing is essential when using non-uniform sampling patterns".
- Intro: "Theoretical guarantees for matrix completion typically enforce that the sampling pattern is obtained from (most often uniform) random sampling"; "for many applications, the sampling pattern may not be uniformly random, and indeed may not be reasonably modeled as random at all."
- Sec 1.1: earlier deterministic-sampling results hold "when 1_Omega is the adjacency matrix of an expander graph and the matrix M is sufficiently incoherent"; "there are some sampling patterns so that we cannot hope to recover M".
- The pattern is treated as fixed and known, independent of the entry values; observations depend on values only through noise in the sampled entries.
