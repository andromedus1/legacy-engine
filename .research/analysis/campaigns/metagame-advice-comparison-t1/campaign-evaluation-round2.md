---
provenance: agent-evaluation
updated: 2026-12-20
gate: evaluate
round: 2
assessed_input: parent.md after correction 1; seed only
isolation: a fresh evaluator read parent.md and the seed; discipline bundle inlined verbatim
verdict: NEEDS-REVISION
---

# Evaluation: `metagame-advice-comparison-t1/parent.md` (as corrected, Revisions entry "correction 1")

I read only the synthesis and the seed. I did not open any brief, attestation or other file, and I made no edits.

## Verdict: **NEEDS-REVISION**

The document is close. It does not recommend, its contradictions stay unresolved, and most composed statements carry markers. The material problems are all in **Decision relevance**:

- One of its three "Against the commission's hypothesis" passages answers a hypothesis the seed never stated.
- The other two do not fully follow from evidence the document itself gives.
- One condition for retaining the incumbent contradicts the document's own framing.
- The decisive experiments do not cover several alternatives that the "Next evidence" lines say they settle.

Every fix stays in the same section and none changes the document's position, so this is a correction, not a reversal.

---

## 1. Coverage

**Covered well:**
- Every named alternative for all three choices has a table row.
- The linear-utility question is answered directly.
- All required sections are present: evidence by level, conditions for adopting, conditions for retaining, next evidence, contradictions, vocabulary, experiments, questions, reading depth, possibly-new categories.
- All seven scenarios appear in "Scenarios across the three choices".

**Gaps:**
- **The "Next evidence" lines claim more than the experiments cover (material).** The field section says "Next evidence that would settle it. Experiments F1 to F4 below." None of F1–F4 tests:
- a reporting-delay correction (there is a delay condition, and Question 3 asks about delay);
- reweighting to a target population, or the "local field differing from online results" scenario;
- skill weighting (there is a condition for it);
- a set or scenarios in place of one forecast.

The same happens elsewhere:
- Rule section: no experiment covers abstention or deferral, presenting trade-offs without a pick (the condition "readers of a multi-option display choose at least as well…" has no design), or how well strategic-response methods predict the field.
- Validation section: no experiment covers risk-coverage reporting.
- **Maximum variation is thin (minor-to-material).** The seed asks for "maximum variation and disconfirming cases". Disconfirming cases have their own section. Maximum variation gets one sentence: "The rows span the range found, from counting what is published to models that estimate the filter…". Nothing names the extremes for each choice or the cases where approaches diverge most.
- **The yield hypothesis's else-branch is not addressed (minor).** The seed says "if no workable correction exists, retention with a stated limit is supported." The field passage concludes "Neither part is established or refuted". It never says whether "not shown workable" is enough to trigger that branch. It is not, but the passage should say so.

## 2. Coherence

- **A retaining condition contradicts the document's own framing (material).** "What retaining the two-leader rule would need" includes "the expected-performance and finish orderings naming the same leader for the events of interest." Earlier, the document says attainment rules "optimise a different quantity; they are not better estimates of expected performance", and that "the competitor's objective decides." If the objective is expected performance, a finish ordering that disagrees does not undercut the incumbent. The condition should depend on the competitor's payoff (Question 6).
- **A wrong cross-reference (minor).** Cross-facet finding 2 says its disagreements "are contradictions 1, 2, 6 and 10". Contradiction 10 ("Is conversion informative?") is not about a correction against a simpler baseline. The finding's own examples are contradiction 8 (Höhle/Wolffram nowcasts) and contradiction 14 (Brown shrinkage). It should probably read "1, 2, 6, 8 and 14".
- **Two examples in finding 2 do not fit its frame (minor).**
- Under "*The simpler version did as well or better*", the Almalik/Copas example ("coverage … fell to 48.0%") shows a correction failing under misspecification. It shows no simpler comparator doing as well.
- Under "*The simpler version was badly wrong*", Kapoor's "329 papers in 17 fields" measures how common leakage is. It is not a correction compared with a baseline.
- **"the anytime-valid methods trade validity for power" is inverted (minor).** This is in the validation "Against the commission's hypothesis" passage. The document's own source (Henzi–Ziegel) says e-values keep validity under optional stopping and the t-test "generally achieves a higher power". So these methods give up power to gain validity. The sentence is also unmarked and uncited.
- **A within-source tension filed under "Between sources" (minor).** Contradiction 3 includes "`tension` inside the repository", but the document set up a separate "Qualifications within one source" list for exactly this.
- **Metadata dates disagree (minor).** The Revisions entry is dated 2026-12-20, but `updated:` is 2026-12-19.
- **Finding 1's heading overreaches (minor).** The heading "No tournament application with a later-outcome check, in any facet" is broader than the body. The validation table lists approaches checked against later outcomes on sport data (Choe–Ramdas on baseball, Csurilla on football, the tournament rank score, Walsh on betting). The body and the Disconfirming analysis narrow the claim to strategy advice, and the heading should too.

## 3. Contradictions

Strong overall:
- 18 pairs between sources, each with a relationship tag.
- An explicit note that none is marked `contradicts`.
- Single-source qualifications kept separate.
- No resolution by paraphrase.

**Where Decision relevance quietly takes one side:**
- **Contradiction 4.** "What retaining the two-leader rule would need" says "inputs that are already posterior means, so the ranking is stable [smith-winkler]". That is the Smith–Winkler side. AKM and Mudd say bias remains when the fitted prior is mismatched, and the condition leaves prior adequacy out. Question 9 raises it, but the retaining condition should too.
- **Contradiction 3.** The warrant condition for a field by round and record cites only the repository's null result ("points against a large effect at deck level"). The same repository's method note says the opposite ("late-round opponents skew toward whatever is doing well"), and the condition does not mention it.
- **Contradiction 5.** The probability-of-best condition gives Rücker's critique as the reason. That is acceptable, since Kamalbasha also reports it with expected loss, but the condition does not show both positions.

**Format (minor).** Contradictions 7 and 14 write their relationship in marker syntax (`{incommensurable: …}`) instead of as a relationship tag.

## 4. Groundedness (citation posture only; no chains checked)

- **Composed findings unmarked in the frontmatter (material).**
- Key finding 3 ("ranking by posterior means and averaging over a posterior coincide…") is the document's own derivation; the body marks it `extends`.
- Key finding 2 is marked `{inferred: aggregate}` in the body.
- Both appear in `key_findings` without markers. That field feeds the knowledge index, where they would read as source-attested. Mark them as composed or reword them.
- **The reading-depth count does not reconcile (minor).** The depth statement says eight records were read at abstract, extract or search depth, and that cited ones carry `{confidence: …}`. Only seven carry a marker: Kvarven, the three minimax studies, DeMiguel, Cochrane and the market-share snippet. Limits separately says scenario discovery (`kwakkel`) was read "at abstract and introduction only", yet it is cited without a marker in the field table, the field evidence levels and Vocabulary. Either it is the eighth record and needs the marker, or the eighth is unnamed.
- **Unmarked composed or uncited claims:**
- "The sources read use 'validated' in at least three senses…" in the validation retaining paragraph: no citation, no marker.
- The field-shift scenario: "One week after a deck dominated two events its Day 1 share fell from 34.3% to 23.8% while a counter-deck rose from 8.2% to 24.5%". This joins figures from two sources (`pto12-standard-review`, `pto3-day1-breakdown`) into a timeline with no marker. Cross-facet finding 3 itself notes the events "differ in size, format and cut".
- "If the weights are also uncertain, the same holds only when weights and win rates are independent." This is marked `extends`, but "only when" is too strong. Zero covariance is enough, so independence is sufficient but not necessary.
- **The linear-utility answer checks out mathematically.**
- Fixed weights: by linearity of expectation, the posterior average equals the statistic at the posterior means.
- Minimum of noisy estimates: Jensen's inequality gives E[min] ≤ min E for both readings, so the directions stated are right.
- The published sizes 0.85, 1.03 and 1.54 match the expected maximum of 3, 4 and 10 standard normals.
- The bound arithmetic (0.25 published × 0.20 share → 0.05 to 0.80) is correct.
- The "about five times" figure follows from an 80% reduction.

## 5. Evidence levels: Decision relevance against the tables

Mostly aligned. These do not agree:

- **The rule section scopes its top level differently (material, low effort to fix).**
- The field section's top level reads "Independently measured, in other fields: …" and lists those measurements.
- The rule section's reads "Independently measured on choice quality for tournament-like data: none found."
- The rule table has candidates that might count as independent measurements in other fields: Brown's "Field test of prediction for all players" against later truth, and ICM's "a standing-to-finish model measured in poker". Decision relevance puts both at Demonstrated.

Use one scoping in both sections, and state whether Brown's and the ICM validation's authors are "others" in the document's own sense.
- **Roelofs is filed under the wrong level (minor).** The validation section lists "Holdout reuse was studied across real competitions by authors who overlap with the mechanisms' proposers" under **Independently measured**. By the document's own definition ("evaluated by others"), author overlap rules that out.
- **Table rows missing from the evidence-by-level lists (minor; each list says "as in the table above"):**
- Field: player-level Swiss simulations (Cseh, Sauer), Ramos's one-day calls, switching-transition matrices.
- Rule: Mudd, Eckman PGS, Clair–Letscher, Rowland, bounded-depth fits.
- Validation: HCPE, battle-royale rank metrics, within-sample resampling, Talts SBC, Scheel.
- **The deferral level is debatable (minor).** "Framework with a hypothetical exemplar" sits at Designed. Under the document's definition ("documented = a worked … example") it could be Documented.

## 6. Do the "Against the commission's hypothesis" passages follow from the evidence?

- **Field (material).** The passage says: "On the first, practitioners assert the distortion and no source measures it for tournament data." The document's own evidence bears on this more than the passage admits:
- Cross-facet finding 3: Day 1 to Day 2 share shifts of about 17.8, 13.5 and 5.0 points, a measured result-dependent filter.
- The repository's cut comparison "changes little".
- On workability, the passage lists only missing inputs. It leaves out the document's own width evidence: the no-assumption bound of 0.05 to 0.80, and widths of 0.46 to 0.64 even with assumptions. That evidence speaks directly to whether bounds can separate the candidate picks.

Separately, "each alternative needs an input the sources do not show to be available" is too broad. Share-dynamics models need only share series, and the field by round and record needs pairings. Limit it to the corrections for publication and delay.
- **Rule (material).** "The hypothesis is that ranking by point estimates is optimistic in a way some alternative handles better for a one-event choice." The seed has no yield hypothesis for choice 2, only "a question to settle" about linear utility. Attributing a hypothesis to the commission misstates the seed and narrows the choice to optimism. The commission also covers objectives, abstention, deferral, strategic response and no-pick presentation.
- **Validation (material).**
- The Walsh item is listed as a failure that probability scoring cannot detect. Per contradiction 7 and key finding 6, Walsh compared a calibration-selected model with an accuracy-selected one, and the calibration-selected model returned more. Accuracy is not a probability score. On this reading, Walsh is closer to evidence that a probability-quality criterion matched decision value.
- The listed hygiene failures (leakage, holdout reuse, a noise winner) are failures of protocol. The passage does not say how far the incumbent's sealed development-then-confirmation design already guards against them, so it does not show that they get past the incumbent.
- Unlike the field passage, it ends without saying whether the hypothesis is established, refuted or open.
- The phrase "trade validity for power" is inverted (see Coherence).

## Recommendations (in priority order)

1. **Material:** Remove the rule-choice "hypothesis" attributed to the commission. Answer against the seed's actual question and scope.
2. **Material:** Rework the field "Against the commission's hypothesis" passage:
 - weigh the document's own Day 1 to Day 2 shifts, the repository's "changes little", and the bound widths (0.05 to 0.80; 0.46 to 0.64);
 - limit "each alternative" to the corrections for publication and delay;
 - address the else-branch about retention.
3. **Material:** Rework the validation passage:
 - re-characterise or drop the Walsh item;
 - say which failures the sealed protocol already guards against;
 - add an explicit status line;
 - fix "trade validity for power".
4. **Material:** Make the two-leader retaining condition about finish-ordering agreement depend on the competitor's objective. Add prior adequacy to the "posterior means" retaining condition (contradiction 4).
5. **Material:** Add experiment designs for the delay correction, reweighting or local field, skill weighting, risk-coverage and abstention, and multi-option display. Otherwise, narrow the "Next evidence … F1 to F4 / R1 to R4 / V1 to V5" claims.
6. **Material:** Mark composed key findings 2 and 3 in the frontmatter.
7. **Material (low effort):** Use the same scoping for "Independently measured" in all three sections. Move Roelofs out of that level. Add the missing table rows to the evidence-by-level lists.
8. **Minor:**
 - Fix the cross-reference in finding 2 (to 1, 2, 6, 8, 14).
 - Re-seat or remove the Almalik and Kapoor examples.
 - Reconcile the count of eight with the depth markers (`kwakkel`).
 - Mark or cite the three senses of "validated" and the field-shift timeline.
 - Change "only when independent" to "when uncorrelated".
 - Move the within-repository side of contradiction 3 to the single-source list.
 - Narrow finding 1's heading.
 - Add a section on maximum variation.
 - Fix the date mismatch between Revisions and `updated:`.

## Claims to spot-check against sources

- Cross-facet 2: AKM median bias "0.61 to -0.18" and median absolute error "0.65 and 0.64 against 0.61"; Brown "naive predictor was worst in every situation"; Dwork "over 63% accuracy with no signal"; Kapoor "329 papers in 17 fields"; Almalik "48.0%".
- Cross-facet 3: the Day 1 to Day 2 sums of 17.8, 13.5 and 5.0 points (recompute from the three tables).
- Cross-facet 4: the repository's "~1.2x further apart" and tiebreak "did not improve".
- Cross-facet 6: HCPE "about 900, 400 or as few as 50 trajectories".
- Cross-facet 9: Rowland "about 10³ samples"; Tuyls "1,097 … ε = 0.05 … 95%"; Magicmeta "59% of the cells … under 5 matches".
- Scenarios: Metabreaker "Beta(8, 8)"; the Rücker quotation with its ellipsis; the 34.3→23.8 and 8.2→24.5 shares and whether these are consecutive comparable events; the repository's "20 log-likelihood over 17,123 held-out players" and "only visible above 0.5% share".
- Contradictions: Abousamra median error "0.7% against 2.0%"; ICM validation "33,478 players"; Scheel "44% … 96%"; Claesen "24 of 27"; Walsh "disappeared in the second half"; Hu–Wu "calibration error of 0.2 … zero payoff loss"; Nash resampling "96.5% to 98.3%" and "2.1%".
- Field conditions: Manski–Molinari widths "0.46 to 0.64"; BGK "cannot prove"; HSReplay "second-to-worst".
- Rule conditions: Smith–Winkler with the erratum, "0.21 at a separation of 2.0"; Hall "maximises net benefit … for the expected mean"; CMS "may perform poorly under finite-sample minimax regret criteria", and whether the paper itself reports it or cites it from another.
- Validation: Croushore "2.38 against 2.40"; Choe–Ramdas "(-0.00265, -0.00062)" and the distinction between describing the scored origins and claiming later skill; Coroneo–Iacone "7.7% to 19.6%"; TRPS "85% of simulated 8-team events" and "swaps the order".
- Evidence levels: whether Brown and the ICM validation are independent of the methods they test, which decides Demonstrated versus Independently measured.

File evaluated: `.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md`
