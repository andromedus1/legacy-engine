---
id: feature-deck-rankings-call-honesty
kind: feature
stage: drafting
tags: [deck-rankings, methodology-review, ui]
parent: null
depends_on: []
release_binding: null
gate_origin: null
created: 2026-12-20
updated: 2026-12-20
---

# Deck Rankings: make the two calls and the validation panel say what the evidence supports

## Brief

Methodology review `methodology-review-deck-rankings-taxonomy-eras` found that the Deck Rankings
page presents three things more strongly than its evidence allows: the floor value and its named
worst opponent, the headline performance leader and its interval, and the validation panel. The
operator accepted three remedies on 2026-12-20 ("let's go w your recommendations. please
continue"), for design only, on 2026-12-21 ("i approve, let's keep going") added two stated limits and one design input from tranche 2 of the review, and on 2026-12-22 ("i approve") added two stated limits from tranche 3. Nothing here is implemented without feature design and a PR.

This item changes presentation, eligibility for the headline call and what the evaluator
reports. It does not change the estimator, the priors or the field model, and it does not decide
whether the matchup layer stays (review finding METH-009, unresolved) or how the two directions
of a pairing are reconciled (METH-013, its own design item).

## Authorised scope, by finding

Decision record: `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`,
"Operator decisions after the second pass (2026-12-20 UTC)" and "Operator decisions, tranche 2
packet (2026-12-21 UTC)" and "Operator decisions, tranche 3 packet (2026-12-22 UTC)". Evidence: the same file, "Second
analysis pass, results" and "Host adjudication of the second-pass assessment".

| Finding | Authorised remedy (design only) | Evidence it rests on |
|---|---|---|
| MR-DRTE/METH-001 | Keep the floor ranking. Stop presenting the floor value and the named opponent as the deck's worst matchup. Mark a floor whose deciding pairing has no matches as unobserved. | Through the real pipeline with a known truth, the floor ranking beat a random deck (paired regret advantage 0.030 ± 0.005 and 0.027 ± 0.006) and was similar to the performance leader, but the named opponent was the true worst opponent in 0 of 32 replicates in both scenarios, the stated floor was 0.17 to 0.20 above the true minimum, and the deciding cell had no matches in 75% to 84% of replicates. On the published page 25 of 85 deciding cells have no matches. |
| MR-DRTE/METH-002 | Design a minimum-evidence condition for the headline performance call; the threshold is set in design, not assumed. Disclose that the published intervals are too narrow for thin decks. | Leader's estimate 0.05 to 0.06 above truth; its 95% interval covered the truth in 13% to 34% of replicates; with no real differences 21 of 33 replicates showed a leader at or above the page's 0.575. Interval coverage for decks under 100 matches about 72%. A 200-match minimum lowered paired regret by 0.009 ± 0.005 and 0.022 ± 0.006; that threshold was not tuned. |
| MR-DRTE/METH-005, METH-008 | Add a constant-50% baseline and a deck-overall-record baseline, with the paired intervals, to the evaluator and to the page's method panel. State that the matchup model is not shown to beat a deck's overall record. | Expanded-outcome evaluation (1,325 later matches against the sealed 95): overall-record baseline minus constant -0.0026 [-0.0052, -0.0001] in confirmation; served minus overall-record -0.0009 [-0.0088, +0.0034]. The sealed confirmation outcomes are top-eight online matches only. |
| MR-DRTE/METH-006 | A stated limit, no remedy: the floor call cannot be checked against later public results. | The floor leader's deciding pairing was never played afterwards at any of six origins. |
| MR-DRTE/METH-010 | A stated limit, no remedy: the ranking does not adjust for who is playing each deck, and the size of that effect on the comparison is unmeasured. | Decision of 2026-12-21. Under source-specific identity only 787 player handles played more than one deck in the current regime, covering 6,586 of 30,478 match sides, so player and deck cannot be separated well from this record. The earlier `feature-player-effect-diagnostic` (done) is the project's existing work on this. |
| MR-DRTE/METH-011 | A stated limit, no remedy: who meets whom depends on earlier results in the same event, and published results over-represent players who did well. No evidence shows this biases the estimates; the record cannot test it because round numbers are not stored. | Decision of 2026-12-21. Tranche 2 synthesis, finding 4: the outside guarantees for pairing estimates assume a fixed or results-independent pattern of who meets whom. |
| MR-DRTE/METH-012 | Carried into this item's design, no separate action: check how well the published intervals are calibrated by a deck's or pairing's match count when designing the interval disclosure for METH-002. | Decision of 2026-12-21. Three prior strengths and a plan prior were scored and interval coverage was simulated (about 72% under 100 matches); calibration by match-count band on real later matches has not been measured. |
| MR-DRTE/METH-015 | A stated limit, no remedy: a pairing with no matches since its boundary publishes a value from before the boundary, and whether that value still holds is untested. | Decision of 2026-12-22. 1,468 served cells among eligible decks publish a pre-boundary value (460 of them a historical marginal); they carry a median 7.5% of a deck's field weight and decide the floor for 24 of 85 decks. Only 162 later matches touch such a prediction at the six frozen origins. Which history a pre-boundary value may use is designed in `feature-deck-rankings-excluded-history-in-priors` (METH-017). |
| MR-DRTE/METH-016 | A stated limit, no remedy now: the boundaries that cut history come from a detector tested on synthetic and three real cases, not calibrated (false alarms, misses, delay) at the match counts in use. | Decision of 2026-12-22. 51 detected entity horizons contribute 31 pairing cutoff dates; 33 of the 51 entities are sparser than the detector's 12-deck test fixture. A calibration study is deferred, to be revisited when the METH-017 design settles how boundaries feed the page. |

## Constraints for design

- The simulation evidence holds under its generators (32 replicates per scenario, independent
  match results, real field held fixed). Design should not treat 200 matches, or any tested
  rule, as established.
- Filtering the floor to pairings with enough matches made the call worse in simulation; do not
  adopt it as the relabelling mechanism.
- The "overall record" baseline is a deck's pooled record over the selected window; the evidence for it is match-weighted, and the sealed confirmation is a selected population (top-eight online matches).
- Review finding METH-018 (2026-12-22, decision pending): one event appears twice in the sealed confirmation, and counting it once reverses the sign of the scale comparison the page cites. Do not design the validation panel's wording around that direction until METH-018 is decided.
- Not every pairing without matches publishes historical evidence: some publish a pre-boundary pairing value, some a historical marginal, some a default.
- The expanded-outcome evaluation is retrospective and unsealed. Any baseline added to the
  sealed protocol needs its own declared comparison before outcomes open.
- The analysis scripts, summaries and the three assessor reports are in
  `scripts/methodology_review/` (see its README); the database snapshot and per-replicate
  outputs are local only under `data/benchmarks/methodology-review-deck-rankings-2026-12-20/`.
- Mockup-first applies to the page changes (`.mockups/screens/feature-deck-rankings-call-honesty/`).

Delivery surface: `scripts/refresh_best_call_ranking.py`,
`scripts/best_call_ranking_template.html`, `scripts/evaluate_deck_rankings.py`,
`src/legacy_engine/workflows/deck_ranking_evaluation.py`, `docs/analysis/best-call-ranking.md`.

## Simplification opportunity

The page data still carries an unrendered legacy `practical_call` value that the publisher
overwrites with the performance leader (review observation OBS-001, withdrawn as a finding).
Removing it is not among the accepted remedies and would need its own decision. None otherwise identified.

## Research origin

Review record `methodology-review-deck-rankings-taxonomy-eras`; tranche 1 synthesis
`.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md` (background, not a
specification).
