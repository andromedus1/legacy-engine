---
source_handle: mac1-obs-efron-petrosian
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/astro-ph/9808334
provenance: source-direct
substrate_confidence: source-direct
---
# Efron & Petrosian — Nonparametric Methods for Doubly Truncated Data (arXiv:astro-ph/9808334)

Read: abstract, introduction, and the opening of section 2 (problem setup, independence hypothesis). The permutation-test derivations, the MCMC sections and the quasar analysis (section 6) were not read.

## Summary
Nonparametric testing and estimation for data recorded only when the measured value falls inside a known interval that depends on a covariate (truncation), extending Lynden-Bell's one-sided estimator.

## Key passages
- Abstract: quasars "are only observed if their luminosity occurs within a certain finite interval, bounded at both ends, with the interval varying for different observations"; methods "extend some known techniques for data that is only truncated on one side, in particular Lynden-Bell's estimator and the truncated version of Kendall's tau statistic."
- Truncation defined (s1): "Truncation means that we would not have learned of y_i's existence if it fell outside of region R_i."
- Two questions (s1): test whether the response is independent of the covariate; "Assuming independence, how can we estimate the marginal distribution of the y_i's?"
- Appearance of dependence (s1): in the motivating plot "a strong positive dependence between redshift and luminosity ... is forced on us by the truncation limits".
- Known limits (s2): "observation y_i restricted to a known region R_i = [u_i, v_i]"; the quadruplets are "observed independently of one another"; the null hypothesis is that without truncation the y values are i.i.d. from one density f.
- One-sided case (s1): closed-form solutions; Lynden-Bell's estimator "is closely related to the Kaplan-Meier estimate for censored data"; the two-sided case "is less tractable"; Lynden-Bell's method "is completely nonparametric ... but it can be quite inefficient in some circumstances."
