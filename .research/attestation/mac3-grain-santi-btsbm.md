---
source_handle: mac3-grain-santi-btsbm
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2511.03467
provenance: source-direct
substrate_confidence: source-direct
title: The Bradley-Terry Stochastic Block Model (Santi and Friel; arXiv 2511.03467v1, 5 Nov 2025)
---

# Attestation: Santi and Friel — Bradley-Terry with players clustered into ordered strength blocks

## Summary

Text extracted from the PDF and read: abstract, sections 1 and 2, the model definition and Gibbs sampler (sections 3-5), section 7.2.1 (comparison with standard Bradley-Terry) and the start of 7.2.2, Table 3 and Table 4, Appendix B-D (prior, simulation). Figures not read. The model gives each of n players a block label; players in a block share one Bradley-Terry strength, blocks are strictly ordered, and the number of blocks K is learned. Application: men's ATP tennis, 23 seasons, top n = 105 players per season.

## Key passages

- Abstract: "We embed the Bradley-Terry model within a stochastic block model, allowing items to cluster. The resulting Bradley-Terry SBM (BT-SBM) ranks clusters so that items within a cluster share the same tied rank." Application "men's tennis results from ATP tournaments over the seasons 2000-2022"; "the top 100 players can be broadly partitioned into three or four tiers in most seasons."
- Sec 2: "Throughout this study period we fixed the number of players each season to n = 105"; "The matrix is sparse - most pairs of players never meet". Per-season match counts were not found in the text read.
- Sec 3-4: strengths per block with independent Gamma(a, b) prior; block labels with a Gnedin-type prior, gamma = 0.8, prior mean number of blocks about 2.36 and variance about 45.95 for n = 105 (Appendix C.2.1); b set from a for a normalisation (Appendix B).
- Sec 7.2.1 baseline, exact definition: "In the standard BT model, each player i has an individual strength lambda_i > 0. With independent priors lambda_i ~ Gamma(a, b) and the identifiability constraint prod lambda_i = 1". The baseline is therefore a Bayesian BT with a Gamma prior per player, not an unpenalised maximum-likelihood fit. The text also states "At the limit, the standard Bradley-Terry model corresponds to the extreme case in which every player forms their own block".
- Sec 7.2.1 protocol: leave-one-out cross-validation by Pareto-smoothed importance sampling, over each directed edge (i, j) with at least one recorded match, held out within the same season's data (not a later period); difference Delta ELPD = ELPD(BT-SBM) minus ELPD(BT), SE = sqrt((SE_BT-SBM^2 + SE_BT^2)/2).
- Sec 7.2.1 result: "The clustered BT-SBM outperformed the classical BT in every season. The median gain was 22.99 ELPD points (median SE = 12.1), and in approximately 87% of seasons the improvement exceeded one SE". Table 3: Delta ELPD min 11.17, median 22.52, mean 21.99, max 35.49; proportion of seasons with Delta ELPD > SE: 0.87. (Text median 22.99 and table median 22.52 differ in the source.)
- Sec 5-6 text: with sparse data "posterior assignments become more diffuse"; the top tier, where data are abundant, "shows highly concentrated memberships".
- Appendix D simulation: matches between connected pairs drawn Poisson(5); true block counts K* up to 10; adjusted Rand index median above 0.9 for K* of 9 or fewer, median about 0.85 at K* = 10 "mainly due to the smaller sample size per block".
- Discussion: the framework "assumes linear stochastic transitivity" and pairwise outcomes "flatten away contextual information" (limitation passage).
