---
source_handle: mac1-choice-kamalbasha-bayes-ab
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2003.02769
provenance: source-direct
substrate_confidence: source-direct
---
# Kamalbasha and Eugster, Bayesian A/B Testing for Business Decisions (arXiv 2003.02769, 2020)

Sections read: abstract, I-III, IV-A (one-option model), V (decision metrics), VI (three business cases with tables I-III). Sections IV-B and IV-C and VII only skimmed.

## Summary
An industry paper (Avira) describing Beta-Binomial and related Bayesian models for A/B tests and three decision quantities computed from posterior samples: probability to be best, expected uplift, and expected loss. It validates its numbers against Google Optimize on one experiment and reports three business cases where decisions were made.

## Key passages
- Abstract: "For stakeholders, 'probability to be best' (with corresponding credible intervals) provides a natural metric to make business decisions."
- V-A: probability to be best "is defined as the probability that a variant has higher measure in comparison with all other variants"; computed as the share of paired posterior draws in which one variant exceeds the others; the winner is the variant with the highest probability.
- V-C: expected loss of choosing variant 1 over 2 is the mean over posterior draws of max((y2 - y1)/y1, 0), "typically calculated between the treatment variant and the control".
- VI-A (four discount levels, about 15,000 visitors and 134-149 conversions each, 53 days, uninformed prior): the 40% discount had probability to be best 0.58, mean improvement 12% with credible interval [-0.11, 0.40], expected loss 0.01; the 50% discount had probability best 0.06. The authors adopted the 40% discount. Credible intervals for improvement include zero for every variant.
- VI-A: the authors report matching Google Optimize's metrics "up to some insignificant rounding differences"; the tool's concrete model is unknown to them.
- VI-B: for revenue per visitor the probabilities to be best were 0.51 and 0.49; for gain per visitor 0.89 with expected loss 0.02; the progressive variant was put in production.
- No later follow-up of whether adopted variants performed as estimated is reported in the sections read.
