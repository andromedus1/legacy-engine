---
provenance: agent-verification
updated: 2026-12-21
gate: adversarial-read
round: 2
discipline_sha256_echoed: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
assessed_input: |
  parent.md after correction 1 (891 lines), read in full. verification-checklist.md (round 1) read in
  full. lint-parent.txt read in part (header and the warning list; its line numbers match the current
  parent). Attestations re-opened for this pass: mac2-unit-tang-elo-misspec,
  mac2-unit-ragain-eb-pairwise, mac2-pair-ragain-eb, mac2-cell-ragain-eb-pairwise,
  mac2-pair-lin-counter-tables, mac2-unit-lin-counter-tables, mac2-unit-lin-elo-rcc,
  mac2-pair-chen-joachims-bladechest, mac2-pair-lee-chen-skewsym, mac2-unit-lee-chen-nontransitive,
  mac2-unit-bober-csgo-ratings, mac2-unit-kiraly-bt-elo, mac2-pair-massion-results,
  mac2-pair-spearing-baseball, mac2-unit-clegg-tennis-gnn, mac2-cell-jensen-baseball-hier,
  mac1-obs-horowitz-manski-bounds, mac2-pilot-lee-trimming, mac1-choice-akm-winners,
  mac2-pilot-crippa-partial-ident, mac2-cell-efron-tweedie-selection,
  mac2-cell-hull-kolesar-shrink-responsibly, mac1-choice-smith-winkler, mac2-pilot-hs-dr279,
  mac2-pilot-chen-moba-skill, mac2-pilot-chessbase-best-by-test, mac1-obs-ramos-pokemon-provenance,
  msa-gappilot-kharrat-soccer-pm, mac2-pilot-gramacy-hockey (grep), mac2-pair-davenport-onebit (grep),
  mac2-pilot-elwert-winship (grep), mac1-obs-magicmeta-methodology (grep),
  mac2-cell-yoshimori-lahiri-ebci (grep), mac2-cell-nchs-presentation-standards (grep).
  Specialist briefs grepped only: pilot-and-selection.md (soccer, "fresh"), pair-structure.md
  (composition features), cell-priors-and-intervals.md (Li-Lahiri).
verdict: NEEDS-REVISION
---

# Verification checklist: adversarial read, round 2

Target: `.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md` after correction 1.
Line numbers are for that file as it stands now (891 lines). This pass covers the affected scope only:
the round-1 items, the sentences the revision added or changed, and the direction of each correction
(discipline section 8). One material defect remains. It came in through a round-1 proposed wording,
which the revision adopted. Fifteen minor items are listed.

## Status of round-1 items

| Item | Status | Current lines | Note |
|---|---|---|---|
| M1 | RESOLVED | 25, 132-137, 276 | 0.3 to 1.3 and both match orders are correct against Table I. One detail of the proposed fix was left out (r2-m13). |
| M2 | RESOLVED | 274-276 | Matches Table 4. "so" has been dropped. |
| M3 | RESOLVED | 24, 97-103, 120-126, 591-594 | Residual wording issues: r2-m1 and r2-m3. |
| M4 | RESOLVED | 144-146 | |
| M5 | RESOLVED | 482-488 (C18), 102 | |
| M6 | RESOLVED | 26, 148-149, 169-173 | Residual: r2-m5 and r2-m6. |
| M7 | RESOLVED | 175-179, 498-504 | Residual: r2-m15. |
| M8 | RESOLVED | 90-93, 371-373 | The record now carries Table 1 (StarCraft 22k players, 38.7 games per player; App. E N = 22056) and "Elo2k (with k = 4)". |
| M9 | RESOLVED | 77-85, 289, 513-515, 563-564, 770 | The record now carries App. A, "(5 + games i has won against j) / (10 + games i has played against j)". This was corrected toward the substrate, not softened. No "unshrunk" label is left for this baseline. |
| M10 | RESOLVED | 293, 401-406 | 74.9/52.4 and 81.3/64.7 are now cited to [2011], which carries them. |
| M11 | RESOLVED | 190-194, 431, 447 | |
| M12 | RESOLVED | 328-330 | |
| M13 | RESOLVED | 523-525 | |
| M14 | RESOLVED | 535-538 | |
| M15 | PARTLY | 234-239, 28 | The ranges are right. The new descriptor "a third that is strictly positive" is contradicted by the record, and the disconfirming analysis now leans on it: r2-M1. |
| M16 | RESOLVED | 209-212, 247-248, 713-715, 857-858 | Residual: r2-m9. |
| M17 | RESOLVED | 394-396 | |
| M18 | RESOLVED | 24 | |
| m1 | RESOLVED | 221 | |
| m2 | RESOLVED | 109-111 | |
| m3 | RESOLVED | 385 | |
| m4 | RESOLVED | 415 | |
| m5 | RESOLVED | 861-864 | The record now has the Fig 1 table: block parametric 8.8%, non-block parametric 9.1%. Residual phrasing: r2-m14. |
| m6 | RESOLVED | 63-64 | |
| m7 | RESOLVED | 207-209 | |
| m8 | RESOLVED | 226-228 | |
| m9 | RESOLVED | 253-262 | Residual: r2-m7 and r2-m8. |
| m10 | RESOLVED | 266-270 | |
| m11 | RESOLVED | 379-382 | Aligulac is now in both records (Tang App. E; blade-chest Sec 4.3.1), and HotS is in both Position B records. |
| m12 | RESOLVED | 428, 441 | Both are now `tension`, with the marker kept. |
| m13 | RESOLVED | 490-493 (C19) | The added entry contains an unattested clause: r2-m4. |
| m14 | RESOLVED | 390-393 | |
| m15 | RESOLVED | 455-457 | |
| m16 | RESOLVED | 29 | |
| m17 | RESOLVED | 182-185 | |
| m18 | RESOLVED | 289, 296 | Soccer is now cited. Whether [701] supports "joint player-and-unit" is a separate question: r2-m12. |
| m19 | RESOLVED | 607-610 | |
| m20 | PARTLY | 338-340 | The quote is now attested. "On composition features" is not, and the first clause has lost its citation: r2-m11. |
| m21 | RESOLVED | 81-83, 786-787 | |
| m22 | RESOLVED | 838-839 | |
| m23 | RESOLVED | 649-650 | |
| m24 | RESOLVED | 645-646 | |
| m25 | RESOLVED | 566-568 | The retain list now carries the matching comparative condition. |
| m26 | RESOLVED | 249, 581 | |

## New material finding

### r2-M1. "A third that is strictly positive" misattributes the estimator difference, and the disconfirming analysis relies on it (jobs a, e)
- **Lines 235-238.** "in a 15-area normal simulation at nominal 95% they covered 88.1% to 93.8% with
  two estimators of the between-area variance and 93.7% to 94.8% with a third that is strictly
  positive, and 78.1% to 88.0% for one high-variance area".
- **Lines 535-536** (Disconfirming analysis, "Plug-in intervals under-cover"): "Against: contradiction
  13, position one, and the strictly positive variance estimator in finding 8."
- **What the record says** (`mac2-cell-yoshimori-lahiri-ebci`, Sec 4.1, Table 1): "Cox-type intervals
  covered 88.3%-93.8% with the Wang-Fuller estimator of A, 88.1%-93.1% with REML, and 93.7%-94.8% with
  the Li-Lahiri estimator (the text notes that the Wang-Fuller and Li-Lahiri estimators are strictly
  positive, unlike REML)". Sec 4.2, Table 2: "for a single area with high leverage and large sampling
  variance (D1 = 10), the Cox-type intervals covered only 78.1% (WF), 85.3% (REML) and 88.0%".
  - Wang-Fuller is also strictly positive, and it under-covers down to 88.3%. Strict positivity is
    therefore not what separates the third estimator.
  - The estimator the disconfirming bullet cites (Li-Lahiri) covers 88.0% for the high-variance area.
    That supports the claim it is cited against.
- **Origin.** The error is in `specialists/cell-priors-and-intervals.md` line 70 ("one with a strictly
  positive estimator covered 93.7%-94.8%"). The round-1 proposed wording for M15 carried it forward.
- **Correction.**
  - Lines 235-238: "covered 88.3% to 93.8% with the Wang-Fuller estimator, 88.1% to 93.1% with REML
    and 93.7% to 94.8% with the Li-Lahiri estimator (Wang-Fuller and Li-Lahiri are both strictly
    positive), and 78.1%, 85.3% and 88.0% respectively for one high-variance area, where a parametric
    bootstrap covered 94.7%".
  - Lines 535-536: "Against: contradiction 13, position one, and the Li-Lahiri estimator's average
    coverage of 93.7% to 94.8% in finding 8, though the same estimator covered 88.0% for the
    high-variance area [2304]."
  - Correct the brief's line 70 the same way when it is next touched.

## New minor findings

- **r2-m1 (a). Line 24, key finding 2.** "the simpler model was ahead or level on accuracy on sparse
  sets, with small log-likelihood gains for added structure in some". The per-pair-rate comparison
  (`mac2-unit-tang-elo-misspec`, Table 2) is "cumulative next-game log loss". The record reports no
  accuracy for it, and there the richer models were behind on log loss (tennis Pairwise 0.6820 against
  Elo 0.6242). As written, the key finding says the simpler model's lead is on accuracy and that
  log-likelihood favoured structure. Fix: "the simpler model was ahead or level on sparse sets (on log
  loss in the rating study; on accuracy in the structured-model papers, where some show small
  log-likelihood gains for added structure)".
- **r2-m2 (a). Line 27 (key finding 5) against lines 187-189 and 424-425 (C8).** Key finding 5 says
  player terms "added accuracy in one game and not in another". C8 now says that in Dota 2 "they add
  0.4 and 0.13 points". The record (`mac2-pilot-chen-moba-skill`): in Dota 2 "only the base skills of
  champions is the main source", and "player-champion specific skill adds a non-significant 0.13
  points". Fix key finding 5: "added accuracy in one game and little in another". In C8, write "a
  non-significant 0.13".
- **r2-m3 (a). Lines 100-101, 123, 592-593.** "on Dota 2 with no accuracy gain". The record
  (`mac2-pair-chen-joachims-bladechest`, Sec 4.3.2) says "little improvement in test accuracy over
  Bradley-Terry". "No accuracy gain" is correct for tennis ("no boost in terms of test accuracy") but
  not for Dota 2. Fix: "little accuracy gain on Dota 2 and none on tennis".
- **r2-m4 (a, h: read but not attested). Lines 490-493 (C19).** "which its author partly attributes to
  a fresher field". `mac2-pilot-hs-dr279` has only: "down from about 70% in the previous report; the
  earlier hypothesis that skill outweighs deck popularity 'doesn't hold this time.'" The clause comes
  from `specialists/pilot-and-selection.md` line 204 ("the author attributes part of the change to a
  fresher meta"). It is not in the record. Fix: drop the clause, or re-fetch the post and add the
  passage to the record first.
- **r2-m5 (c). Lines 169-173.** "Bounds are the exception: ... and conditional inference on a selected
  winner stays valid when the reported item is chosen on realised estimates [1202]". The AKM record
  covers inference given "which option was selected". That is a selection of the reported item, not
  of which pairs are observed, and it is not a bound. Fix: "Bounds, and conditional inference for a
  selected item, are the exceptions: ...; the last concerns which result is reported, not which pairs
  are observed."
- **r2-m6 (a). Line 26 (key finding 4) and line 148 (finding 4 heading).** "the point-identification
  and recovery guarantees read for one strength per unit, low-rank completion and identified sets".
  The Crippa result is a partial-identification (identified-set) guarantee, not point identification
  (`mac2-pilot-crippa-partial-ident`: "gives the identified set when it cannot"). Fix: "the
  identification and recovery guarantees read (point identification for one strength, recovery for
  low-rank completion, the identified set)".
- **r2-m7 (e). Lines 257-259.** The phrase "biases typically running in opposite directions" has lost
  its object. In `mac2-cell-hull-kolesar-shrink-responsibly` (Sec 5.5) it describes plug-in estimates
  of "the fraction of units below a cutoff", not the unit estimates. Fix: add "so plug-in estimates of
  the share of units below a cutoff are biased, 'with biases typically running in opposite
  directions'".
- **r2-m8 (a, c). Lines 260-262 (inference).** "a minimum of shrunk values is pulled toward the
  centre". This is true for the shrunk minimum as an estimate of the table's true minimum. But the
  same paragraph cites Efron's finding that the corrected 20 smallest were "much more closely centered
  around zero" relative to their own means (`mac2-cell-efron-tweedie-selection`, Sec 3). The two
  targets differ, and the text does not name them. Fix: "as an estimate of the table's true minimum,
  a minimum of shrunk values is pulled toward the centre; as an estimate of the selected pair's own
  value, the correction was approximately centred in one simulation [2309]".
- **r2-m9 (c). Lines 231-232 against 247-248.** The finding 8 heading says the cases studied "are
  normal models", and the new Wald bullet is a binomial, non-empirical-Bayes case. Fix the heading:
  "the empirical-Bayes cases studied are normal models".
- **r2-m10 (a; downstream reconciliation, discipline section 8). Line 459 (C13).** "plug-in intervals
  covered 78% to 95% across estimators in a 15-area simulation". This was not brought into line with
  corrected finding 8. It mixes the one-area coverage (78.1) with the averages (up to 94.8). Fix: "88%
  to 95% on average across estimators, and 78% to 88% for one high-variance area [2304]".
- **r2-m11 (a). Lines 338-340.** "one composition study trains its models on composition features 'for
  better generalizing unseen compositions' [2104]". The extended record has "all baselines we used are
  trained from neural networks for better generalizing unseen compositions". It does not have
  "composition features". The preceding clause, "Latent-vector and low-rank models have nothing for a
  unit with no matches", now has no citation and no marker. Fix: "trains its models as neural networks
  'for better generalizing unseen compositions'", and mark the first clause `{inferred: from the model
  definitions}` or cite [2102].
- **r2-m12 (a). Line 296 (P10 row).** "Demonstrated on wages, hockey, soccer, two games" cites
  [msa-gappilot-kharrat-soccer-pm]{701}. That record describes adjusted plus-minus with "+1 for home
  player, -1 for away player". It records player effects only, with no team or unit term. The hockey
  record does include "team terms". Fix: "joint person-and-unit effects on wages and hockey; player
  effects net of teammates on soccer [701]", or drop soccer from this row.
- **r2-m13 (a). Lines 132-137.** Under the random order, the per-player TrueSkill (61.8) was below the
  win rate (61.9) at 2,000 matches (`mac2-unit-bober-csgo-ratings`, Table I). The round-1 fix included
  this, and the revision left it out. It is the one cell where the opponent-blind rate beat a rating
  system. Fix: add "and the per-player TrueSkill fell below the win rate at 2,000 (61.8 against
  61.9)".
- **r2-m14 (substrate test, agent-task context). Lines 849-850 and 864.** "was re-read for its
  pair-rate baseline and data sizes only" and "that record was extended from the paper's table" are
  authoring history in the body. The Revisions section already records them. Fix: "its appendices
  were read only for the pair-rate baseline and data sizes", and drop the last clause of line 864.
- **r2-m15 (a, c). Lines 498-502 (cross-facet tension).** The rewrite places elimination dependence
  only in tennis. The StarCraft II result in favour of one strength (Tang, from Aligulac) also comes
  from professional competitions. The blade-chest record says of the same site that "many of the
  competitions pair players by random draw without seeding". No record states those events' pairing
  rule beyond that. "Ladders, leagues and tours" is not attested for Tang's StarCraft, chess, Scrabble
  or Renju sets. Fix: add "the StarCraft II records are professional competitions, many drawn at random
  [2102]; their pairing rules are not otherwise recorded".

## Specific checks requested for this pass

- **The rating study's per-pair baseline (finding 1).** It is supported. Tang App. A (extended
  record): "(5 + games i has won against j) / (10 + games i has played against j)", running, at time
  t. The inference at lines 83-85 also holds. Tang compares the per-pair rate shrunk toward one half
  with sequential scalar ratings on next-game log loss, and the blade-chest add-one baseline is
  compared with Bradley-Terry. No record carries per-pair shrinkage toward a unit-level value. The
  Ragain records shrink one-strength parameters; Jensen and Brown shrink single-unit rates; Clegg
  combines two forecasts. Key finding 1 is consistent with the body.
- **The two match orders (finding 3, key finding 3).** The numbers match Table I. The 0.3 gap to team
  TrueSkill at each size is correct. "Elo and team TrueSkill between" holds at all three sizes. The
  1.7 to 2.2 gap to Glicko-2 under "Weighted" is correct, and "leading team rating" matches Sec IV.
  Residual: r2-m13.
- **The new bounds paragraph in finding 4.** It is supported for Horowitz-Manski ("without assumptions
  about the unobserved values"; width (K1 - K0)·P(z = 0|A)) and for Lee (selection "in the presence of
  sample selection", under independence and monotonicity). "Each pays in width" is supported for AKM
  by Table 5 (conditional median length 2.69 against 1.88 naive). Residual: r2-m5 and r2-m6.
- **The rewritten finding 2 inference and the baseball sentence.** The numbers are correct: 0.0154
  (football), 0.0017 (tennis Brier). The baseball sentence matches the Spearing record's abstract
  wording ("a better fit in out-of-sample testing than Bradley-Terry and existing intransitivity
  models") and carries its marker. Residual: r2-m3.
- **Finding 6, the one held-out interval check.** Jensen Table 1 supports 0.855 and 0.644 (559 players,
  2006 holdout). The record also gives 0.871 for a player-specific-transitions variant. That does not
  conflict with the sentence.
- **Finding 9, both tails and dispersion.** Efron's "20 largest and 20 smallest" and "quite effective
  in both groups" are supported. Hull-Kolesár's dispersion and its "unless high-standard-error units
  are less likely to be outliers" condition are supported. Residual: r2-m7 and r2-m8.
- **The rewritten inference in contradiction 1.** Tang (App. E, "downloaded from Aligulac") and
  blade-chest ("StarCraft II (aligulac)") name the same site. Lee-Chen ("Heart of the Swarm") and
  blade-chest (WoL and HotS, fitted separately) share HotS. No record states the time windows or the
  overlap. The inference is accurate.
- **C18 and C19 and the relabelled C8 and C10.** C18 matches all three records. Lee-Chen's tennis
  numbers (0.652 against 0.658; -333,076 against -322,483) bear out "accuracy and log-likelihood". C19:
  r2-m4. C8: r2-m2. C10's `tension` plus `{contested}` is in the discipline's vocabulary.
- **The cross-facet tension.** The blade-chest record offers "seeded brackets with large ranking gaps
  in early rounds" as an explanation for the tennis result, and Crippa excludes "playoff brackets". The
  inference is supported for tennis. Residual: r2-m15.
- **Frontmatter `key_findings` against the body.** Key findings 1, 3, 6 and 7 are consistent with the
  body. Key finding 2: r2-m1. Key finding 4: r2-m6. Key finding 5: r2-m2.

## Direction of corrections (discipline section 8)

- **Corrected toward the substrate.** M8, M9, m5 and m20 (in part): the records were extended from the
  fetched texts and the claims kept. The M9 change, from "unshrunk" to "shrunk toward one half",
  alters a sub-claim. It is logged as a correction. Finding 1's position, that no comparison toward a
  unit-level value exists, is preserved, so correction rather than reversal is the right mode.
- **No claim that is true against its source was softened.** Several claims that were false against
  the record were narrowed: M6, M15, M18 and m26. That is the right direction.
- **No position was silently dropped.** All 17 original contradictions are present, and 18 and 19 were
  added. One disconfirming detail proposed in round 1 was not carried (r2-m13). The Revisions note
  says "all applied", which overstates the result slightly, given r2-m11 and r2-m13.
- **Non-recommendation holds.** The added text ranks nothing and directs no action. The retain and
  adopt conditions are now symmetric (m25).

## Per-job summary for this pass

- **(a) Citation-chain walk.** r2-M1; r2-m1, m2, m3, m4, m6, m8, m10, m11, m12, m13, m15.
- **(b) Shapes the lint missed.** Nothing new. "Best match order" (lines 25, 135) repeats the record's
  "best acquisition function" and is acceptable.
- **(c) Smoothed contradictions.** r2-m5, m8, m9, m10, m15.
- **(d) Relevance weighting.** Nothing new. No more relevant uncited record was found for the changed
  sentences.
- **(e) Quote context.** r2-M1, r2-m7.
- **(f) Analytical-tier inheritance.** Nothing new. Line 838 now attributes the domain-map wording.
- **(g) Line and section references.** Nothing new. The cross-references to contradictions 1, 3, 13,
  14 and 18 and to findings 6 to 9 resolve.
- **(h) Thin or read-but-not-attested.** r2-m4, r2-m11. The three extended records now carry what the
  synthesis cites from them.

## Not checked

- The fetched source texts. Every check stops at the attestation tier. The three dated extensions
  were taken as faithful readings of their sources. This pass did not recompute the Ragain Fig 1
  percentages from the rounded MSEs; they agree only to within rounding.
- Unchanged text outside the affected scope, apart from incidental reads. For example, the round-1
  walk of finding 2's first bullet, the scenarios and the experiments was not repeated.
- The specialist briefs, beyond the three greps listed in `assessed_input`.
- `references.md` metadata, and carried records that the synthesis does not cite.
- The lint was not re-run. `lint-parent.txt` was taken as given, but its line numbers were confirmed
  to match the current parent.
