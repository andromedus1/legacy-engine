---
source_handle: mac1-obs-sangari-cyber-delay
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2201.10348
provenance: source-direct
substrate_confidence: source-direct
---
# Sangari & Dallal 2022 — Correcting for Reporting Delays in Cyber Incidents (arXiv:2201.10348)

Read: abstract, introduction, the stationarity test and non-stationary modelling passage, the conclusion and the year-ahead validation passage. Algorithm details and most figures were not read.

## Summary
A non-epidemic application of delay-distribution correction: estimate the lag between incident date and reporting date in a historical cyber-incident database, fit it with a parametric mixture over rolling windows, and scale recent counts up by the expected unreported share.

## Key passages
- Abstract: "this correction shows an increase in the number of cyber events in recent months rather than the decline suggested by reported counts."
- Setting (s1): "most events are often reported many months or years after the event actually occurred, resulting in biased data"; one incident occurred in 2014 and was reported in 2018; "Smaller cyber events may never be reported at all".
- Non-stationarity (s4): run on two-year windows centred at different times, "This showed that the delay distribution is non-stationary"; handled by fitting parametric distributions "over monthly rolling two year windows".
- Delay shape (s6): "the true distribution of reporting delays appears to be bi-modal ... a mixture of two distributions: one for incidents that are discovered immediately, modeled by an exponential distribution, and one for incidents that are not immediately discovered, modeled by a normal distribution."
- Validation by later data (s5): year-ahead correction factors computed from one year's fit were compared with the next year's counts: "Whereas the 2017 year ahead corrections initially show close agreement with the 2018 counts, more recent year ahead corrections underestimate the 2018 counts. On the other hand, the 2018 year ahead corrections generally overestimate the 2019 counts, except for the most recent months, which show close agreement."
- Trade-off noted: the empirical delay distribution "has fewer data points for more recent two year windows", so weights are used; removing them "might [give] better estimates for recent months" but "would come at the cost of more parameter instability and worse validation plots (overfitting)".
