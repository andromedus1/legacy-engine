---
source_handle: mac2-unit-lee-chen-nontransitive
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2501.07437
provenance: source-direct
substrate_confidence: source-direct
title: Pairwise Comparisons without Stochastic Transitivity — Model, Theory and Applications (Lee and Chen; arXiv 2501.07437v3, 2026)
---

# Attestation: Lee and Chen — approximately low-rank skew-symmetric model versus Bradley-Terry, with sparse data

## Summary

Read from PDF: abstract, introduction, section 6 (real data: StarCraft II and ATP tennis) and the start of the discussion. The model sets pairwise probabilities from an approximately low-rank skew-symmetric matrix (nuclear-norm constrained), with likelihood estimation that "allow[s] for sparse data with only a small proportion of observed pairs" and a minimax-rate result. Theory sections (2-5) and appendices were not read in detail.

## Key passages

- Abstract (p1): BT/Thurstone "make a relatively strong assumption of stochastic transitivity"; the stochastic transitivity assumption "does not hold in many real-world scenarios of pairwise comparisons, especially games involving multiple skills or strategies"; "The proposed method's superiority against the BT model ... is further supported by simulations and real data analysis."
- Sec 6.1 (p11-12): StarCraft II (professional players, 2010 to 2016, Heart of the Swarm): 1,958 training players with 1.9% of player pairs observed at least once and at most 30 matches between any pair; ATP tennis 2000 to 2018: 723 players, 6.4% of pairs observed, at most 23 matches per pair.
- Sec 6.2 (p13): 70% of matches for training (50% fit, 20% validation for tuning the nuclear-norm constraint), 30% for testing; players absent from training removed; players with all wins or all losses removed "for a fair comparison with the BT model, as this is a common practice".
- Table 1 (p14): StarCraft II: proposed model test log-likelihood -1,897,946 versus BT -2,137,115; accuracy 0.766 versus 0.713. Tennis: proposed -333,076 versus BT -322,483; accuracy 0.652 versus 0.658 (BT marginally better).
- p14: stochastic transitivity "is violated in 70% of cases" of player triplets in the StarCraft II fitted matrix; for tennis the authors attribute the BT edge to "the BT model's smaller parameter space, which is more efficient when the data aligns well with the stochastic transitivity assumption", and speculate that intransitivity "may be more common at lower levels of competition" (a speculation, not tested).
