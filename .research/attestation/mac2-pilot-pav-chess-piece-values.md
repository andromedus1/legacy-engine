---
source_handle: mac2-pilot-pav-chess-piece-values
fetched: 2026-12-20
source_url: https://arxiv.org/html/2509.04691v2
provenance: source-direct
substrate_confidence: search-summary
---
# Pav — Inferring Piece Value in Chess and Chess Variants (arXiv:2509.04691v2)

Substrate note: a tool-processed extract (WebFetch summary) of the first 100,000 characters of the arXiv HTML page; not read directly.

## Summary
Estimates relative piece values by logistic regression on Lichess game outcomes for standard chess and four variants, using published Glicko-2 ratings as a control for player skill.

## Key passages (as reported by the extract)
- Rating control: "We use the published player ratings to control for the confounding effect of differential player skill."
- Measurement error: ratings are noisy and attenuate coefficients; the paper uses simulation extrapolation (SIMEX) and regression calibration, estimating rating noise at about 58 points for standard chess (34 for Chess 960).
- Data: about 4.1 million standard games before filtering (2013-2014), filters of at least 50 recent games per player, ratings of at least 1200.
- Limits: observational, so causal claims are limited; a skilled player "can make better use of a piece advantage"; bootstrap intervals "somewhat misleading"; estimates shift with snapshot filters by "many standard errors".
