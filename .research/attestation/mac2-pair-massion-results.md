---
source_handle: mac2-pair-massion-results
fetched: 2026-12-20
source_url: https://dial-mem.test.bib.ucl.ac.be/bitstreams/8cf8d3df-4f99-4565-b0e5-4581e9cb6f64/download
provenance: source-direct
substrate_confidence: source-direct
---
# Massion — Tennis matches outcome prediction via low-rank approaches (UCLouvain master's thesis, 2021-22): results chapters

Sections read in extracted text: Chapter 4 section 4.8 (optimal parameters for the rating-matrix factorisation method "Eratings", interpretability, comparison of all methods over seasons 2000-2016) and the Conclusion with Future work. Chapters 1-3 derivations not re-read here. Master's thesis, not peer reviewed. (An earlier attestation of the same thesis, msa-gappilot-massion-tennis-lowrank, covers the abstract and introduction.)

## Summary
Compares low-rank completion methods (LASSO and weighted LASSO on probabilities, MAP nuclear norm, a Bradley-Terry-Luce rating factorisation "Eratings", classical completion algorithms) and naive row-mean and column-mean predictors on ATP seasons 2000-2016.

## Key passages
- Fig 4.3 setup: n = 50 players, test fraction 0.3, hyper-parameters tuned identically.
- Sec 4.8.5: prediction accuracy varies by season: worst 2000 (0.51-0.56), best 2012 (0.63-0.70); "depending on the data randomly selected in the testing dataset, the prediction accuracy can vary a lot", so values "need to be taken with caution"; Sec 2.7.4 shows up to 6% variation for one method on the same data.
- Sec 4.8.5: LASSO and weighted LASSO "are among the best methods for almost all seasons", outperforming classical completion algorithms (SDP NNM, lmafit, SoftImpute) "probably due to the fact that the probability constraints are built in"; "The naive methods rows mean and columns mean actually do not score as bad as expected, for example by beating more complex methods such as SDP NNM"; Eratings "lacks robustness", best method in 2009 and worst in 2004.
- Sec 4.8.1: for Eratings accuracy is best at rank r = 2 on the 2013 season; the author lists two explanations (low rank efficient; slower convergence of the block-coordinate algorithm for larger r, 6 iterations for r = 1, 60 for r = 2, 69 for r = 3) and says their importance "needs to be quantified better".
- Sec 4.8.3: for a rank-3 tournament-level factorisation "the biggest coefficients for all tournaments for a given surface do not coincide"; the clay/grass/hard structure was not recovered.
- Conclusion: "These low-rank approaches outperforms classical LRMC methods by only a small margin. The main flaw of these techniques is certainly the lack of information taken into account." Also states the BTL rating-difference matrix has rank 2.
- Not stated in the sections read: a comparison against a plain Bradley-Terry or Elo rating baseline.
