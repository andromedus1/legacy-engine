---
source_handle: mac1-choice-akm-winners
fetched: 2026-12-20
source_url: https://ies.keio.ac.jp/upload/InfOp.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Andrews, Kitagawa, McCloskey, Inference on Winners (working-paper draft dated 22 December 2021; published QJE 139(1) 2024)

Sections read: abstract, 1 Introduction, 2 stylized example (opening), 6 Application: charitable giving (all, including simulation tables 3-7). Sections 3-5 and 7 and the appendices were not read in detail. The draft differs from the published QJE version in unknown ways; a version-dating caveat applies.

## Summary
The paper treats inference on the true effect of the option that looked best in the data. Conventional estimates are biased upward and conventional confidence intervals can under-cover, more so with many options. It develops (a) conditional estimators and intervals valid given which option was selected, (b) projection intervals valid on average over possible selections (wider than conventional ones), and (c) hybrid intervals combining both. It notes that conditional procedures coincide with conventional ones when no winner's curse arises, e.g. one option vastly better. It also states that the goal is to evaluate the recommended option taking the selection rule as given, not to improve the rule.

## Key passages
- Intro: winner's curse previously discussed for genome-wide association studies and online A/B tests; conditional validity "is more demanding but may be desirable... when one wants to ensure validity conditional on the recommendation made to a policy maker."
- Intro: sample splitting gives conditional validity but the split-sample target is more variable and the procedure is inefficient; the paper's conditional procedures dominate it (supplement).
- Intro: projection intervals are "wider than conventional confidence intervals even when the latter are valid", but outperform conditional intervals when there is no clear best; hybrids are typically shorter than both in calibrated simulations.
- Intro, neighborhood application: empirical Bayes corrections used in the applied literature "are reduced, but not eliminated"; Bayesian arguments imply EB corrects the winner's curse "when the normal prior matches the distribution of true effects, but not in general otherwise."
- Section 6 (Karlan and List fundraising experiment, 37 arms including control, 50,083 people): best arm naive estimate $1.52 per donor, conventional 95% CI [0.83, 2.20].
- Simulation calibrated to those data (10,000 bootstrap draws): 31 of 37 arms won in at least one draw; 12 arms won in at least 1%; the arm with the best estimate in the original data, (1,3,2), won 16.0% of draws and the most frequent winner, (2,1,3), won 18.9% (Table 3).
- Table 4: naive estimator median bias 0.61 and overestimated the selected arm's true value in essentially every draw; median-unbiased and hybrid estimators had median bias -0.18, with median absolute error 0.65 and 0.64 against 0.61 for the naive one.
- Table 5: unconditional coverage of nominal 95% intervals: naive 0.92, projection 1.00, conditional 0.97, hybrid 0.97; median lengths (trimmed) 1.88 naive, 3.08 projection, 2.69 conditional, 2.52 hybrid.
- Table 6: naive conditional coverage ranges from 0.99 to 0.65 depending on which arm won; the lowest were arms that rarely win.
- Table 7: for the best arm, conditional (trimmed) interval [0, 1.42]; untrimmed conditional estimate -7.49 with interval [-47.66, 1.42]; hybrid estimate 0.20, interval [0.19, 1.47]. The authors read this as: the winner will "likely raise some revenue, but substantially less than would be expected based on the naive estimates".
- Footnote 15: the setting is hard for the normal approximation, with about 20 nonzero outcomes per arm out of about 930 observations.
