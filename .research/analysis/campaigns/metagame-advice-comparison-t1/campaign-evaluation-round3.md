---
provenance: agent-evaluation
updated: 2026-12-20
gate: evaluate
round: 3
assessed_input: parent.md after correction 2; seed only (seed restated with the commissioned decision-rule hypothesis)
isolation: a fresh evaluator read parent.md and the seed; discipline bundle inlined verbatim
verdict: NEEDS-REVISION
---

## Evaluation of `metagame-advice-comparison-t1/parent.md` (as of correction 2)

I read only the parent synthesis and the seed, and nothing else.

**Verdict: NEEDS-REVISION.** Two material defects remain. Both sit in the "How the evidence stands against the commissioned hypothesis" passages, and each needs about one sentence to fix. Everything else is minor.

### 1. Coverage
All of the seed's scope is present:
- **The 44 approach rows.** They cover every alternative the seed names in all three choices. Every field, rule and validation alternative maps to a row.
- **Decision relevance.** For each choice it has evidence by level, "would have to hold", "would need" for retention, a hypothesis status, and next evidence.
- **Other required sections.** All seven scenarios are covered. Also present: a maximum-variation section ("Where the approaches differ most"), a disconfirming analysis, two contradiction lists, vocabulary, 19 experiment designs (F1–F6, R1–R7, V1–V6), 19 questions, a reading-depth statement, and possibly-new flags with a caveat about partial reading.
- **Commissioned question.** The linear-utility question is answered directly and marked `extends`.
- **Experiments match the next-evidence lines.** The one gap, set/scenario sizing, is stated openly ("No design is offered … that remains question 19").
- **Gap: levels missing for some approaches.** The tables' "Highest evidence level found" column often does not use the four-level vocabulary. Examples: "Player-level simulation", "Narrative illustration", "Laboratory fits", "Simulated noisy meta-games", "Computational correctness only", "One election with a later benchmark", "Field test of prediction for all players". The Decision-relevance lists are "selected rows", so several commissioned alternatives have no explicitly stated level anywhere: player-level opponents-met simulations, dynamical ranking, within-sample resampling, synthetic ground truth, and the lower-bound gate.

### 2. Coherence
The document is generally coherent, and the joins between briefs are well signposted. Inconsistencies:
- **Cross-facet finding 1.** The heading ("No application to tournament strategy advice with a later-outcome check, in any facet") is absolute. The body closes on a narrower claim: "none reports an out-of-sample check … by a party other than its author". Finding 7 also describes the repository's "ledger of pre-stated claims scored later", and the body never says whether that ledger counts as a later-outcome check of advice.
- **The between-sources contradiction list breaks the document's own sorting rule.**
- Contradiction 18 cites only [mac1-dval-trps]{1404}, so it is a qualification within one source. Correction 2 says "Moved a single-source pair out of the between-sources list", but this one is still there, so that correction was not carried through.
- Contradiction 15 says outright "not a disagreement", yet it sits under "disagreements between sources".
- **Reading depth.** "Eight were read only as an abstract … where they are cited they carry `{confidence: …}`", but Limits names only seven such sources. Scenario discovery [1017] is "read at abstract and introduction only", but it carries no confidence marker in the table or in Decision relevance ("Designed or advocated: scenario discovery [1017]"). Either it is the eighth source and is unmarked, or the eighth is never named.
- **Contradiction 9.** "`incommensurable` for the first pair; `qualifies` for the second" does not say which sources make up each pair.

### 3. Contradictions
- **Contradictions are left standing; none is smoothed into convergence.**
- Cross-facet finding 2 explicitly declines a unifying account and points to contradictions 1, 2, 6, 8 and 14.
- The relationship types are used carefully, and the closing note explaining why none is marked `contradicts` is well justified.
- Contradiction 3 and the field condition on opponents met both keep the repository's two internal statements apart.
- **Omission.** Contradiction 18 (log loss and a rank-probability score reversing the order of the two best predictions) bears directly on "what the protocol must score". The validation hypothesis passage does not draw on it.

### 4. Groundedness
- **Markers are used densely and mostly correctly.**
- The Cross-facet and Decision-relevance sections are marked composed as a whole.
- The status passages carry `{inferred: aggregate}`.
- The arithmetic is marked and checks out: no-assumption bound 0.25×0.2 = 0.05 and 0.05+0.75 = 0.80; an 80% reduction means about 5× the error.
- The linear-utility derivation is `extends`. Its Jensen directions for the minimum are correct.
- The 0.85/1.03/1.54 sizes match the expected maximum of 3, 4 and 10 standard normals.
- **Imprecisions:**
- "An average over a bootstrap distribution reproduces the statistic at the raw estimates" is true only in expectation or approximately. It should be qualified.
- "the bound is conservative … a sufficient condition, not a necessary one" (Cross-facet finding 9 and the Disconfirming analysis) is unmarked. It reads as either sourced or composed, and I cannot tell which.
- **Level placement.**
- "Expected loss" is placed at Documented through [1204]. The table row for expected loss cites [1205][1208] and says "Advocated and in A/B use".
- Leakage audits are placed at "Independently measured" through [1516]. That source shows that third-party re-analyses found leakage. That is not obviously an evaluation of the audit approach against a known truth.
- **Evidence levels in Decision relevance against the tables.**
- **Matches:** every row I compared that appears in both places, including the repository at self-reported Demonstrated, Roelofs moved to Demonstrated because of author overlap, ICM as independently measured model accuracy only, nowcasts as "partly independent", and selection and truncation corrections as independently measured in other fields.
- **Mismatches:** only the expected-loss citation locus and the missing-vocabulary rows noted under Coverage.

### 5. Hypothesis passages: do they follow from the evidence the document presents?
- **Field: follows.** No source measures a published count against a full field. The cut-composition analogue (5–18 points) and the self-reported "changes little" are set side by side. Workability is scoped by data availability, and the conclusion "unshown, not shown to be absent" is sound. One wording defect is material (item 2 below).
- **Rule: mostly follows. The final sentence does not (material).** The passage itself says "Optimism. Proved in general and unsized for this setting", and its next evidence (R1, R3) is a measurement at the data's own scale. It then closes with "This agrees with the commissioner's expectation that the literature frames the rules and the competitor's objective decides among them." That is true for the tail, regret and attainment rules. For the estimate-error rules (correction, shrinkage, probability of best, abstention threshold), the document's own conditions turn on the number of options, the spread of sample sizes, and the claimed-against-realised record. Those are data measurements, not the competitor's objective. The passage also leaves out a relevant sourced point it uses elsewhere: posterior-mean selection carries no expected disappointment under a correct prior [1200], with contradiction 4 qualifying this for fitted priors.
- **Validation: follows, with an imprecise status line (minor).**
- The split between failures of conduct and decision-level evaluation is well argued.
- Re-reading the betting result as calibration rather than a failure of proper scoring is correct.
- However, "The hypothesis holds, in other fields, for failures of conduct" does not remove the failures the preceding bullet says the seal already excludes (reuse of the confirmation data and selection on it). It also does not state the evidence level: only leakage rests on third-party real data, while reuse, overfitting and test size rest on synthetic or simulated demonstrations.
- The commissioner comparison ("Against the commissioner's expectation") pushes back appropriately on the shape question.

**Recommending despite the commission:** I found none. The conditions are phrased as conditionals, the experiments are designs that state they predict nothing, and "validated" is left open.

### Priority-ordered recommendations
1. **Material.** Rule hypothesis passage, final sentence. Limit the agreement to choices driven by the objective (tail, regret, attainment). State that the estimate-error rules (correction, shrinkage, probability of best, abstention) point to a measurement at data scale (R1, R3), so the "mixed" expectation includes a measurement component. Consider adding the posterior-mean no-disappointment result alongside contradiction 4.
2. **Material.** Field hypothesis passage: "0.05 to 0.80 in the illustration above, and 0.46 to 0.64 with assumptions in another field". The second figure is a range of *widths* (as the conditions section says, "widths of about 0.46 to 0.64"), but placed next to an interval it reads as a narrow bound of [0.46, 0.64], which reverses the workability point. Reword it as widths.
3. **Minor.** Move contradiction 18 (single source) to "Qualifications within one source". Either move contradiction 15 or retitle what it is, because it is declared "not a disagreement". This completes correction 2.
4. **Minor.** Validation status line: remove what the seal already excludes and state the evidence level (one real-data third-party source; the rest synthetic or simulated). Mention contradiction 18 as bearing on "what the protocol must score".
5. **Minor.** Reconcile "Eight" with the seven sources named in Limits. Mark [1017] with a confidence marker, or name the eighth source.
6. **Minor.** Express each table's "Highest evidence level found" cell in the four-level vocabulary, so the levels of rows absent from Decision relevance are recoverable.
7. **Minor.** Align the evidence-level placement for expected loss with its table row.
8. **Minor.** Align the heading of cross-facet finding 1 with its body's "by a party other than its author" qualifier, and say how the repository's ledger is classified.
9. **Minor.** Qualify the bootstrap sentence as "in expectation". Mark or cite "the bound is conservative / sufficient, not necessary". Name the pairs in contradiction 9.
10. **Minor.** Limits names the repository as a leg of contradictions 2, 3, 9 and findings 2 and 4. It also carries finding 7, the field-shift scenario, two field conditions (opponents met, skill weighting) and the field status passage.

### Claims to spot-check against sources
- **Cross-facet finding 2:** Almalik 48.0% coverage [1001]; AKM median bias 0.61 → −0.18 and MAE 0.65/0.64 against 0.61 [1202]; Brown "naive predictor worst in every situation" [1218], and whether that is a Demonstrated or Independently measured level.
- **Cross-facet finding 3:** the 17.8/13.5/5.0-point sums and their mapping to [1111]/[1108]/[1109]; the "convert well" quotation [1005].
- **Cross-facet finding 6:** about 900/400/50 trajectories, and "a bound that can miss its stated error rate" [1409].
- **Cross-facet finding 9:** 10³ samples [1303]; 1,097 at ε = 0.05 [1300]; 59% of cells under 5 matches [1005]; whether the "sufficient, not necessary" characterisation is sourced.
- **Field-shift scenario:** 34.3 → 23.8 and 8.2 → 24.5 across two different tables [1108][1110]; "20 log-likelihood over 17,123 held-out players" and "only visible above 0.5% share" [1120].
- **Optimism sizes:** Smith–Winkler 0.85/1.03/1.54, and 0.21 at a separation of 2.0, from the erratum [1201].
- **Bound widths:** Manski–Molinari widths 0.46–0.64 [1013].
- **Contradiction 1:** McShane "4% to 15% worse" and its stated conditions [1000]; Kvarven's premise, read at abstract depth [1018].
- **Repository quotations [1120]:** "is a null result", "Swiss pairs everyone into much the same field", "late-round opponents skew toward whatever is doing well", "changes little", "spreads decks ~1.2x further apart", "collapses to inertia".
- **Equilibrium sources:** Pokémon equilibrium 96.5–98.3% and 2.1%, and cell intervals "not propagated through" [1310]; HSReplay "second-to-worst" [1311].
- **Betting season:** Walsh "disappeared in the second half"; accuracy under half a point apart with return differing by tens of points [1401].
- **Small-sample and sequential testing:** Coroneo–Iacone 7.7–19.6% at 40 periods [1508]; Choe–Ramdas (−0.00265, −0.00062) [1511].
- **Leakage:** Kapoor 329 papers in 17 fields, and whether "Independently measured" is the right level for audits [1516].
- **Holdout reuse:** Roelofs' author overlap with Dwork and Blum [1504].
- **Preregistration:** Scheel 44% against 96% [1518]; Claesen 24 of 27 [1519].
- **CMS:** "may perform poorly under finite-sample minimax regret criteria" (cited through the paper) and the asymptotic-equivalence wording [1203].
- **Finish and selection sources:** ICM 33,478 players [1308]; TRPS 85% of simulated 8-team events [1404]; worlds-deck-sim "less than a 0.17%" [1312]; BGK "cannot prove" [1009]; Bryant–Efron–Petrosian, an understated threshold giving spurious dependence [1008]; Wolffram "roughly 80%" and "partly independent" [1004].
