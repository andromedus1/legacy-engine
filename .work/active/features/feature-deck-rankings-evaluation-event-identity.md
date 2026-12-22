---
id: feature-deck-rankings-evaluation-event-identity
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

# Deck Rankings evaluation: count each event once

## Brief

Methodology review `methodology-review-deck-rankings-taxonomy-eras`, finding MR-DRTE/METH-018
(supported, major; raised by the round 1 assessor, duplicate counts reproduced by the host):
the same event published under two URLs is treated as two events. The evaluator removes
duplicate matches by event ID and match index and resamples event IDs as independent units, so
URL aliases survive both. One event (12852808) appears twice in the sealed confirmation set;
counting it once reverses the direction of the prior-strength comparison that the runbook and
the page cite as a reason for keeping the current strength.

The operator accepted the recommendation to file this item on 2026-12-22 ("i approve, let's
keep going"), for design only. Nothing here is implemented without feature design and a PR.

## Authorised scope

Decision record: `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`,
"Operator decisions, round 1 (2026-12-22 UTC)".

| Finding | Authorised (design only) | Evidence it rests on |
|---|---|---|
| MR-DRTE/METH-018 | Design a bounded correction: the evaluation counts each verified event once, and a corrected retrospective result is disclosed beside the original sealed result. | Sealed confirmation with one copy per event: 14 to 13 events, scored weight 92 to 85; scale 1 log loss 0.685469 to 0.689930, scale 2 0.686405 to 0.688760; equal-event difference (scale 2 minus 1) +0.000788 to -0.001191, interval [-0.007299, +0.005853] (assessor; not rerun by the host). Expanded confirmation has three duplicated events (12852808, 12853185, 12853222); its conclusion is unchanged. Since 2026-08-10 the snapshot holds 14 groups of identical publications: 15 extra publications, 480 list rows, 105 round rows (host and assessor agree). |

## Constraints for design

- The original sealed artifacts stay untouched. The corrected figures are retrospective and
  must be labelled so; they are not a fresh confirmation.
- Nothing here supports choosing the other prior strength. Both results are inconclusive.
- The runbook (`docs/analysis/best-call-ranking.md`, the paragraph on retaining scale 1) and the
  page's method text cite the confirmation direction; design decides the corrected wording,
  with `feature-deck-rankings-call-honesty` (METH-005, 008), which owns the validation panel.
- Identity rule: the assessor required identical decks, cards, standings and rounds plus date
  and numeric event suffix. League URLs reuse numeric suffixes and distinct same-day events
  exist; see `.work/backlog/bug-mtgo-event-url-alias-duplicates.md`. Fixing ingestion is that
  item's scope, not this one's; design should say whether this item depends on it or applies
  its own alias check inside the evaluation.
- The same aliases inflate support counts used elsewhere (a deck's match and list counts, the
  field). Those effects are noted for the minimum-evidence design in
  `feature-deck-rankings-call-honesty` (METH-002) and are not authorised for change here.
- Evidence: `scripts/methodology_review/codex_assessment_7_round1.md`, section 2.

Delivery surface: `src/legacy_engine/workflows/deck_ranking_evaluation.py`,
`scripts/evaluate_deck_rankings.py`, `docs/analysis/best-call-ranking.md`,
`scripts/best_call_ranking_template.html` (wording only).

## Simplification opportunity

If ingestion removes aliases at the source, the evaluation needs no alias logic of its own.

## Research origin

Review record `methodology-review-deck-rankings-taxonomy-eras`, round 1 assessment.
