---
provenance: agent-verification
updated: 2026-12-21
gate: evaluate
round: 1
assessed_input: parent.md after correction 1, and the engagement seed; nothing else (isolated context, discipline bundle inlined verbatim)
verdict: NEEDS-REVISION
---

# Isolated evaluation, round 1

Persisted verbatim from the evaluator's return.

EVALUATION — `.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md` (the only file read)

VERDICT: NEEDS-REVISION

The document has all the required sections, and most claims carry a citation. The problems are in four places:
- The Decision relevance section is missing parts the seed requires for each option.
- Several headline statements smooth over or overstate what the body says.
- Sparsity is never located for the target setting.
- A few claims are composed or attributed in ways a downstream spot-check should test.

---

## 1. Coverage — partial

Present: the approaches in their own terms (table at lines 287–301), evidence-level definitions (53–57), scenarios, contradictions, disconfirming analysis, vocabulary, possibly-new categories, Decision relevance, decisive experiments and a questions list.

Gaps measured against the seed:
- **Decision relevance is incomplete for each option.** The seed asks, for every option, for (a) the evidence by level, (b) what adopting it would need, (c) what keeping the per-pair form would need, and (d) the next evidence that would settle it.
  - The framing sentence at 554–555 lists only (a) to (c); (d) is dropped.
  - (c) appears only under the per-pair option (566) and the player option (616). It is missing for one-strength (575–587), structured pair term (589–602), bounds (621–630) and no pair layer (632–640).
  - (d) is a two-sentence stub at 663–666 ("The literature at comparable sparsity is thin for every option. The measurements below … are what the four briefs converge on"). It is not given per option and is not tied to particular experiments.
- **The evidence-by-level for the structured pair term (591–597) leaves out the independent-level evidence the body itself reports:**
  - Tang's four-dimensional Elo was behind scalar Elo on tennis and StarCraft and ahead on Hearthstone (90–93).
  - Another group's re-implementation of multidimensional Elo trails their plain Elo (293, 401–405).
  - The bullet as written cites only the proposers' own evaluations.
- **The hybrid option is missing from the approaches table and from Decision relevance.** This is per-pair shrinkage toward a one-strength prediction, rather than toward the row's own rate. It appears only as a candidate in experiment 1 (676) and as question 2 (737). It sits directly on the registered decision between keeping per-pair cells and replacing them.
- **Scenarios do not trace failure and correction paths.** Most scenarios (307–365) describe what each option does with the data. They do not say how the failure would show up or what corrects it.
  - "A pair never observed…" (319–321) is only a pointer to finding 7.
  - "A suspected three-way cycle…" (332–334) is two sentences.
  - Line 44 sends readers to the specialist briefs for "scenario traces". The seed requires scenarios in the synthesis itself.
- **The disconfirming analysis (506–547) is organised by claim, not by option.**
  - No bullet targets the method actually in use, per-pair shrinkage toward a unit-level value. The nearest is "Shrinkage beats raw rates", which is a different claim.
  - No bullets target the structured term (Lin's overfitting, tennis), joint player models (the small Dota 2 gains, limited mobility) or bounds (an uninformative width). That evidence exists elsewhere in the body but is not gathered as disconfirming cases against each option, as the seed asks.
- **Metagame drift is barely covered.** The setting names a "changing metagame". Apart from a single rules-change scenario (336–343) and question 16, the document does not cover gradual drift in pair strength over time or how each option handles it (windowing, decay, dynamic models). Errors and heterogeneity in strategy labels are not covered either, although the parallel problem of player-identity linkage is.

## 2. Coherence — partial

- **Line 24 and the heading at 87–88.** "One game (StarCraft II) is the exception" / "with one game as the exception". But Tang's StarCraft result at 92–93 goes the other way: scalar Elo is ahead. Contradiction 1 (371–382) treats StarCraft II as contested. The headline presents a contested game as a clean exception.
- **Lines 120–122** ("the large held-out gains for pair-specific structure … come from StarCraft II or from data with thousands of games per unit") clash with two earlier statements:
  - Lines 107–109 say the dense deck and civilisation task "is recovery of observed pair structure, not forecasting later matches".
  - The Hearthstone-players gain at 92–93 is about 0.005 log loss, which is not large.
- **Line 27** ("added accuracy in one game and not in another") does not match lines 189–190 and 425–426, where Dota 2 player terms add 0.4 and 0.13 points. The gain is small, not absent.
- **Line 25** gives the gap at the best match order only against "the leading team rating" (1.7 to 2.2). Line 136 shows that per-player TrueSkill leads, with a gap of 2.5 to 3.1. The headline understates the largest gap reported, and that gap comes from a player-level model, which bears on the player-effects option.
- **Hearthstone and Age of Empires II figures are hard to reconcile across sections:**
  - 106: "81.2% and 64.5% for a rating alone"
  - 138–139: overall value 80.9 against linear strength 81.1, and 64.5 against 64.5
  - 403–405: plain Elo 74.9 and 52.4, or 81.3 and 64.7 with tuning
  The model behind "a rating alone" is not named, and it is unclear which dataset each pair of figures belongs to.
- **The heading at 148–149 overstates its bullets.** It says the guarantees "assume the observation pattern does not depend on results".
  - The one-strength bullets (151–153: connectedness, a finite MLE) state no such assumption.
  - The Hamilton bullet (163–164) is about pair frequencies under cycles, not dependence on results.
  - Only the low-rank and Crippa bullets support the heading. Line 26 repeats the over-attribution to one-strength models.
- **Lines 627–630 (bounds) and lines 169–173 / 26 conflict.** The bounds subsection says adopting needs "an observation rule that does not depend on realised outcomes, or an added selection model". Lines 169–173 and the key finding at 26 say worst-case and trimming bounds need no such rule. The subsection merges identified sets with worst-case bounds.
- **Line 519–520 is filed on the wrong side.** Brawl Stars, where the overall value beats a linear strength model 79.7 to 53.0, is listed as evidence *against* "a pair layer adds nothing over an overall rate". It does not bear against that claim; if anything it favours the overall rate.
- **Sparsity is never located for the target setting.**
  - Contradiction 2 (384–388) says the three senses of "sparse" do not transfer between each other.
  - Yet the key findings (23–25), finding 2 and the one-strength evidence (580) use "sparse" without saying which sense.
  - The evidence at sparsity comes from thousands of players or teams (Limits, 844–845). A strategy table has few units with possibly moderate counts each, but thin pairs.
  - The synthesis never says which sense describes the seed's setting, so a reader cannot tell which sparse-data results transfer.
- **Line 334** says "contested in cost (contradiction 3)", but contradiction 3 is labelled `qualifies`. "Contested" is a reserved marker term.
- **Line 573** turns a scoring convention into a failure: "unseen pairs are where tabular methods fail". Line 219–220 says only that one study scores a missing prediction as wrong.

## 3. Contradictions — present and mostly substantive, with some smoothing

- There is a `## Contradictions` section with 19 items plus a composed cross-facet tension. The items are labelled by relation and set out side by side.
- Smoothing shows in the headlines: StarCraft II as "the exception" (24, 87–88), and Dota 2 as "not" adding accuracy (27). See Coherence.
- **Contradiction 11 (444–448)** is labelled `tension`, but the two sides measure different things: a judgement about a uniform skill bias, against per-deck differences between rank groups. `incommensurable` may fit better. "The larger of which exceeds" is also unclear: both +3.55 and −4.64 exceed 3.4 in absolute value.
- **Contradiction 15 (468–469)** is only a cross-reference ("Covered in finding 9"), not a side-by-side statement in the Contradictions section.

## 4. Groundedness — candidates for spot-check

- **Line 218, unmarked composed superlative:** "Unobserved pairs are where the options differ most". The same paragraph says no source compares them.
- **Line 272, unmarked composed heading:** "The differences at stake are small against the test sets used to find them". It is composed and its meaning is unclear.
- **Line 665:** "The literature at comparable sparsity is thin for every option" is a composed judgement with no marker.
- **Lines 608–610, possible misstatement of Elwert–Winship:** "a proxy affected by the strategy can induce selection bias, and one that affects the outcome overcontrol bias".
  - In the usual statement of collider and overcontrol bias, selection bias needs a variable affected by both treatment and outcome.
  - Overcontrol bias comes from conditioning on a mediator.
  - Conditioning on a cause of the outcome alone is not overcontrol.
  - Check this against the attestation.
- **Line 61–62 / 846:** the text says 8 low-depth records are marked with `{confidence: search-summary}` or `{confidence: snippet}`.
  - Only five distinct marked handles appear: 2117, 112, 2209, 2210 and 2214.
  - `{confidence: snippet}` never appears.
  - Check whether the other three low-depth records are cited without a marker.
- **Line 499–501:** "The tennis tours are seeded elimination brackets [mac2-pair-chen-joachims-bladechest]{2102}". Confirm the attestation carries this specific, because a composed conclusion about elimination dependence rests on it.
- **Lines 83 and 787 hedge in prose:** "apparently per pair" has no `{ambiguous:}` marker. Line 157 uses "(introduction only read)" in place of a `{confidence:}` marker.
- **Lines 75–76, 666, 804–806 and 853–855 refer to authoring history in the body:** "the three briefs that could have held it", "Specialists were asked…", "One specialist brief contains…". This fails the agent-task-context test. It is minor for a campaign parent.
- **Lines 836–839 correct an upstream analytical artifact** (the domain map's "when pairing is not random"). Nothing records whether the domain map itself was reconciled.

## 5. Recommendations (priority order)

1. **Complete Decision relevance for each option.**
   - Add "Retaining the per-pair form against it would need:" to one-strength (575), structured term (589), bounds (621) and no pair layer (632).
   - Add a "Next evidence that would settle it:" line to each option, naming the experiment number(s) that address it.
   - Replace the stub at 663–666, and fix the framing sentence at 554–555 so it lists all four elements.
2. **Locate the seed's sparsity among the three senses** (contradiction 2, 384–388). Add a statement, marked `{inferred}`, of which sense describes the strategy table: few units, thin pairs. Qualify "sparse" in key findings 23–25, the heading at 87–88 and line 580 so readers can tell which results transfer.
3. **Fix the headline smoothing.**
   - Line 24 and lines 87–88: state that a third paper found scalar Elo ahead on StarCraft, so StarCraft II is contested, not an exception.
   - Line 27: change "not in another" to the measured small gains (0.4 and 0.13 points).
   - Line 25: add the per-player TrueSkill gap (2.5 to 3.1).
4. **Narrow the heading at 148–149 and key finding 26.** The one-strength bullets (151–153, 163–164) do not state an assumption that observation is independent of results. Either cite a source that does, or limit the claim to low-rank completion and identified sets.
5. **Split the bounds subsection (621–630)** into identified sets, which need the observation rule or a selection model, and worst-case or trimming bounds, which need no such rule and pay in width. That makes it consistent with 169–173.
6. **Add the hybrid to the approaches table and Decision relevance:** per-pair shrinkage toward a one-strength prediction (experiment 1, line 676; question 2). Give its evidence level, which appears to be none found.
7. **Reconcile the Hearthstone and Age of Empires II figures** at 104–107, 137–139 and 401–405. Name the model behind "a rating alone" and the dataset for each figure pair.
8. **Add the independent-level evidence to the structured-term evidence bullet (591–597):** Tang's four-dimensional Elo (90–93) and the Lin re-implementation (293, 403–405).
9. **Move the Brawl Stars item (519–520)** out of "Against". Re-describe it as a case where a strength model fell well below the overall rate.
10. **Mark or remove the composed claims** at 218, 272 and 665. Spot-check 608–610 against the Elwert–Winship attestation.
11. **Reconcile the low-depth count** (8 stated, 5 marked handles found) at 61–62 and 846. Mark any unmarked low-depth citations.
12. **Restructure the disconfirming analysis** so each option has at least one disconfirming entry, including one against per-pair shrinkage toward a unit-level value.
13. **Expand the scenarios** at 319–321 and 332–334 into failure and correction traces. Add a drift scenario: gradual change in pair strength over time.
14. **Minor fixes:**
    - Line 334: replace "contested" with the label used in contradiction 3.
    - Line 573: replace "fail" with "have no prediction".
    - Contradiction 11: reconsider the relation label and fix "the larger of which".
    - Contradiction 15: state both positions side by side.

## Approach families I expected and did not find (my own general knowledge, unsourced)

- **Dynamic or time-varying paired-comparison models** that smooth strength over time: state-space Bradley-Terry, whole-history or "through time" rating variants. These matter for a changing metagame. Sequential ratings are covered; smoothing over time is not.
- **Hierarchical Bradley-Terry with a random pair-interaction term**, fitted as one model so that pair departures are shrunk toward the strength-difference prediction. This appears only as an experiment arm.
- **Similarity- or feature-based borrowing across strategies:** shared card content, archetype family, kernel or Gaussian-process priors over strategies, completion with side information. Composition features are mentioned once (339–340).
- **Ignorability of outcome-dependent sequential designs for likelihood inference.** Pairing that depends only on observed past results is generally ignorable for likelihood-based estimation. With heterogeneous pilots, much of the bias from record-based pairing runs through pilot skill rather than the pairing design itself. The synthesis does not separate these two mechanisms.
- **Distribution-free interval methods** such as conformal prediction, and calibration diagnostics such as reliability curves, for pair probabilities.
- **Model stacking or averaging across pair-layer options** as an alternative to choosing one. Forecast combination appears only as an encompassing test.
- **False-discovery or local-fdr framing** for flagging lopsided matchups across many cells.
- **Draws and the game-versus-match level:** ties and best-of-three aggregation as a modelling choice for the pair table.
- **Strategy-label error and heterogeneity within a label:** misclassified or merged archetypes. This parallels player-identity linkage but is not covered.
- **Documented practice from high-volume matchup-statistics services** in card games, beyond the two practitioner sources cited.
