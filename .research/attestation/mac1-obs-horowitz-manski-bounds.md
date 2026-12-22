---
source_handle: mac1-obs-horowitz-manski-bounds
fetched: 2026-12-20
source_url: https://econwpa.ub.uni-muenchen.de/econ-wp/em/papers/9602/9602007.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Horowitz & Manski 1995 — Censoring of Outcomes and Regressors due to Survey Nonresponse: Identification and Estimation Using Weights and Imputations (working paper)

Read: abstract and introduction, Section 2 (outcome censoring, bound (2), weights and imputations, NLSY79 example with Table 1), Section 3 (joint censoring, NLSY79 unemployment-rate example), the opening of Section 4 (regressor censoring). Sections 5-7 and the appendix were not read.

## Summary
Derives sharp bounds on a population quantity when some sampled units are unobserved (survey nonresponse), without assumptions about the unobserved values, shows the bound width equals range times nonresponse probability, bounds the asymptotic bias of weighting and imputation estimators, and works two examples on the NLSY79 panel.

## Key passages
- Abstract (p.3): "Except in special cases, identification is possible only if one makes untestable assumptions about the distribution of the missing data. However, non-response does not preclude identification of bounds on population statistics."
- Bound (2), s2.1 (p.8-9): with z=1 if observed, E[g(y)] lies between E[g|z=1]P(z=1)+K0 P(z=0) and E[g|z=1]P(z=1)+K1 P(z=0), where K0 and K1 are the infimum and supremum of g; "the available survey data do not identify E[g(y)|A] but do restrict its value to an interval of width (K1 - K0)·P(z = 0|A)."
- Use of bounds as a check (p.9): "if the estimate lies outside the bound, an estimate with unambiguously smaller bias is always available, namely the bound endpoint nearer to it."
- Provenance (p.9): bounds of this form were used by Cochran, Mosteller and Tukey (1954) on nonresponse to the Kinsey survey; "the subsequent literature did not pursue the idea."
- Generic finding (p.4): "estimates using weights are potentially more biased than are those using imputations"; weights modify observed data and need not yield a logically possible value.
- Worked example, employment (s2.3, p.13-14): 6,812 sampled; 5,556 answered the 1991 employment question; 4,332 employed; P(z=1)=0.816, P(employed | responded)=0.780. Bound: 0.636 <= P(employed) <= 0.821 (width 0.185 = nonresponse rate 0.184); among ever-interviewed, 0.709 to 0.800.
- Sampling vs identification (p.14-15): Bonferroni 95% intervals for the bounds are 0.623-0.649 and 0.810-0.831; "identification is the dominant problem ... sampling variation is a second-order concern. ... this is the generic conclusion ... except in situations where the sample size is quite small or the response rate is very close to one."
- Weights as implicit assumption (p.16-17): the survey's sampling weights give 0.796, inside the bounds; this implies nonrespondents' employment probability 0.867, "0.087 higher than that for respondents", contrasted with a finding that panel drop-outs had lower employment rates.
- Joint censoring example, unemployment rate (s3.3, p.23-24): rate among responders in the labour force 297/4,629 = 0.064; effective response probability 0.787; bound 0.050 <= rate <= 0.263 (ever-interviewed: 0.057 to 0.164); weighted estimate 0.055. The upper bound is far above the point estimate because missing outcomes also remove labour-force membership.
- Regressor censoring (s4, p.25-29): when only x is missing the observed distribution of y among missing units restricts the unknown quantity, so the bound "typically is a proper subset of the bound under joint censoring" and may even be identified when that distribution is degenerate.
