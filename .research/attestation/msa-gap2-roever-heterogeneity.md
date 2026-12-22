---
source_handle: msa-gap2-roever-heterogeneity
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2202.12538
provenance: source-direct
substrate_confidence: source-direct
---

Röver, Sturtz, Lilienthal, Bender, Friede (2022 preprint), 'Summarizing empirical information on between-study heterogeneity for Bayesian random-effects meta-analysis' (stat.ME). Sections read: Summary, 1 Introduction, parts of 2 (model, prior-choice considerations), 4 Discussion, Appendix A/B headers.

## Summary

Extends the normal-normal hierarchical model so that a distribution is fitted to heterogeneity SDs (tau) across a set of past meta-analyses; the posterior predictive distribution of a new tau is used as a prior for tau in a future meta-analysis. The effect mean (mu) keeps a vague/uniform prior.

## Key passages

- Summary: 'the investigation of an empirical collection of heterogeneity estimates will not target the actual problem and will usually only be of limited use.'
- Intro: 'the former [mu] is commonly uncontroversial and a uniform (uninformative) specification is often appropriate, the latter [tau] may require more care, in particular in cases where only few studies are included.'
- Intro: Rhodes et al. and Turner et al. fitted fully Bayesian prediction-focused models; Turner used log-normal for binary outcomes, Rhodes log-Student-t for standardized mean differences.
- Sec 2: 'relevant, somehow representative data need to be identified'; inclusion criteria by outcome, effect measure, comparator; 'If ... there is some doubt about the direct relevance of the empirical data ... a more conservative distribution (e.g., a greater scale parameter) might be specified.' Mixture prior of informative and vague components proposed as robustification when the historical data may be unrelated.
- Sec 4 Discussion: example (Seide et al. dataset) 'should not be understood as a recommendation of any generality'; endpoint type may matter (mortality endpoints least heterogeneous in Turner et al.); empirical information is one of several aspects (tail behaviour, robustness, conservatism); half-normal appears to suit.
- No sport or game application.
