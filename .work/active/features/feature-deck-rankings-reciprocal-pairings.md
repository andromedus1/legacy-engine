---
id: feature-deck-rankings-reciprocal-pairings
kind: feature
stage: drafting
tags: [deck-rankings, methodology-review]
parent: null
depends_on: []
release_binding: null
gate_origin: null
created: 2026-12-21
updated: 2026-12-21
---

# Deck Rankings: make the two directions of a pairing agree

## Brief

Methodology review `methodology-review-deck-rankings-taxonomy-eras`, finding MR-DRTE/METH-013
(supported, major): the page serves two estimates for one pairing, deck A against B and B
against A, and they do not sum to 100%. The wins and match counts in the two directions agree;
the estimates differ because each direction is shrunk toward its own deck's prior. Both
published calls are sensitive to this.

The operator accepted the recommendation to file this item on 2026-12-21 ("i approve, let's keep
going"), for design only. Nothing here is implemented without feature design and a PR.

Design has two questions, which the review's assessor separated:

1. Whether a pairing's two directions must agree. This is a coherence requirement and can be
   decided without a prediction test.
2. Which coherent estimator to use: average the two served directions; a strength-only model;
   a strength model with a shrunk pairing residual; or another. This needs a comparison
   declared before fresh outcomes are scored, with a stated tolerance, a decision criterion for
   the headline and a minimum of later matches.

## Authorised scope

Decision record: `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`,
"Operator decisions, tranche 2 packet (2026-12-21 UTC)".

| Finding | Authorised (design only) | Evidence it rests on |
|---|---|---|
| MR-DRTE/METH-013 | Design reciprocal pairing estimates for the Deck Rankings page. | On the published cells, 1,390 of 3,570 eligible pairings are off by more than 5 points, 625 by more than 10, the largest by 36 (median 3.5). Averaging each direction with the complement of its reverse moves the performance leader from Necro Storm (0.575) to Sultai Hogaak (0.546) and the floor leader from 4c (no Red) Midrange to Dimir Reanimator. At six frozen origins the performance leader changes at two. |
| MR-DRTE/METH-009 | Not decided here. Whether the pairing layer improves on a deck's pooled record is unresolved; design must not assume either answer. | Served minus direct-evidence-ablated log loss +0.0058 [-0.0069, +0.0190] development, -0.0013 [-0.0120, +0.0051] confirmation. |

## Constraints for design

- The sensitivity results show the calls depend on the inconsistency, not that any replacement
  picks better decks. Later records of the affected leaders are too thin to compare.
- Under the review's symmetric score, averaging the two directions cannot score worse than the
  served pair; the measured gap (0.0008 to 0.0009 log loss) is the cost of the inconsistency,
  not evidence for a particular remedy.
- A two-deck strength-only prediction scored lowest in both phases, but about half of its
  advantage over the pooled record comes from reciprocity alone and the rest is not
  distinguishable from zero. A strength-only model also orders decks by pooled strength and
  cannot express a deck being better placed against a particular field.
- On the published page the two directions of every pairing share the same source and window. A deck's pooled record is different: 504 of 519 pooled rows mix windows across opponents. Design should say which evidence a reconciled pairing uses, including how historical marginals are treated (coordinate with `feature-deck-rankings-excluded-history-in-priors`, METH-017).
- The two-deck strength-only result came from one prediction scored beyond the four the operator authorised; treat it as exploratory.
- The floor call reads single pairings and is the most exposed; coordinate with
  `feature-deck-rankings-call-honesty` (METH-001), which relabels the floor.
- Evidence: `scripts/methodology_review/tranche2/served.py`, `ablation.py`, their outputs, and
  `scripts/methodology_review/codex_assessment_4_tranche2_drafts.md` and
  `codex_assessment_5_pairing_ablation.md`. The evaluation is retrospective and unsealed.

Delivery surface: `src/legacy_engine/advisory/deck_ranking.py`,
`src/legacy_engine/advisory/deck_ranking_projection.py`,
`scripts/refresh_best_call_ranking.py`, `src/legacy_engine/workflows/deck_ranking_evaluation.py`,
`docs/analysis/best-call-ranking.md`.

## Simplification opportunity

A single estimate per unordered pairing would halve the served cell grid and remove the
per-direction override bookkeeping. Whether that is achievable depends on design question 2.

## Research origin

Review record `methodology-review-deck-rankings-taxonomy-eras`; tranche 2 synthesis
`.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md` (background, not a
specification).
