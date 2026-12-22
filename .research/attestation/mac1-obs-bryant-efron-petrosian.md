---
source_handle: mac1-obs-bryant-efron-petrosian
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2010.02935
provenance: source-direct
substrate_confidence: source-direct
---
# Bryant, Osborne & Shahmoradi 2020 — How unbiased statistical methods lead to biased scientific discoveries: A case study of the Efron-Petrosian statistic applied to the luminosity-redshift evolution of Gamma-Ray Bursts (arXiv:2010.02935, MNRAS)

Read: abstract, introduction, methods overview, and the Monte-Carlo section and discussion (pp.12-14). Re-analysis sections 3 (per-study re-analyses) were read only by headings and search.

## Summary
A truncation-correcting nonparametric method (Efron-Petrosian) for estimating a distribution from data recorded only above a detection threshold is shown, by a Monte Carlo with known truth, to produce a spurious correlation when the detection threshold used in the correction is set too low.

## Key passages
- Abstract: "the inappropriate use of this statistical method can lead to biased conclusions when the assumptions under which the method is valid do not hold ... the effects of detection threshold has been likely significantly underestimated in the majority of previous studies. This underestimation ... leads to severely-incomplete LGRB samples that exhibit strong apparent luminosity-redshift or energetics-redshift correlations."
- Method scope (s2): the method is "widely used to study observational data sets subject to truncation and censorship".
- Simulation with no true correlation (s4, p.13): with the threshold set at 50% detection probability the statistic gives alpha = 0.11 ± 0.24 ("remains relatively unbiased even when the detection threshold is not a sharp cutoff ... only for as long as the detection threshold is not significantly underestimated"); with a threshold like the earlier studies' (only about 1% of the synthetic sample falls below it) alpha = 1.55 ± 0.21, "7 sigma", and 1.72 ± 0.16 at over 10 sigma for the second variable pair, "contradicting the a priori assumption" of no correlation.
- Discussion (p.13): "an underestimation of the effective detection threshold by even less than a factor of two can create artificial correlations"; the fitted slopes of earlier studies "resembles their chosen detection threshold", which the authors read as the correlation being an artifact of the chosen thresholds.
- Limitation of the method (p.13): "the detection threshold is not a single cutoff ... but rather a dispersed set of detection probabilities"; handling that "is impossible with the original method of Efron-Petrosian and requires parametric modeling".
