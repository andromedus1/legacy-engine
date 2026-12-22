---
source_handle: mac1-obs-hohle-nowcast
fetched: 2026-12-20
source_url: https://staff.math.su.se/hoehle/pubs/hoehle_anderheiden2014-preprint.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Höhle & an der Heiden 2014 — Bayesian Nowcasting during the STEC O104:H4 Outbreak in Germany, 2011 (Biometrics, author preprint)

Read: abstract, introduction, Section 3 (time-homogeneous delay, Lawless estimator, Bayesian model), Section 6 (nowcast comparisons with scoring rules), Section 7 (discussion). Sections 4-5 (hierarchical model with change point, prior details) and web appendix only skimmed.

## Summary
Nowcasting of occurred-but-not-yet-reported hospitalisations during a 2011 outbreak: estimate the reporting-delay distribution from right-truncated data, scale up the incomplete recent counts, and compare methods against the final complete counts with proper scoring rules.

## Key passages
- Problem (s1, p.2): reporting delay between occurrence and availability in the surveillance database; "nowcasts"; framed as the occurred-but-not-reported-events problem of Lawless (1994), originating in actuarial claims-reserving.
- Lawless estimator (s3.1, p.6): reverse-time hazard g(d); MLE g-hat(d) = n.d / N.d; nowcast N-hat(t,inf) = N(t,T) / F-hat(T-t), "linked to inverse probability weighting"; if no events are reported yet for day t the nowcast is zero.
- Moving window (s3, p.5; s6, p.14): the delay distribution is estimated from cases in the last m+1 days; "If the window width m is very close to the maximum delay D, the MLE for the long delays may be based on few observations"; "a moving window based procedure remains a compromise between including only recent events and having enough events to obtain a reliable estimation."
- Evaluation design (s6.1, p.12): methods scored between 2011-06-02 and 2011-07-04, 330 nowcasts, against the complete counts known in retrospect, with log score, ranked probability score (RPS), median absolute deviation and share outside a 95% prediction interval; a discrete uniform predictive distribution serves as baseline.
- Table 1 (p.12), mean scores: RPS — bayes.notrunc 1.79; lawless 15.23; bayes.trunc 1.77; bayes.trunc.ddcp 1.39; uniform 95.10. Share outside 95% interval — 0.07, 0.16, 0.05, 0.09, 0.84.
- Naive-versus-corrected finding (p.13): "for the real outbreak data, the procedure ignoring truncation perform better for time points closer to 'now' (typically these being the more interesting ones to nowcast) than the purely right truncation adjusting method"; for simulated data with a stationary delay the truncation-adjusting procedures were better at all lags, "further indication that the delay distribution changed during the outbreak".
- Conclusion on non-adjustment (p.14): "ignoring truncation for the outbreak data is an ad-hoc way to compensate for the fact that, early in the outbreak, delays reduced significantly."
- Change in delays (p.15): "addressing right-truncation under the assumption of a time homogeneous delay distribution only provided small improvements ... because the actual delay pattern was time-varying, because of intervention measures to ensure faster reporting and other complex factors"; the model reflecting knowledge of the intervention (change-point) "showed better results".
- Over-flexibility (p.14): early in the outbreak the flexible delay model plus a quadratic term "leads to over-extrapolation"; "such flexible models are, however, difficult to identify" with few observations.
- Evaluation caveat (p.15): scoring "depend[s] on the specific time-period investigated"; "during outbreaks consistency is more important than accuracy ... and hence robustness is often more important than the best fit."
- Log-score pathology (p.13): the Lawless procedure and the MCMC-tabulated Bayes procedure had infinite mean log score because zero-probability predictive mass at the observed value.
- Operational use (s7, p.15): "The results of the nowcasts were circulated amongst the stakeholders at the RKI on a daily basis and were hence part of the body of evidence used to assess epidemiological trends each day."
- Software (s7, p.15): "the proposed methods are available in the R package surveillance (Höhle, 2007) as function nowcast."
