---
source_handle: mac1-choice-hayden-dirichlet-ab
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2508.08077
provenance: source-direct
substrate_confidence: source-direct
---
# Hayden and Armitage, Straightforward Bayesian A/B testing with Dirichlet posteriors (arXiv 2508.08077, Aug 2025)

Sections read: abstract, 1 Introduction, 3.2 chance to beat, 3.3 expected loss, opening of 4 simulations. Sections 2 and 3.4 onward only skimmed.

## Summary
Industry paper (Autotrader UK) describing a Dirichlet-Categorical "Bayesian histogram" posterior used as the standard analysis for A/B tests, with three reported metrics: chance to beat, expected loss, and quantile differences. It illustrates a limitation of chance to beat: two comparisons can have the same chance to beat but different magnitudes of possible loss.

## Key passages
- Intro: stakeholders ask "what is the probability Group A is better than Group B?" and "if we're wrong and put into production the worse feature, what do we stand to lose?"; the latter is answered by expected loss (credited to a 2015 Stucchio white paper).
- 3.2: "While the chance to beat is a nice metric, it has some issues." Two posteriors for the difference in means, one narrow and one wider, "both ... have the same chance to beat ... 95% of the total area"; the wider one "represents a high-risk-high-reward scenario": "The expected value of the difference in the wider distribution is higher, but it co-occurs with increased probabilities towards more extreme negative differences"; "Simply reporting the Pr(E > C) might not be a sound business decision."
- 3.3: expected loss is the integral of the shortfall over the part of the posterior where the chosen option is worse; "the loss is sensitive to both the probability and the magnitude".
- 4.1: accuracy of approximations checked against a numerically computed "ground truth" in 10,000 simulations of hurdle-type distributions; the Dirichlet approximation compared with a normal approximation and a bootstrap.
