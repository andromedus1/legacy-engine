---
provenance: agent-verification
updated: 2026-12-21
gate: evaluate
round: 2
assessed_input: parent.md after correction 2, and the engagement seed; nothing else (same isolated evaluator, continued)
verdict: APPROVED
---

# Isolated evaluation, round 2

Persisted verbatim from the evaluator's return.

SECOND EVALUATION — `.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md` (re-read in full; no other file opened)

VERDICT: APPROVED

No material defect remains. Of the fourteen earlier recommendations, twelve are fully addressed and two are partly addressed. The remaining items are minor and listed below with line numbers and concrete fixes.

## Fresh assessment

**1. Coverage — adequate.** Every element the seed requires is present:
- Approaches in their own terms (table at 312–327), now including the hybrid option (316).
- Evidence-level definitions (53–57).
- Scenarios with failure and correction paths (333–410).
- Contradictions (412–556) and disconfirming analysis per option (558–616).
- Vocabulary (868–906) and possibly-new categories (908–945).
- Decision relevance with all four elements for each of seven options (618–772).
- Experiments with no predicted outcomes (774–837) and a questions list (839–866).

History, drift and label error are scoped out in Limits (957–959). The scoping question is answered at the end.

**2. Coherence — adequate, with small residues.**
- Headlines now match the body:
  - StarCraft II is called contested (24, 98–99, 108–111).
  - Dota 2 player gains are given as "under half a point" (27).
  - The gap to the per-player rating is stated (25).
  - Dense-data results are labelled as recovery of observed structure, not held-out forecasts (138–139).
- The heading of finding 4 (166–167) now matches its bullets.
- Bounds are split from identified sets (718–732), consistent with 187–191.
- Residues:
  - "Sparse" is still unqualified at 314, 455, 548, 560 and 634, although line 76–77 promises qualification throughout.
  - The datasets behind the four pairs of figures in contradiction 4 (448–450) are not named.

**3. Contradictions — adequate.**
- Nineteen items, each labelled by relation and set out side by side; contradiction 15 is now side by side (515–520).
- The cross-facet tension (545–556) adds the random-draw StarCraft II pairing, which keeps both sides open.
- Residue: contradiction 11 (489–494) now names the difference in estimand (a uniform bias against per-deck rank-group differences) but keeps the label `tension`. Comparing two different estimands is what `incommensurable` covers.

**4. Groundedness — adequate.**
- The low-depth marking is reconciled (61–63): five marked handles are cited, four from this campaign plus one carried record, and the text says so.
- The Elwert–Winship statement (702–706) now gives the standard collider and mediator readings. It is still worth a spot-check against the attestation.
- Composed claims are marked (87–88, 133–139, 770–771).
- Residues:
  - The sparsity paragraph (69–76) is marked `{inferred: from the setting as described…}`, but the setting text (46–51) does not say the table has "tens of units" or "tens to hundreds of matches" per unit. Those figures are an assumption brought in from outside the setting. This matters because the transfer argument rests on them.
  - Finding 9's composed claim (283–286) states as definite that the shrunk minimum "overstates" the true row minimum. Under-dispersion makes that a tendency, not a certainty.
  - The heading of finding 10 (296–297) says differences were "resolved" by large test sets. The football item (299–301) reports an interval and one-sided tests but no resolved difference.

**5. Recommendations.** Not required for an APPROVED verdict. The minor fixes are listed below.

## Status of the fourteen earlier recommendations

1. **Complete Decision relevance for each option — addressed.**
   - Framing sentence: 623–625.
   - Retaining lines: 636, 655, 673, 694, 712, 730, 743.
   - Next-evidence lines: 645, 657, 675, 697, 716, 732, 745.
   - The stub is replaced at 768–772. "Five of the seven" is correct.
2. **Locate the setting's sparsity — partly addressed.** The new paragraph is at 68–77, and key findings 23–24 are qualified. Unqualified uses remain at 314, 455, 548, 560 and 634, and the paragraph's stated basis does not match the setting text (see Groundedness).
3. **Fix the headline smoothing — addressed** (24, 25, 27, 98–99).
4. **Narrow finding 4 and key finding 26 — addressed** (26, 166–167, 193–198).
5. **Split the bounds subsection — addressed** (718–732).
6. **Add the hybrid option — addressed** (table row at 316; Decision relevance at 647–657; disconfirming not applicable, since no evidence was found).
7. **Reconcile the Hearthstone and Age of Empires II figures — partly addressed.** Lines 117–120 now name the "neural rating alone", and 153–157 is attributed to the same paper. Contradiction 4 (448–450) still leaves unclear which datasets 61.1/51.0, 74.9/52.4 and 81.3/64.7 refer to.
8. **Add independent-level evidence for the structured term — addressed** (684–686).
9. **Move the Brawl Stars item — addressed.** It is now neutral at 155–157 and gone from "Against" (568–572).
10. **Mark or remove composed claims; check Elwert–Winship — addressed.** Lines 238–239 and 770–771 are fixed, and 702–706 is corrected. The finding 10 heading (296–297) is reworded but stays slightly stronger than its football item supports (minor).
11. **Reconcile the low-depth count — addressed** (21, 61–63).
12. **Disconfirming entries per option — addressed** (590–607).
13. **Expand scenarios; add drift — addressed** (345–351, 362–369, 371–378).
14. **Minor fixes — addressed except one.**
    - Former 334 → 368–369: fixed.
    - Former 573 → 643: fixed.
    - Contradiction 15 → 515–520: fixed.
    - Contradiction 11 → 493–494: wording fixed, label not.

## Is the scoping statement adequate?

**Drift and how much history to admit: adequate.**
- The seed's registered decision concerns the pair estimator, the treatment of unobserved cells and interval width. Choosing a window is a separate choice.
- The document does not drop drift silently. It has a drift scenario that says how each estimator family handles drift (371–378), states the absence of a comparison, and carries question 16 (863–864).
- One gap: drift interacts with the estimator choice. Thin per-pair cells need longer windows than a one-strength model to reach a given count, so drift costs the options differently. The document does not name this interaction. Stating it as an open question in the drift scenario would close the gap without widening scope.

**Strategy-label error: adequate as a scope boundary, but the wording is weak.**
- Line 958–959 says only "are not covered". The rationale the coordinator gives — outside the registered decision, and a separate decision of the commissioning review — is not in the document.
- Label error also affects every option much alike, which is the reason it does not bear on the choice between estimators. The sentence should say so, so a reader can tell a scope choice from an evidence gap.

## Minor items and fixes

1. **Lines 69–71:** replace "{inferred: from the setting as described, a strategy table has tens of units…" with an explicit assumption, e.g. "{inferred: assuming the table has tens of units with tens to hundreds of matches each, which the setting does not state…".
2. **Lines 314, 455, 548, 560, 634:** qualify "sparse" by sense, e.g. "on sets with tens to hundreds of games per player" (314, 634); "the best log loss at tens to hundreds of games per player" (455); "few games per unit" (548, 560).
3. **Lines 448–450:** name the dataset for each figure pair in contradiction 4.
4. **Line 494:** change the relation to `incommensurable`, or state why the two estimands share a frame.
5. **Lines 296–297:** reword the finding 10 heading to "Reported differences between options are small; where significance was reported, the test sets were large".
6. **Line 285:** change "a minimum of shrunk values overstates it" to "tends to overstate it".
7. **Lines 958–959:** add the rationale, e.g. "Errors in strategy labels, and variation within a label, are outside the registered decision; they affect every option compared and are not covered." In the drift scenario (377–378), add that thin cells need longer windows, so drift may cost the per-pair form more. Mark this `{inferred}` and leave it as an open question.
8. **Line 998:** fix the stray indentation ("    held-out interval check").

## Families from the earlier unsourced list still absent (my own general knowledge, unsourced)

These are not grounds for revision:
- Dynamic or time-smoothed paired-comparison models. Only sequential ratings appear, in the drift scenario.
- Distribution-free interval methods such as conformal prediction.
- Stacking or averaging across pair-layer options.
- False-discovery framing for flagging lopsided matchups.
- Draws and game-versus-match granularity.
- The distinction between design ignorability and pilot-skill confounding as the route by which results-dependent pairing biases strategy pair estimates. This is partly approached at 195–197.
