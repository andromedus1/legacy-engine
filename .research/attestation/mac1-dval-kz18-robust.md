---
source_handle: mac1-dval-kz18-robust
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1805.08593
provenance: source-direct
substrate_confidence: source-direct
title: Confounding-Robust Policy Improvement (Kallus & Zhou, arXiv v3)
---

# Attestation: Confounding-Robust Policy Improvement (Kallus & Zhou, arXiv v3)

## Summary

Read the abstract, introduction, related-work paragraph on sensitivity analysis, section 4 (framework), the uncertainty-set definition, and sections 7.1-7.2 (simulations and the Women's Health Initiative case study). Policy value and regret are not point-identified under unobserved confounding; the method minimises the worst-case estimated regret against a baseline policy over an uncertainty set of inverse-propensity weights defined by a marginal sensitivity model with odds-ratio bound Gamma (Gamma=1 means unconfoundedness, Gamma=infinity no restriction). Gamma is a user-chosen input that can be calibrated against omitted observed variables. Simulations use n=200 observations and 50 replications; the case study learns policies from an observational study (n=48,458 complete cases) and evaluates on a randomised trial (n=13,594).

## Key passages

- Abstract: 'since policy value and regret may not be point-identifiable, we study a method that minimizes the worst-case estimated regret of a candidate policy against a baseline policy over an uncertainty set for propensity weights that controls the extent of unobserved confounding.'
- Section 4 (eq. 2): marginal sensitivity model bound 'Gamma^-1 <= odds ratio <= Gamma'; 'Note that Gamma = 1 corresponds to unconfoundedness ... and Gamma = infinity to no restriction at all.' The choice of Gamma 'can be calibrated using, e.g., the method of Hsu and Small (2013)'.
- Section 3: the value of Gamma can be phrased as whether one has omitted a variable that could change treatment probability 'by as much as, say, gender or age can in the observed data'.
- Section 1: observational studies suggested a 40-50% reduction in coronary heart disease incidence from hormone therapy while the randomised arm 'had to be stopped early due to a dangerously elevated incidence of CHD'.
- Section 7.1: 'For each of 50 replications, we generate an observational dataset of n = 200 ... and compute the true value of each learned policy (by using the known counterfactuals, which we generated)'; Gamma varied over a grid from 0.1 to 5.
- Section 7.1: 'the worse performance of IPW and GRF does not imply an issue with the algorithms themselves but rather with relying on the assumption of unconfoundedness when it in fact fails to hold.'
- Section 7.2.3: when treatment is almost uniformly bad the method 'cannot offer improvement over control as it is likely indeed best to treat no one'; when almost uniformly good, 'as our approach defaults to less treatment it achieves worse performance than policies that treat often such as IPW'; in between it 'achieves both safety and, for moderate values of Gamma, improvement.'
- Section 7.2.2: out-of-sample evaluation uses an unnormalised Horvitz-Thompson estimator on the randomised trial where treatment probability was 1/2.
