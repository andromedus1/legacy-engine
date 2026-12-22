---
source_handle: mac2-unit-glickman-glicko
fetched: 2026-12-20
source_url: http://www.glicko.net/glicko/glicko.pdf
provenance: source-direct
substrate_confidence: source-direct
title: The Glicko system (Glickman; author's six-page description)
---

# Attestation: Glickman — The Glicko system

## Summary

Whole six-page document read. It defines the Glicko rating (rating plus a rating deviation, RD), the update formulas per rating period, the effect of inactivity on RD, the expected-score formula that accounts for both players' uncertainty, a credible interval for a rating, and advice on parameter choices.

## Key passages

- p1-2: Elo's problem addressed: a rating's reliability differs between a returning player and an active one; Glicko adds RD, "in statistical terminology, a standard deviation, which measures the uncertainty in a rating". The Elo system "turns out to be a special case".
- p2: "game outcomes always decrease a player's RD, and ... time passing without competing in rated games always increases a player's RD"; rating changes are not zero-sum between opponents; "The Glicko system works best when the number of games in a rating period is moderate, say an average of 5-10 games per player in a rating period."
- p3: an unrated player starts at rating 1500, RD 350 ("the RD of 350 in particular can be determined through optimizing predictability of game outcomes"); RD at the start of a period = min(sqrt(RD_old^2 + c^2), 350).
- p3-4: update r' = r + q/(1/RD^2 + 1/d^2) * sum g(RD_j)(s_j - E_j), RD' = sqrt((1/RD^2 + 1/d^2)^-1); multiple games against the same opponent are treated as games against several opponents with the same rating and RD.
- p4: worked example: a 1500 player with RD 200 facing opponents rated 1400 (RD 30), 1550 (RD 100), 1700 (RD 300), winning one and losing two, moves to 1464 with RD 151.4.
- p5: expected outcome uses g(sqrt(RD_i^2 + RD_j^2)); 95% interval (r - 1.96 RD, r + 1.96 RD), described as a "credible" interval given the quasi-Bayesian derivation.
- p5-6: constant c "can be determined by optimizing predictive accuracy of future games", or by choosing how many rating periods it takes a typical player (RD 50) to become as uncertain as an unrated one (350): with 30 two-month periods, c = 63.2; a floor under RD (for example 30) is recommended so ratings can still change for frequent players.
