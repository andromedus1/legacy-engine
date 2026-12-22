---
id: feature-deck-rankings-excluded-history-in-priors
kind: feature
stage: drafting
tags: [deck-rankings, methodology-review]
parent: null
depends_on: []
release_binding: null
gate_origin: null
created: 2026-12-22
updated: 2026-12-22
---

# Deck Rankings: settle whether ban-exposure history may reach the page through priors

## Brief

Methodology review `methodology-review-deck-rankings-taxonomy-eras`, finding MR-DRTE/METH-017
(supported, major; raised by the review's assessor, counts reproduced by the host): match
history that the localized-ban policy excludes from direct evidence still reaches the Deck
Rankings page. A pairing with no current matches publishes a pre-boundary value, and that value
is computed over all earlier history, including the ban-exposure periods the policy removes
from direct evidence for the same decks. The floor call reads single pairings and is the most
exposed.

The operator accepted the recommendation to file this item on 2026-12-22 ("i approve"), for
design only. Nothing here is implemented without feature design and a PR.

Design has two steps, in this order:

1. Settle the intent. Two finished contracts bear on it and may or may not intend the present
   behaviour. `epic-recurrent-stable-era-evidence-interval-consumption` permits a
   pre-disturbance prior whose rows are disjoint from current observations.
   `feature-ban-localized-evidence-recovery` excludes the contaminated exposure interval for
   materially affected decks and says recovered evidence may not reintroduce history/prior
   overlap. Neither says whether exposure-interval matches may inform a prior. This is an
   operator decision, taken in design with the options and their consequences laid out.
2. Design the outcome of step 1: either exclude exposure-interval matches from pre-boundary
   values (and say what a pairing publishes when nothing admissible remains), or keep the
   behaviour and disclose it on the page and in the runbook.

## Authorised scope

Decision record: `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`,
"Operator decisions, tranche 3 packet (2026-12-22 UTC)".

| Finding | Authorised (design only) | Evidence it rests on |
|---|---|---|
| MR-DRTE/METH-017 | Settle whether the two contracts intend excluded exposure history to reach the page through priors, then design either the exclusion or the disclosure. | Of about 1,470 served pre-boundary cells among eligible decks, about 500 rest on pairing history entirely inside localized-ban exposure gaps and about 190 partly; about 440 to 460 have no earlier pairing matches and publish a historical marginal. Of the 24 decks whose floor is decided by a pre-boundary cell, 20 use some excluded history and 12 only excluded history (host and assessor agree exactly). The assessor's re-estimate with that history removed changes 19 worst opponents and moves the floor leader from 4c (no Red) Midrange (47.53%) to Esper Delver (50.00%); the performance leader is unchanged. The host has not rerun the re-estimate. |

## Constraints for design

- The re-estimate is a sensitivity result. It shows the floor call depends on this history, not
  that removing it picks better decks. Only 162 later matches touch a pre-boundary prediction
  at the six frozen origins, so a forward test would be weak (METH-015, stated limit).
- A discounted prior can legitimately admit information unsuitable as direct evidence; that is
  the strongest argument for keeping the behaviour, and design should weigh it.
- The pre-boundary scan covers all earlier history, not the preceding stable era. Design
  should say which window a pre-boundary value may use.
- The floor call is relabelled by `feature-deck-rankings-call-honesty` (METH-001) and pairing
  directions are reconciled by `feature-deck-rankings-reciprocal-pairings` (METH-013). With the two directions reconciled, the assessor finds the leader change survives when exposed pairing rows are excluded but not when exposed rows are also excluded from historical marginals (the floor leader returns to 4c (no Red) Midrange). The intent decision must cover both pairing rows and marginal contributors. A 50% floor after exclusion can be set by a cell with no evidence at all; the page must distinguish that from a historical or current value. Coordinate the three.
- Boundary detection at the densities in use is not calibrated (METH-016, stated limit,
  calibration study deferred). The review record asks for that deferral to be revisited once
  this design settles how boundaries feed the page.
- Evidence: `scripts/methodology_review/tranche3_gaps.py`, `tranche3_gaps.json`,
  `scripts/methodology_review/codex_assessment_6_tranche3_drafts.md`.

Delivery surface: `src/legacy_engine/analytics/matchup.py` (`_cross_era_prior`),
`src/legacy_engine/analytics/eras/consume.py`, `src/legacy_engine/analytics/affectedness.py`,
`src/legacy_engine/advisory/deck_ranking_projection.py`,
`scripts/refresh_best_call_ranking.py`, `docs/analysis/best-call-ranking.md`.

## Simplification opportunity

If exposure-interval history is excluded everywhere, the direct-evidence path and the prior
path can share one admissibility rule instead of two. Whether that holds depends on step 1.

## Research origin

Review record `methodology-review-deck-rankings-taxonomy-eras`; tranche 3 synthesis
`.research/analysis/campaigns/metagame-advice-comparison-t3/parent.md` (background, not a
specification).
