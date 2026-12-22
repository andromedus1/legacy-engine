---
source_handle: mac2-pair-qin-gxestat
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2604.03337
provenance: source-direct
substrate_confidence: source-direct
---
# Qin, Li, Huang, Liu — Significance and Stability Analysis of Genotype-Environment Interaction using GxEStat (arXiv:2604.03337v3, August 2026)

Sections read in extracted text: abstract, 2.2 (mixed-model significance analysis), 2.3 (stability analysis: AMMI and GGE formulas), and the opening of the applications section. Preprint describing an R tool; categorised as software and methods documentation.

## Summary
Describes how a multi-environment trial is analysed: a mixed model with replicates tests whether the genotype-by-environment (G x E) interaction is significant; AMMI then takes a singular value decomposition of the interaction matrix and keeps N components; GGE biplots take an SVD of the environment-centred genotype-by-environment table.

## Key passages
- Sec 2.2: "the significance of GxE interactions provides the statistical justification for conducting subsequent stability analyses"; fixed effects tested by F-tests, random effects by likelihood-ratio tests whose asymptotic distribution is "a mixture of chi-square distributions rather than a standard one"; replication is a modelled random factor (year:location:replication).
- Sec 2.3, Eq 11: y_ijk = mu + alpha_i + beta_j + sum_{n=1}^{N} lambda_n gamma_in delta_jn + rho_ij + eps_ijk, with k indexing replication; N <= r retained interaction components.
- "The selection of the number of retained interaction principal components (N) is critical ... Too few components may fail to capture important interaction patterns, whereas too many components may incorporate random noise and lead to overfitting." A parametric bootstrap for testing the significance of multiplicative interaction terms and choosing rank (Forkman and Piepho) is cited and implemented.
- GGE: SVD of the environment-standardised table; usually the first two components are kept; PC1 mostly average performance, PC2 stability and crossover interaction.
- Applications described: watermelon (2 years, 10 varieties, 5 locations, 4 replications) and oat trials; no sport or tournament application.
