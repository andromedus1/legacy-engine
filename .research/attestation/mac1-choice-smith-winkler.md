---
source_handle: mac1-choice-smith-winkler
fetched: 2026-12-20
source_url: https://Www.Gwern.net/doc/statistics/decision/2006-smith.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Smith & Winkler (2006), The Optimizer's Curse, Management Science 52(3):311-322 (full text, third-party PDF copy)

Sections read: abstract, 1 Introduction, 2 (2.1 examples, 2.2 claims of value added, 2.3 Proposition 1), 3 (3.1-3.5 Bayesian models and assessment), 4 related biases, 5 conclusions. Text extracted with pypdf (spaces lost in extraction; numbers checked against tables).

## Summary
The paper shows that ranking alternatives by unbiased value estimates and choosing the top one gives a chosen alternative whose true value is on average below its estimate (expected "postdecision surprise" is negative). Size grows with the number of alternatives and shrinks with the separation of true values. The remedy is to treat estimates as noisy data: put a prior on the true values, update by Bayes' rule, and rank by posterior means. Posterior means are weighted averages of the estimate and a prior mean, with weight set by the variance ratio of estimate to prior; when variance ratios differ across alternatives, the ranking can change.

## Key passages
- Section 2.1 (identical true values, independent normal unbiased estimates, sd 1): selecting the maximum of three estimates has expected value 0.85 sd; with four alternatives the expected disappointment is 103% of the sd of the estimates and with ten it is 154% (Figure 2 lists n=2 as 0.56).
- Section 2.1 / Figure 3 (three alternatives, true values at -D, 0, +D): expected disappointment falls with separation D, while probability of correct choice rises (D=0: 0.33 correct; D=1.0: 0.73; D=2.0: 0.92). The expected-disappointment column printed in the paper is wrong; see the erratum attestation.
- Section 2.1 on dependence: positive correlation among the estimates reduces expected disappointment; positive correlation among true values tends to increase it; with four alternatives and both correlations 0.5 or 0.75 expected disappointment remains 52% or 36% of the sd (Table 2).
- Section 2.2: simulation built on 38 Kodak decision analyses reported by Clemen and Kwit: with estimate sd of 5%, 10% or 25% of each value, the average claimed value added is $555M, $678M, $1,111M against $487M true value added (14%, 39%, 128% overstatement).
- Proposition 1 (Section 2.3): if estimates are conditionally unbiased, E[mu_i* - V_i*] <= 0, strictly negative if there is any chance of selecting a non-best alternative. No normality needed.
- Proposition 2 (Section 3): choosing the alternative with the highest posterior mean gives E[mu_i* - v_i*|V] = 0, so no expected disappointment. The key is "proper conditioning": unbiasedness holds conditional on the true values, not conditional on the observed estimates.
- Equations (4), (6a-b), (9): posterior mean = alpha_i V_i + (1 - alpha_i) prior mean, alpha_i = 1/(1 + sigma_V^2/sigma_mu^2).
- Section 3.2 / Figure 5(b): with variance ratios of 20% vs 50% for different alternatives, "the alternative with the highest value estimate Vi is not preferred when ranked by posterior means"; hard-to-estimate alternatives are passed over.
- Section 3.4 hierarchical model: when the prior mean is itself uncertain, estimates are shrunk toward the average of all estimates; weights w1 on the estimate, w2 on the prior mean, w3 on the average estimate.
- Section 3.5: needs a prior mean and a variance ratio for every alternative; the authors suggest assessing them by asking, before or after the analysis, what the decision maker would have expected and how uncertain they were, and illustrate weights of 80%-95% on the estimate for sd ratios of 20%-50%, "only as a representative range". They note true prior assessments are hard when alternatives evolve during the analysis.
- Section 4: the curse relates to winner's curse in auctions, survivorship bias, publication/reporting bias, and regression to the mean. The shrinkage differs from ambiguity aversion because it also adjusts low values upward.
- Section 5: documenting the optimizer's curse in field data is expected to be "quite difficult" (few firms record estimates; actual values hard to isolate); the authors suggest controlled laboratory experiments as an alternative.
