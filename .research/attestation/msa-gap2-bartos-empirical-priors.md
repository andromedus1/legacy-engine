---
source_handle: msa-gap2-bartos-empirical-priors
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2306.11468
provenance: source-direct
substrate_confidence: source-direct
---

Bartoš, Otte, Gronau, Timmers, Ly, Wagenmakers (2023 preprint), 'Empirical prior distributions for Bayesian meta-analyses of binary and time to event outcomes' (stat.ME). Sections read: Abstract, 1 Introduction, 2-3 methods (data, candidate priors), start of Results incl. topic comparison, 5 Example header.

## Summary

Uses the Cochrane Database of Systematic Reviews (close to half a million trial outcomes) to fit discipline-wide and subdiscipline-specific prior distributions for mean effect mu and heterogeneity tau; half of data to estimate family parameters, half to select the best-performing families.

## Key passages

- Abstract: 'Bayesian model-averaged meta-analysis allows quantification of evidence for both treatment effectiveness mu and across-study heterogeneity tau.'
- Methods: 'We considered two distributional forms for the mean effect size parameter mu: a Normal distribution centered at zero with free standard deviation parameter, and a Student's t-distribution centered at zero with free scale and degrees of freedom parameters.' tau candidates: Half-Normal centered at zero, Inverse-Gamma, Gamma; parameters by maximum likelihood.
- Results: 'notable heterogeneity across topics ... the prior distribution for the meta-analytic mean mu in the Oral Health topic is as much as six times wider than the prior distribution for the Heart topic' (domain-specific spread differs).
- Finding in abstract: most binary-outcome meta-analyses are more consistent with absence of effect or heterogeneity; time-to-event ones with presence.
- Implementations in R and JASP.
- Note: priors on mu are zero-centred (spread only, no direction); no game or sport application.
