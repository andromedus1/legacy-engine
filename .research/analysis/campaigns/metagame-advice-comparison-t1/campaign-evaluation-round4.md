# Isolated evaluation, round 4 (verbatim evaluator report, 2026-12-20 UTC)

## Isolated evaluation: `metagame-advice-comparison-t1/parent.md` (after correction 3)

I read only `.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md`, against the seed. I opened no other file, ran no web search, delegated nothing and edited nothing.

**Verdict: NEEDS-REVISION.** One material defect remains, and it is narrow: one sentence pair in the validation passages. Everything else is minor.

### 1. Coverage
The seed's scope is fully covered.
- **Field alternatives:** all eight are tabled and have conditions (selection, bounds, delay, sets or scenarios, round and record, dynamics, reweighting, skill weighting).
- **Rule alternatives:** all are present, including regret, deferral, strategic response and presentation with no pick. The linear-utility question has its own subsection.
- **Validation alternatives:** all are present.
- **Required parts:** all are present:
- Decision relevance, with the four parts and a next-evidence line per choice;
- maximum variation ("Where the approaches differ most");
- disconfirming analysis; contradictions; vocabulary; experiments F1–F6, R1–R7 and V1–V6; 19 questions; reading depth; categories flagged as possibly new;
- all seven scenarios.
- **Commissioner's feasibility expectations:** each is weighed in its Status bullet.

Minor gaps:
- **No incumbent row in the validation table.** The validation table has no row for the incumbent itself (probability scoring at rolling origins). The validation evidence-by-level list also never states the incumbent's level. The field and rule lists both do: "On tournament data: none found for any approach, the count included" and "none found for any rule".
- **Negative-control row cites only leakage.** The row "Negative controls, permutation baselines, leakage audits" cites only the leakage re-analysis ({1516}). No negative-control or permutation evidence is shown.
- **Field status bullet skips three alternatives.** The field "How the evidence stands" passage does not mention reweighting, sets/scenarios or skill weighting. Reweighting is a "correction" in the hypothesis's own terms, and its condition ("methods for non-ignorable selection are lacking", {1114}) bears directly on "workable with public data". F1 also includes inverse-probability weights.

### 2. Coherence
The document is coherent overall, and the cross-facet joins follow from the cited material. Internal inconsistencies:
- **The PBO evidence is described two ways (feeds the material item).**
- The validation "Failures of a protocol's conduct, which a score cannot reveal" list includes "a selection winner that is noise, on synthetic series [mac1-hyg-bailey-pbo]{1500}".
- But the "A call later contradicted" scenario says that same source "reproduces a development winner falling below the median out of sample". That means an out-of-sample score *does* reveal it.
- **Asymmetric level placement under the same uncertainty.**
- The poker study ({1308}) is promoted to independently measured because "the source record does not name the model's originator".
- The batting test ({1218}) stays at demonstrated because "its record does not say which of the tested predictors its author proposed".
- Both records lack the proposer, but the defaults point in opposite directions. Minor, and both placements are marked.
- **The closing sentence of the between-sources list over-generalises.** "each pair either differs in population, baseline, score or objective, or (item 15) states complementary requirements" is not shown for item 5 (probability of best) or item 10 (conversion). Those are same-statistic evaluative disagreements, correctly tagged `tension`.
- **Item 15 sits oddly.** It is described as "not a disagreement" yet sits in the "Between sources" contradictions list.

### 3. Contradictions
- **Present and left standing.** There are 17 between-source items, each with a relationship type, plus a separate single-source qualifications list. None is resolved or averaged.
- **Tagging is honest.** No `contradicts` is forced, and `incommensurable` is used where frames differ (e.g. 3, 7, 14, 17). Abstract-depth legs (1, 13, 14) are flagged.
- **No smoothing found.** Contradictions were not merged into apparent convergence. Cross-facet finding 2 explicitly declines a unifying account.
- Minor issues are as in §2.

### 4. Groundedness (from posture only)
- **Citation posture is consistent.** Every substantive claim carries a handle.
- **Composed statements are marked.**
- `{inferred: …}` covers the arithmetic (17.8/13.5/5.0; "five times" from 80%; the 0.05–0.80 bound).
- `extends` covers the linear-utility derivation and the label-revision note.
- The section-level "Status of the conditions" mark covers every condition.
- Reduced-depth sources carry `{confidence: …}`.
- **The linear-utility answer checks out.** I checked it independently:
- The fixed-weight and uncorrelated-weight equivalence holds.
- The minimum case holds: by Jensen, the min of unbiased estimates is low in expectation, and the min at posterior means is ≥ the posterior expectation of the min.
- The Smith–Winkler sizes 0.85, 1.03 and 1.54 match the expected maxima of 3, 4 and 10 standard normals.
- **Not recommending.** I found no recommending language. "Changes the pick" is defined neutrally, retention and adoption are stated only as conditions, and the experiments are explicitly "None predicts its result."
- **Decision relevance against the tables.** The levels agree with the tables and the declared cell-to-level mapping, with three caveats:
- (a) The rule table's "Risk averaged" row says "Asymptotic theorem and one illustration". Under the document's own mapping, an illustration is *documented*, yet the Decision-relevance list puts it under designed. The disconfirming analysis also cites "numerical experiments reported through the same paper" ({1203}), which the table cell does not reflect.
- (b) Some evidence-by-level items cite sources that appear in no table row: {1304}, {1513}, {1506}, {1510}. This qualifies the claim that "the table above is the complete list".
- (c) The sealed-protocol row (Scheel {1518}, Claesen {1519}) has no stated level, and the mapping does not cover "observational comparison" or "audit". Claesen's third-party adherence audit is listed as documented, while Kapoor's third-party re-analysis is independently measured.
- **Do the three Status passages follow from the evidence?**
- *Field:* follows. "Workability is unshown, not shown to be absent" is defensible because the published fraction at the events of interest is unknown (question 1), apart from the reweighting omission noted in §1.
- *Rule:* follows. The split between objective-driven rules and estimate-error rules is supported.
- *Validation:* only partly follows (see the material item).
- **"Strategic response" bullet understates the document's own evidence.** It says field response "has one self-reported measurement". The narrow wording ("on weekly shares of one card game") is technically true, but the document itself presents Zuparic's ~20% explanatory share ({1102}) and Ramos's three one-day calls ({1103}). A reader may take the one measurement as the only evidence. Minor.

### 5. Recommendations (priority-ordered)

1. **MATERIAL: validation, the trial-count claim does not follow from the evidence presented.** It appears in three places:
 - "What a sealed development-then-confirmation design already addresses": "The design does not by itself address … the number of configurations tried before sealing";
 - the Status bullet, where the hypothesis "holds … for … the number of configurations tried";
 - the retention condition "that the number of configurations tried before sealing is small or reported [mac1-hyg-bailey-dsr]{1501}".

 **Why this fails.** The document's own premise is "If the seal holds and the confirmation data are opened once, … selection on it [is] excluded by construction". Under that premise, the number of development trials does not create a failure that the confirmation score cannot reveal. A noise winner still fails, or passes only at nominal rate, on sealed confirmation. The PBO/DSR evidence comes from backtests without a clean holdout, and the document's own scenario text shows the out-of-sample score revealing the noise winner. Listing it among failures "a score cannot reveal" therefore overstates what the evidence supports, and it bears directly on "what may be called validated".

 **Fix.** Scope trial count to claims drawn from development-stage scores and to the expected rate of confirmation success, or to a seal that is not single-use. Drop it from the "holds" clause, leaving leakage (independently measured) and small-sample size (simulated). Also remove {1500} from the "cannot reveal" list, or qualify it.
2. **Minor:** add reweighting (and a line on sets and skill weighting) to the field "How the evidence stands" passage.
3. **Minor:** add an incumbent row, or an explicit level statement, for probability scoring at rolling origins, and state the sealed-protocol row's level.
4. **Minor:** reconcile the "Risk averaged" table cell with the "numerical experiments" cited for {1203}, and its designed/documented placement.
5. **Minor:** make the poker and batting level defaults consistent, or state why they differ.
6. **Minor:** in the strategic-response bullet, acknowledge {1102} and {1103} as further, non-forecast evidence on field response.
7. **Minor:** fix the closing sentence of the between-sources list for items 5 and 10. Consider moving item 15 out of "Contradictions".
8. **Minor:** add a negative-control citation to that row, or relabel the row to what its evidence supports.

### Claims for downstream spot-check against sources
- **Cross-facet 9:** "1,097 samples per joint strategy … ε = 0.05 and 95%" ({1300}); "59% of the cells … under 5 matches" ({1005}); "About 10³ samples per profile" ({1303}).
- **Decision relevance, rule:** "falling to 0.21 at a separation of 2.0 for three" ({1200}/{1201}).
- **Cross-facet 2:** 48.0% coverage ({1001}); AKM bias 0.61 → −0.18 and MAE 0.65/0.64 vs 0.61 ({1202}); "roughly 80%" ({1004}); 329 papers in 17 fields ({1516}); "little to no signs of overfitting", ~120 competitions ({1504}).
- **Cross-facet 6:** "about 900, 400 or as few as 50 trajectories" ({1409}).
- **Field-shift scenario:** 34.3% → 23.8% and 8.2% → 24.5% (composed across {1108}/{1110}); "20 log-likelihood over 17,123 held-out players" and "only visible above 0.5% share" ({1120}).
- **Cross-facet 4:** "spreads decks ~1.2x further apart than reality" ({1120}).
- **Contradiction 1:** "4% to 15% worse … with no heterogeneity and only significant results published" ({1000}).
- **Contradiction 7 / disconfirming:** "disappeared in the second half"; "under half a point apart in accuracy … tens of points of return" ({1401}).
- **Disconfirming analysis:** (−0.00265, −0.00062) over 25,165 games ({1511}); 7.7%–19.6% actual size at 40 periods ({1508}); 85% of simulated 8-team events ({1404}); "less than a 0.17%" ({1312}); "may perform poorly under finite-sample minimax regret criteria", including whose experiments these are ({1203}).
- **Field conditions:** bound widths 0.46–0.64 ({1013}).
- **Qualifications:** 96.5%–98.3% and 2.1% ({1310}); 2.38 vs 2.40 ({1507}).
- **Contradictions 11 and 17:** 33,478 players ({1308}); 44% vs 96% ({1518}); 24 of 27 ({1519}).
- **Strategic-response condition:** the "second-to-worst" / "still among the most underplayed" reading ({1311}).
