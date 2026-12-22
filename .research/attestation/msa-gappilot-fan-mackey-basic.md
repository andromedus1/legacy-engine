---
source_handle: msa-gappilot-fan-mackey-basic
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/1508.01280
provenance: source-direct
substrate_confidence: source-direct
---
# Fan & Mackey — Empirical Bayesian analysis of simultaneous changepoints in multiple data sequences

Read abstract, introduction and model-setup sections (text extracted).

## Summary
BASIC: a Bayesian framework with a hierarchical changepoint prior, exchangeable across sequences, capturing the tendency of changepoints to co-occur at the same positions in related sequences; posterior sampling and maximisation algorithms; empirical-Bayes hyperparameter selection by Monte Carlo EM. Applied to DNA copy-number data and S&P 500 stock volatility 2000-2009.

## Key passages
- Abstract: "changepoints occurring at the same positions across related data sequences"; "a changepoint prior to capture the co-occurrence tendency".
- Introduction: each sequence is modelled with discrete changepoints between which data are homogeneous; a latent per-position variable q_t governs changepoint frequency; the number and locations of changepoints are not known a priori.
- Introduction: contrasts with methods that need user-specified priors or a number of parameters growing with the number of sequences; BASIC's prior is exchangeable across sequences.
- Examples are genomic and financial; no game data.
