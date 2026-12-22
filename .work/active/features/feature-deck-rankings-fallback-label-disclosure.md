---
id: feature-deck-rankings-fallback-label-disclosure
kind: feature
stage: drafting
tags: [deck-rankings, methodology-review, ui]
parent: null
depends_on: []
release_binding: null
gate_origin: null
created: 2026-12-22
updated: 2026-12-22
---

# Deck Rankings: show when a recommended deck is defined by fallback labels

## Brief

Methodology review `methodology-review-deck-rankings-taxonomy-eras`, finding MR-DRTE/METH-014
(supported in part; raised to major in round 1 for the identity and auditability of the
recommended unit): a list that matches no deck rule is labelled by the most similar generic
pile, named with the list's colours. About 18.5% of current lists are labelled this way, and
the database does not record which route produced a label. The published floor pick,
4c (no Red) Midrange, is a candidate only because of such lists, and the page gives no sign
of it.

The operator accepted the recommendation to file this item on 2026-12-22 ("i approve, let's
keep going"), for design only. Nothing here is implemented without feature design and a PR.

## Authorised scope

Decision record: `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`,
"Operator decisions, round 1 (2026-12-22 UTC)".

| Finding | Authorised (design only) | Evidence it rests on |
|---|---|---|
| MR-DRTE/METH-014 | Design a disclosure of when a recommended deck depends on fallback labels and how much distinct evidence it has, coordinated with the minimum-evidence condition in `feature-deck-rankings-call-honesty`. | Floor pick: 61 of 69 lists and 180 of 220 match sides come from fallback labels; the candidate threshold is 176.11 match sides; both its matches against its deciding opponent are fallback lists; two of its three current lists are one result published twice. In the label sensitivity analysis every alternative treatment of fallback labels removes it from candidacy (3 of 3 scenarios). Since 2026-08-10: 1,883 of 10,164 lists are fallback labels, 91 conflicts, 124 `Unknown`. |

## Constraints for design

- Nothing shows these lists are mislabelled or that another grouping picks better decks. The
  authorised remedy is disclosure, not a change to the classifier, the grouping or candidacy.
  If design concludes candidacy should change, that needs its own decision.
- The label route is not stored; the review recovered it by re-running the classifier
  (`scripts/methodology_review/tranche3_label_kinds.py`, all 81,024 stored labels reproduced).
  Design decides how the route becomes available to the page.
- "Distinct evidence" must not count the same event twice
  (`feature-deck-rankings-evaluation-event-identity`, METH-018).
- The sensitivity analysis kept stored boundaries and did not re-run boundary detection; its
  scenarios are the host's chosen alternatives, not measured label error.
- Mockup-first applies (`.mockups/screens/feature-deck-rankings-fallback-label-disclosure/`).
- Evidence: `scripts/methodology_review/tranche3_labels.py`, `tranche3_labels.json`,
  `codex_assessment_7_round1.md` section 4.

Delivery surface: `src/legacy_engine/archetype/labeler.py`, `scripts/refresh_best_call_ranking.py`,
`scripts/best_call_ranking_template.html`, `docs/analysis/best-call-ranking.md`.

## Simplification opportunity

None identified.

## Research origin

Review record `methodology-review-deck-rankings-taxonomy-eras`; tranche 3 synthesis
`.research/analysis/campaigns/metagame-advice-comparison-t3/parent.md` (background, not a
specification).
