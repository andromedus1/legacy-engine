---
source_handle: msa-gapchoice-sbc-talts
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1804.06788
provenance: source-direct
substrate_confidence: source-direct
title: Validating Bayesian Inference Algorithms with Simulation-Based Calibration
---

# Attestation: Validating Bayesian Inference Algorithms with Simulation-Based Calibration

## Summary

Talts, Betancourt, Simpson, Vehtari, Gelman: Validating Bayesian Inference Algorithms with Simulation-Based Calibration. Read abstract, introduction and the opening of the SBC section; later diagnostics sections not read in detail. SBC checks a Bayesian algorithm by repeatedly drawing parameters and data from the generative model, running inference, and checking that rank statistics of the true parameter within posterior draws are uniform.

## Key passages

- Abstract: 'a general procedure for validating inferences from Bayesian algorithms capable of generating posterior samples.'
- Sec 3: 'SBC requires just one assumption: that we have a generative model for our data.'
- Sec 3: SBC is 'based on comparing histograms of rank statistics to the discrete uniform distribution that would arise if the analysis has been correctly implemented.'
- Sec 3: 'any deviation from the uniformity of the computed posterior CDF values indicates a failure in the implementation of the analysis.'
- Sec 3: 'This calibration ensures that certain one dimensional test statistics are correctly distributed under the assumed model' (calibration is relative to the assumed model).
