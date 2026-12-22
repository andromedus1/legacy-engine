---
source_handle: msa-gapobs-almalik-copas
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2007.15955
provenance: source-direct
substrate_confidence: source-direct
---
# Almalik, Zhan, van den Heuvel 2020 — Copas' method is sensitive to different mechanisms of publication bias (arXiv:2007.15955)

Read: abstract, introduction, section 2.1 (Copas model) and start of 2.2 (PDF pp.1-4 text-extracted). Simulation results not read.

## Summary
Describes the Copas selection model and shows by simulation that it is not robust to publication-bias mechanisms other than the one it was studied under.

## Key passages
- Abstract: "We show through simulations that Copas' method is not robust against other realistic mechanisms. This questions the usefulness of Copas' method, since publication bias mechanisms are typically unknown in practice."
- Intro: "Selection model approaches implement a conditional or weighted likelihood function for estimation, where the weights are based on the selection mechanism".
- Sec 2.1: study effect D_i = theta + U_i + eps_i; selection model Z_i = alpha + beta/S_i + delta_i, "D_i only being published when Z_i > 0"; delta_i correlated with eps_i (rho). "studies with smaller standard errors have a higher probability of being published".
- Sec 2.1: "By studying a grid of different values for alpha and beta>0 ... the sensitivity of the pooled estimator theta-hat on alpha and beta can be investigated"; selection bias tested with an Egger-type likelihood-ratio test.
- Intro: Copas preferred over Trim and Fill in a 157-meta-analysis comparison (Schwarzer et al. 2010) because it 'produced larger standard errors', as reported by this paper.
