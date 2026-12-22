---
source_handle: mac1-strat-icm-validation
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2506.00180
provenance: source-direct
substrate_confidence: source-direct
---
# Kim, Empirical Validation of the Independent Chip Model (arXiv:2506.00180v2, 2025)

Read (PDF text extracted, 7 pp.): all sections.

## Summary
The independent chip model (ICM) converts chip stacks and a payout ladder into expected prize values (and finish-position probabilities) for the remaining players in a poker tournament. The paper scrapes results of thousands of events and checks the ICM against realised outcomes.

## Key passages
- Abstract: dataset of "over ten thousand events"; the ICM "performs more accurately than a baseline we propose"; "evidence of the ICM underestimating the performances of players with larger stacks while overestimating those who are short-stacked".
- Introduction: the ICM takes chip counts and payouts as inputs; "to our knowledge, the only peer-reviewed empirical validation of the ICM on real-world data to date" was a small-scale analysis of 25 events and 294 players, which found the ICM "does a fairly good job" with discrepancies by stack size; a second source found "reasonable agreement" with partly different discrepancies.
- Method: 2,500 end-of-day chip-count snapshots with results (33,478 players); for the stack-size test, situations with more than 10 players are filtered out leaving 1,504 snapshots and 9,962 players; residuals tested by two-sided one-sample t-test at 95%. Stated assumption: winnings and outputs are treated as independent although values within an event sum to one, so "the p-values and confidence intervals would be higher than what is reported".
- Experiment 1: mean squared error 6.77e-3 for the baseline versus 4.30e-3 for the ICM.
- Experiment 2 (Table III): mean residual large stacks +5.59e-3 (standard error 2e-3, p = 0.004); medium stacks -5.75e-4 (p = 0.642, not significant); small stacks -4.44e-3 (p < 0.001). Agrees with one earlier study for large stacks, with the other for small stacks.
- Introduction: tournament pay ladders reward risk-averse play ("keeping pots small ... staying out of trouble") unlike cash games.
