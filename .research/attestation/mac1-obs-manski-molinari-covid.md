---
source_handle: mac1-obs-manski-molinari-covid
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2004.06178
provenance: source-direct
substrate_confidence: source-direct
---
# Manski & Molinari — Estimating the COVID-19 Infection Rate: Anatomy of an Inference Problem (arXiv:2004.06178, draft of April 13, 2020; journal version Journal of Econometrics 2021 not read)

Read: abstract, introduction, section 2.2 (monotonicity assumptions and bound widths), section 4 results (Table 2 and 3 discussion) and section 5 discussion. The test-accuracy algebra of section 2.1 and the data appendix were not read.

## Summary
A worked partial-identification example where who is observed (tested) depends on likely outcome: bounds on population infection rate from published testing counts, narrowed only by stated monotonicity assumptions, with the bounds' widths reported.

## Key passages
- Problem (s1): confirmed cases "have commonly been measured by rates of positive findings among persons who have been tested"; testing criteria "require demonstration of symptoms ... or close contact", giving "considerable reason to believe that some fraction of untested persons are asymptomatic or pre-symptomatic carriers", so the reported rate is lower than the actual rate.
- Logic (s1): "combining available data with credible assumptions easily yields a lower bound on the infection rate. The harder problem is to determine an upper bound that is both credible and informative."
- Width with no assumption (s2.2): "the bound on the population infection rate has width no smaller than P(Td = 0)"; on 6 April 2020 widths were greater than 0.995 (Illinois), 0.983 (New York), 0.988 (Italy); "the available data ... reveal almost nothing about the population infection rate. Moreover, a huge increase in the rate of testing would be required to substantially narrow the width of the bound."
- Assumptions that narrow (s2.2): testing monotonicity (infection rate among tested at least that among untested) and temporal monotonicity (cumulative infection cannot fall), the latter a monotone instrumental variable in the sense of Manski and Pepper (2000); the authors judge the situation "intermediate between the worst and best case scenarios".
- Results (s4): on 6 April 2020 bounds on infection rate [0.001, 0.517] Illinois, [0.008, 0.645] New York, [0.003, 0.510] Italy; "widths of the bounds range from 0.455 to 0.516 for Illinois, 0.48 to 0.637 for New York, and remains about 0.51 for Italy"; adding an expert-opinion assumption (asymptomatic share between 0.25 and 0.5) "does not lower the upper bound ... but slightly raises the lower bounds by a factor of (0.75)^-1".
- Derived quantities (s4): severe-outcome rates among the infected bounded at [0.001, 0.172] for hospitalisation, [0, 0.02] intensive care, [0.001, 0.086] death in Italy; the upper bound on fatality "is substantially lower than ... the fatality rate among confirmed infected individuals, which was 0.125".
- Discussion (s5): "bounds that have about width 0.5 in the current covid context"; narrower bounds "is logically possible to achieve only if one imposes stronger assumptions"; "We have not reported narrower bounds because we do not immediately see a credible basis to add assumptions"; borrowing data from other locations helps only "if the data are combined with assumptions that enable credible extrapolation across locations".
