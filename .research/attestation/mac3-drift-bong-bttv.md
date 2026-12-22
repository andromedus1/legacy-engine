---
source_handle: mac3-drift-bong-bttv
fetched: 2026-12-21
source_url: https://www.stat.cmu.edu/cmsac/conference/2019/assets/pdf/BTTV.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Bong, Li, Shrotriya, Efficient Estimation of Distribution-free dynamics in the Bradley-Terry Model (CMSAC 2019 / NeurIPS 2019 workshop version)
---

# Attestation: Bong, Li, Shrotriya — time-varying Bradley-Terry by penalised differences

## Summary

Read from the 13-page PDF text: abstract, sections 1 to 3, the synthetic and NFL experiments (sections 6 to 7), conclusion. Proofs and algorithm sections skimmed. Fits one score vector per time point with a convex penalty on the change between adjacent time points; penalties compared are the l1, l2 and squared l2 norms.

## Key passages

- Eq (3): minimise the negative log-likelihood summed over time plus lambda times the sum of h(beta(t+1) - beta(t)), "if T = 1 and lambda = 0 then equation (3) reduces to the same objective as the original (static) Bradley-Terry model"; the l1 penalty "imposes a piecewise constant structure on the paths", the squared l2 "produces the smoothest paths". The tuning parameter lambda is chosen by leave-one-out cross-validation.
- Sec 6.2 synthetic (N = 10 teams, T = 10 time points, true paths from a Gaussian process): the dynamic model's estimates "recover the comprehensive global ranking of each team better than 'win rate' and vanilla Bradley-Terry model, and meanwhile give more stable paths over time". The comparison baselines are the per-time-point win rate and a Bradley-Terry fit at each time point, not a pooled fixed window.
- Sec 7 (NFL, five seasons 2011-2015, 32 teams, 16 games each, so 16 entries filled per time point): the model's season-end top ten matched "between 6 to 9 of the top 10 ELO teams"; the authors state that differences "are difficult to interpret" because the methods differ; no predictive scoring is reported.
- No comparison against a fixed window, a hard cut or an exponential-decay baseline on later-result prediction is reported. The paper is a benchmark-tool proposal ("minimalist benchmarking tool").
