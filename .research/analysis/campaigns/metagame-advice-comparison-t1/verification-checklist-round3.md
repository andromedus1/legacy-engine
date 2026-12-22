---
provenance: agent-verification
updated: 2026-12-20
gate: adversarial-read
round: 3
assessed_input: parent.md after correction 2; both round-2 reports; 24 attestations; the commission packet
discipline_sha256_echoed: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
verdict: APPROVED
---

# Adversarial read, third pass: metagame-advice-comparison-t1/parent.md (correction 2)

**Verdict: APPROVED.** Correction 2 introduced no material defect. Eight minor items (M1–M8) remain, and each can be fixed in a clause or a sentence in the same pass. I edited no files.

**What I read:**
- In `parent.md` (1081 lines): every section touched by correction 2, each in its surrounding section. That covers L1–200, L249–510, L510–850 and L850–1081, so in practice almost all of the file.
- Both round-2 reports.
- The commission packet in `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md` (L295–354).
- The experiment-design lists in four specialist briefs.
- 24 attestations.

The lint in `lint-parent.txt` matches the current line numbers: 373 resolved citations, 0 broken, 0 thin. All line numbers below refer to `parent.md`.

## 1. Second-pass checklist items

| Item | Status | Line | Reason |
|---|---|---|---|
| N1 | RESOLVED | L575–602 | The absence is now limited to "No source measures a published-list count against a full field". The 5–18 point cut-shift is named as the nearest measured analogue. The count of unpublished entrants is now "exists for some event types and not others". |
| N2 | RESOLVED | L392–396, L830–834 | 15 is relabelled `qualifies` as "complementary requirements … not a disagreement". The validation passage now relies only on contradictions 6 and 17. See M5 for a follow-on inconsistency. |
| N3 | RESOLVED (one residue) | L653–656 | The bullet now says "uncorrelated (independence is one such case)". The summary sentence at L661 still says "independent"; see M1. |
| N4 | RESOLVED | L649–652 | The posterior-mean plug-in equals the posterior average, and the raw plug-in equals the bootstrap average. "Differ … only through shrinkage" is stated explicitly and is correct. |
| N5 / B1 | RESOLVED | L23–24 | Key findings 2 and 3 now open with "Composed across briefs" and "Composed here, beyond what the sources state". |
| N6 | RESOLVED | L314 | "with no heterogeneity and only significant results published" matches McShane Simulation 1 (q=0, τ=0). |
| N7 | RESOLVED | L397 | "most reliable of six" matches the battle-royale abstract, which says NDCG "demonstrated more reliable performance" among the six metrics. |
| N8 | RESOLVED | L694–696 | "still among the most underplayed" matches HSReplay footnote 4. |
| N9 | RESOLVED at the cited lines; dropped again in new text | L455–456, L554–556 | "with three decks moving significantly" is restored, and "self-reported tests" is now plural. The new field passage at L581–583 drops the clause again; see M2. |
| N11 | RESOLVED | L12, L1068 | Coherent. `updated: 2026-12-19` is the local date. The second Revisions entry states "2026-12-20 UTC (2026-12-19 local, the date the frontmatter carries)". At the time of reading, 23:13 MST is 06:13 UTC on 12-20. The first entry's "2026-12-20" has no qualifier but is consistent as UTC. INFO only. |
| N12 | RESOLVED | L631–634 | ICM is moved to "Independently measured, in other fields", qualified as "the model's accuracy, not the quality of choices made with it". One new unattested specific; see M3. |
| Battle-royale "two rank metrics" (pre-existing) | RESOLVED | L266 | Now "a rank correlation", which matches the attestation: Kendall's tau was "highly interrupted by the influence of new players" when ratings were tied by default. |

## 2. Evaluator recommendations 1–8 (round 2)

| Rec | Status | Line | Reason |
|---|---|---|---|
| 1 | RESOLVED (premise rejected, rightly) | L711–731 | The evaluator, working from the seed only, said choice 2 has no yield hypothesis. The packet does state one at L306–311 ("If ranking by point estimates is shown to be optimistic in a way a correction … handles better for a one-event choice"), and so does `dispatch.md` `decision_relevance`. Keeping it and widening it to the full commissioned scope is correct. INFO: the packet's list of D3 alternatives does not name "strategic response" or "presentation without a pick"; those come from the sampled families. |
| 2 | RESOLVED | L575–602 | The passage now weighs the cut shifts, the repository's "changes little", and both bound widths. "Each alternative" is limited to the corrections for publication and delay. The else-branch is answered: "is not reached either: workability is unshown, not shown to be absent". |
| 3 | RESOLVED | L805–834 | Walsh is re-characterised. The passage says what the sealed design addresses. A status line is added. "gives up power to keep validity" is now the right way round. See M6 on how the status is worded. |
| 4 | RESOLVED | L698–704 | The finish-ordering condition now depends on the payoff, and prior fit is added with AKM [1202]. |
| 5 | RESOLVED | L604–607, L733–736, L836–838, L860–906 | F5, F6, R5, R6, R7 and V6 are added. Sizing a set is explicitly left to question 19. |
| 6 | RESOLVED | L23–24 | Both key findings are marked. |
| 7 | PARTLY | L508, L614, L631–634, L743, L757–760 | Done: "selected rows; the table above is the complete list" replaces the missing rows; Roelofs is moved to Demonstrated; the ICM placement is explained. Not done: Brown [1218] stays at Demonstrated with no statement of whether its author counts as one of the "others". The Brown attestation describes a field test of the naive, EB, James–Stein and other predictors against the rest-of-season truth, and does not say which of these Brown proposed. The validation level label also lacks "in other fields". MINOR (M7). |
| 8 | RESOLVED (one residue, M1) | various | Done: the cross-reference now reads 1, 2, 6, 8, 14 (L96); the Almalik example is re-seated under "A correction failed" (L97); the "validated" senses and the field-shift timeline are marked `{inferred}` (L801, L283); the within-repository pair is moved to the single-source list (L428–431); finding 1's heading is narrowed (L80); the maximum-variation section is added (L945); the dates are reconciled. The kwakkel count holds: 8 = 7 marked cited records plus arnold-calibration, which is not cited, and the parent never names the eighth. INFO. |

## 3. Attestation check of what correction 2 introduced

- **"publish the top finishers rather than the whole field"** [1005]: verbatim, from "MTGO Challenges publish the top finishers rather than the whole field, so decks that convert well are over-represented…". "some online events" is a fair paraphrase. Supported.
- **Entrant totals and first-day composition** [1111][1109]:
- 1111: "A total of 151 players entered … only 73 of them reached a 5-4", with Day 1 shares for every row.
- 1109: "A crowd of 457 players registered … only 289 of them (56.7%)", with Day 1 counts and shares for every row.
- Supported. I re-summed the positive Day 1 to Day 2 changes and got 17.8 (1111), 13.5 (1108) and 5.0 (1109), so "about 5 to 18 points" holds. INFO: 1108 is a combined table for two events, so "three events" is really three tables covering four events. This is inherited from cross-facet 3.
- **Fragility** [1001]: "Copas' method is not robust against other realistic mechanisms". Supported.
- **Widths 0.46 to 0.64** [1013]: "widths of the bounds range from 0.455 to 0.516 for Illinois, 0.48 to 0.637 for New York, and remains about 0.51 for Italy", under monotonicity assumptions. Supported, and "with assumptions in another field" is accurate.
- **Claesen** [1519]: in 24 of 27 studies at least one discrepancy was not fully disclosed. "often departed from without disclosure" is supported.
- **Walsh** [1401]: the calibration-selected system returned +32.45% / +36.93% against +5.56% / −75.9%, in one season. Calling ECE "a probability-quality criterion" is accurate. The "disappeared in the second half" caveat is kept in contradiction 7, though not in the Against bullet; acceptable.
- **Hu–Wu** [1408]: ECE 0.2 with "payoff loss … actually 0". Supported.
- **Henzi–Ziegel and Coroneo** (L814): t-test rejection 0.12 under optional stops, and DM size 0.077–0.196 at T=40. Supported. The power/validity trade-off at L834 matches "come at a price, namely, lower power".
- **"with three decks moving significantly"** and the other repository statements [1120]: all present in the attestation. "changes little (naive vs adjusted r = 0.97)", "is a null result", "Swiss pairs everyone into much the same field", "late-round opponents skew toward whatever is doing well". Supported where used, except the dropped clause at L582 (M2).
- **"still among the most underplayed"** [1311]: footnote 4, verbatim in substance. "gave most weight to" paraphrases "the deck that should be played most often". Supported.
- **Battle royale** [1405]: "Among all metrics studied, NDCG demonstrated more reliable performance", over six metrics. "distorted a rank correlation early": new players' default ratings give "ties in ratings that are randomly broken", and tau was "highly interrupted by the influence of new players". Supported.
- **DSR quote** [1501]: "Multiple testing exercises should be carefully planned in advance, so as to avoid running an unnecessarily large number of trials". Verbatim. "overlapping authors" is supported: PBO is Bailey, Borwein, López de Prado and Zhu; DSR is Bailey and López de Prado.
- **ICM at independently measured** [1308]: the attestation supports a check against realised outcomes on 33,478 players, with MSE 4.30e-3 against 6.77e-3. "That measures the model's accuracy, not the quality of choices" is correct. The phrase "by a party other than its originators" is not in the attestation, which names no originator (M3).
- **AKM beside the prior-fit condition** [1202]: "EB corrects the winner's curse 'when the normal prior matches the distribution of true effects, but not in general otherwise'". Supported.

## 4. The six added designs and the three "Next evidence" lines

- **Every design traces to a specialist brief:**
- F5: observation-process #3
- F6: encounter-and-dynamics #5
- R5: choice #4 and #5 merged
- R6: choice #6
- R7: objective-and-strategic-response #3
- V6: decision-level-validation #5
So "consolidated from the six briefs" (L842) still holds.
- **None predicts a result.** The briefs' "Favours …" clauses were correctly left out.
- **The three "Next evidence" lines match the design lists exactly:** F1–F6 (L604–607), R1–R7 (L733–736) and V1–V6 (L836–838). The field line correctly defers sizing a set to question 19 (L942–943). V6 builds on R5's thresholds, which is consistent. V6's two rates line up with the two risk definitions at L785–786.
- **INFO:** V6's "the rate of wrong calls that were not withheld" is slightly ambiguous about its denominator; "wrong accepted calls over all dates" would be clearer.
- **INFO:** R5 runs waiting "on past dates", while the brief's version uses simulation. Not a defect.

## 5. "Where the approaches differ most" and the linear-utility bullets

**Where the approaches differ most (L945–957).**
- The section is marked `{inferred: aggregate of the three tables}`, recommends nothing, and agrees with the tables and conditions.
- The rule and validation bullets are correct.
- The field bullet names only one axis, observation (count against bounds). The field table also spans time (window counts against dynamics models) and encounter (event-wide against round-and-record). Under the heading "differ most" this reads as complete when it is not (M8).

**Linear-utility bullets (L647–662).**
- Mathematically correct: the fixed-weight equality; the zero-covariance condition; the min-of-estimates direction by Jensen; and posterior means of the minimum sitting at or above the posterior expectation of the minimum.
- They are marked `extends`.
- One residue (M1).

## 6. New or remaining defects (all MINOR, none blocks approval)

- **M1. L661 (and L469) still say "independent"** where the corrected bullet says uncorrelated. L661 reads "whether its weights are independent of its win rates". The second Revisions entry claims the replacement was made in "the linear-utility answer". Change L661 to "uncorrelated with". L469 ("fixed or independent weights") is correct as a sufficient condition but could match.
- **M2. L581–583 drop "with three decks moving significantly"** after the repository's "changes little". This is the N9 omission again, in new text. "changes little" also measures how far opponent-mix adjustment moves the cut-against-Swiss win-rate gap (naive vs adjusted r = 0.97). It does not measure a share-composition difference, yet it is placed "Against a large effect" of share distortion. Restore the clause and say what it measures.
- **M3. L632: "by a party other than its originators" is not in the [1308] attestation.** Either record the paper's own statement of the ICM's origin in the attestation and keep the phrase, or mark it `{inferred}`.
- **M4. L725–726 overreaches with "how the field responds before an event is unmeasured for card tournaments".** The document's own L286–289 and contradiction 9 report a self-reported held-out measurement of field response on one card game's weekly shares: the replicator rule beat no-change by 20 log-likelihood [1120]. The condition at L690–691 is narrower ("in the way the method predicts"). Narrow the bullet to match, or cite the repository result as the one self-reported measurement.
- **M5. L308–311 and L410–411 disagree with contradiction 15.** The intro says the first list "holds disagreements between sources", and L410–411 says "each pair differs in population, baseline, score or objective". Item 15 now says explicitly that it is "not a disagreement". Reword the intro to "disagreements and cross-source qualifications", or move 15 to its own short note, and adjust L410–411.
- **M6. L827–829: the validation status "holds, in other fields, for failures of conduct" is broader than its own next bullet.** L815–820 says a sealed, once-opened confirmation set already excludes reuse of the confirmation data and selection on it. Limit the status to the conduct failures the seal does not address: leakage, trials before sealing, and small-sample size and power. Note the evidence levels too: leakage was measured by others, holdout reuse and noise winners only in synthetic experiments.
- **M7. Rec 7 residue, L628–629.** State why Brown [1218] sits at Demonstrated rather than Independently measured. Its field test scores James–Stein and EB predictors against later truth, and the attestation does not say Brown proposed them. Optionally add "in other fields" to the validation section's independently-measured label at L757, to match the other two sections.
- **M8. L950–952: the field bullet in "Where the approaches differ most"** should add the time axis and the encounter axis, or say it names one axis among several.

**Lower-priority notes:**
- L596–597: "need only share series and pairings, and their open question is forecast skill, not workability" understates the constraint on labelled pairings. Magicmeta [1005] says "Only events publishing round pairings contribute matchup data … most pairings never reach a sample", and question 2 asks which events have them. Suggest "need share series and labelled pairings, which some events publish".
- The second Revisions entry (L1068–1081) does not list several changes made in this correction: the ICM move to independently measured, Roelofs moved to demonstrated, finding 1's heading, the cross-reference fix, the "selected rows" framing, the rank-correlation wording, and the relationship-tag format in contradictions 7 and 14. Add one line so the log is complete.

**Checked and clean:**
- No recommendation appears in any changed passage.
- No new unmarked composed claim beyond M3. Each Against passage carries an `{inferred: aggregate}` umbrella, and every new "would need" condition falls under the Status paragraph (L497–502).
- No quotation or number missing from its attestation apart from M3.
- No inconsistency with Limits.
- Contradictions remain unresolved. The one tension the evaluator raised outside its numbered list, contradiction 3's two sides, is now shown at L554–558.

## Verdict: **APPROVED**

No material item remains. For a same-pass fix: M1–M8 and the two lower-priority notes, each at the lines cited.

Files: `.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md`, `.research/attestation/mac1-strat-icm-validation.md` (M3), `.research/attestation/mac1-field-pokemon-meta-analyzer-repo.md` (M2, M4), `.research/attestation/mac1-choice-brown-batting-text.md` (M7), `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md` L295–354 (the commission packet behind rec 1).
