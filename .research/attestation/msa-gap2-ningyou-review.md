---
source_handle: msa-gap2-ningyou-review
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1904.01934
provenance: source-direct
substrate_confidence: source-direct
---

Ning and You (2019), 'Optimization under Uncertainty in the Era of Big Data and Deep Learning: When Machine Learning Meets Mathematical Programming' (review, Cornell). Sections read: Abstract, Intro start, 2.1-2.3 (stochastic programming, robust optimization), 3.4 (scenario optimization), theorem statement.

## Key passages

- Abstract: reviews data-driven distributionally robust optimization, chance-constrained programs, robust optimization, and scenario-based optimization.
- 2.1: two-stage stochastic programming 'is computationally expensive to solve because of the growth of computational time with the number of scenarios'.
- 2.3: robust optimization 'does not require accurate knowledge on probability distributions of uncertain parameters. Instead, it models uncertain parameters using an uncertainty set ... hedge against the worst case within the uncertainty set'; worst case may be largest constraint violation, lowest asset return, or highest regret. 'The conventional box uncertainty set is not a good choice since it includes the unlikely-to-happen scenario where uncertain parameters simultaneously increase to their highest values'; budgeted sets introduced to control size/risk attitude.
- 3.4: 'scenario-based optimization does not require the explicit knowledge of probability distribution'; it 'can be regarded as a special type of robust optimization that has a discrete uncertainty set consisting of uncertainty data', with a probabilistic guarantee tied to number of decision variables n and number of sampled data N (theorem, eq. 15). Mixed-integer cases need many scenarios.
- No game or tournament application.
