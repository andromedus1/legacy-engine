---
source_handle: msa-gappilot-kharrat-soccer-pm
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/1706.04943
provenance: source-direct
substrate_confidence: source-direct
---
# Kharrat, Lopez Pena, McHale — Plus-Minus Player Ratings for Soccer (arXiv 2017)

Read in full (PDF downloaded, text extracted; all sections 1-4 consulted).

## Summary
Describes the basic plus-minus statistic, then adjusted plus-minus as a regression (Rosenbaum 2004 attributed), then regularized adjusted plus-minus (Sill 2010 attributed) using ridge, and adapts it to soccer with goal-difference, expected-goals and expected-points responses. Applied to 11 European leagues, 20,868 games over up to 8 seasons (Table 1).

## Key passages (anchors: section numbers)
- Sec 1: the PM concept answers "how does a team perform with a player, compared to without the player?"; it does not use event data, only what happened to the target metric while the player was on the pitch.
- Sec 3.1: raw plus-minus ignores teammate and opponent strength; comparing players across teams with raw PM is "almost meaningless" (example: champion vs worst team).
- Sec 3.2: adjusted PM treats the segment of play (fixed set of players on pitch) as an observation; response is goal difference per 90 minutes; design matrix has +1 for home player, -1 for away player, 0 absent. The matrix X'X is well-behaved in basketball but, in soccer, singular or near-singular because few substitutions occur and the same player groupings (e.g. two centre backs) play together all season, so ordinary least squares fails.
- Sec 3.2: Sill (2010) solution is ridge regularisation; ridge shrinks coefficients of correlated predictors toward each other (lasso would not).
- Sec 4 / 5: ridge penalty and a time-weighting hyperparameter are chosen by 10-fold cross-validation on out-of-sample Brier score; the ridge fit uses the last two seasons.
