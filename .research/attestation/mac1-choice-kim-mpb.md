---
source_handle: mac1-choice-kim-mpb
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2207.07533
provenance: source-direct
substrate_confidence: source-direct
---
# Kim, Kim, Song, Selection of the Most Probable Best (arXiv 2207.07533v2, April 2024)

Sections read: abstract and 1 Introduction (to the discussion of plug-in algorithms). Remaining sections (large-deviations analysis, algorithms, numerical experiments) not read.

## Summary
In expected-value ranking and selection where all alternatives share an uncertain input model, defines the most probable best (MPB) as the alternative with the largest probability of being optimal under the distribution of the input parameters, and designs sampling algorithms to find it. The introduction classifies ways of handling input uncertainty in selection.

## Key passages
- Intro: three groups of existing approaches: (1) apply a risk measure over the input-model estimation error to each alternative's performance and compare risk values (a risk-neutral measure, i.e. the mean, or conditional value at risk); (2) distributionally robust: assume an ambiguity set and select the best worst-case; (3) give a probability guarantee that the choice made under the best input estimate is truly optimal, which "may be lower than the desired level" when input error is large. The MPB "does not fit in any of the three categories".
- Intro: if the distribution is a Bayesian posterior, the MPB "can be considered the optimal Bayes or maximum a posteriori decision rule", with utility an indicator that the alternative is the best.
- Intro: if the MPB's preference probability "clearly dominates", risk is low; if several alternatives have close preference probabilities, collecting more input data may reduce the risk of a suboptimal decision.
- Intro: the concept of the most probable best has been applied in medical decision-making literature (probability that each treatment is most cost-effective).
- Intro: plug-in sampling algorithms are asymptotically optimal only for static allocation, and "the plug-in algorithm's performance may be far from optimal."
- Uses the terms "input uncertainty" and "preference probability".
