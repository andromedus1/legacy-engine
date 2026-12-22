# Independent whole-charter assessment — 2026-12-22

**Round 1 of 5 · MR-DRTE · Deck Rankings, taxonomy and stable eras**

**Baseline assessed:** `main` at `2ba217a153946dea6ae4747a24b88635b27e4c88`, the supplied review artifacts, the December 20 snapshot through November 29, and the six frozen evaluation origins. The three delivery items remain drafts. No method or page change was assessed as implemented.

References below use **R** for `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`, **S** for `scripts/methodology_review/`, and **T1–T3** for the three comparison campaigns under `.research/analysis/campaigns/`.

## 1. Assessment summary

| Disposition | Count | IDs |
|---|---:|---|
| New major finding | 1 | 018 |
| Existing finding raised to major | 1 | 014 |
| Persistent major findings | 7 | 001, 002, 005, 006, 008, 013, 017 |
| **Unresolved major findings** | **9** | **001, 002, 005, 006, 008, 013, 014, 017, 018** |
| Accepted remedies pending verified delivery | 6 | 001, 002, 005, 008, 013, 017 |
| Major risk accepted as a stated limit | 1 | 006 |
| Verified methodological resolutions | 0 | — |
| Entire numbered findings withdrawn | 0 | — |
| Non-major findings or operator questions | 9 | 003, 004, 007, 009, 010, 011, 012, 015, 016 |
| Incidental observations | 2 | OBS-001 withdrawn, OBS-002 outstanding |

The consequential new result is that **the sealed confirmation comparison reverses direction after counting one duplicated event once**. The independent label assessment also establishes that the current floor recommendation depends on a fallback-defined unit whose evidence provenance is materially different from what its name conveys.

Neither result establishes a superior replacement estimator.

## 2. New major finding

### MR-DRTE/METH-018 — Duplicate event identities invalidate part of the validation evidence and inflate apparent support

**Supported, major. D4, with consequences for D1, D2, D5 and D6.**

The evaluator deduplicates physical matches using event ID and match index. It also resamples event IDs as independent event units (`workflows/deck_ranking_evaluation.py:486–515,1025–1040,1067–1075`). Different URLs for the same event survive both operations.

I compared sorted deck, card, standings and round records after removing `tournament_id`. The sealed confirmation source contains two identical publications of event **12852808**, dated August 23. Each has 32 decks, 991 card rows, 32 standings and seven rounds. The existing `.work/backlog/bug-mtgo-event-url-alias-duplicates.md:8–21` independently documents this event.

I reconstructed all seven forecast pairs from the frozen predictions, verified their losses against the evaluation artifact and removed the second copy from the aggregate.

| Sealed confirmation | Published | One copy per verified event |
|---|---:|---:|
| Event count | 14 | 13 |
| Scored weight | 92 | 85 |
| Scale 1 log loss | 0.685469 | 0.689930 |
| Scale 2 log loss | 0.686405 | 0.688760 |
| Scale 1 Brier | 0.246262 | 0.248446 |
| Scale 2 Brier | 0.246695 | 0.247859 |
| Equal-event log-loss difference, scale 2 minus 1 | +0.000788 | −0.001191 |

The corrected equal-event interval is **[−0.007299, +0.005853]**, using the project's own `_event_mean_interval`. Confirmation remains inconclusive. Both proper-score directions reverse.

The runbook explicitly cites confirmation reversal in explaining retention of scale 1 (`docs/analysis/best-call-ranking.md:207–215`). The page repeats that explanation (`scripts/best_call_ranking_template.html:44`). Its empirical premise is unstable under verified physical-event identity.

Further reproduced effects:

- Expanded confirmation contains three duplicate event pairs, IDs **12852808, 12853185, 12853222**. Counting each once reduces 36 scored event IDs to 33. Served minus pooled-row log loss changes from −0.000863 to −0.000205, with a recalculated interval of [−0.007444, +0.004001]. The earlier inconclusive interpretation survives.
- In the current regime, I verified 14 groups of identical non-League MTGO publications, comprising **15 extra publications, 480 list rows and 105 round rows**. I required agreement of all four record sets, in addition to date and numeric event suffix.
- Two of the floor leader's three current list rows are identical publications of the same player's 19th-place finish at event **12854074**. Both are fallback labels. The third is an independently published rule-labelled list.

The duplication problem is already parked as an ingestion bug. This finding concerns the methodological consequences of treating aliases as independent validation and support units. It does not expand the charter into ingestion implementation.

**New choice required.** Decide whether to authorize a bounded correction of the evaluation's physical-event accounting and associated evidence disclosures before treating the validation design as settled. Preserve the original sealed artifacts and distinguish corrected retrospective results from fresh confirmation. No evidence here warrants automatically selecting scale 2.

## 3. Finding-by-finding assessment

| ID | Independent status | Severity and evidence |
|---|---|---|
| 001 | Supported | **Major.** I reproduced 25/85 unobserved deciding cells, 36/85 below five matches, and the leader's 0.475267 floor against Cradle Control with zero direct observations. Across both sets of 32 non-null replicates the named opponent was actually worst 0/32 times, with mean floor overstatement 0.203 and 0.166. The ranking's advantage over random selection remains credible within the generators. R1193–1214, `advisory/deck_ranking.py:348–379`. |
| 002 | Supported in part | **Major.** Independently rescoring the 97 replicates gives selected optimism 0.05767 and 0.04975, interval coverage 12.5% and 34.4%, and 21/33 null maxima at least 0.575. Neither the real leader's bias nor an optimal minimum is identified. S `second_pass/worker.py:52–76,93–119`, `aggregate.py:50–69`. |
| 003 | Supported as an operator question | Non-major. Two independent priorities are deliberate (`docs/VISION.md:94–96`). The reply “both for now” settles their provisional retention, R1069–1075. |
| 004 | Supported narrowly | Non-major. I independently reconstructed all seven fixed-cell reweightings. Necro Storm remains first, maximum movement 0.008418. MTGO without Leagues changes the floor leader to Creative combo. These are sensitivity results for one date. Forecast accuracy and local transport remain unestablished. R713–733, `advisory/recent_field.py:147–167`. |
| 005 | Supported in part | **Major.** The evaluator already computes paired intervals. The standing comparison lacks the constant and pooled-row references, and the page lacks the paired uncertainty. The confirmation sign now also fails the identity check above. R1159–1174, `workflows/deck_ranking_evaluation.py:1060–1075`. |
| 006 | Supported | **Major, accepted stated limit.** All six expanded floor-leader deciding-pair follow-up counts are zero. Cell scoring does not establish either decision's quality. The simulation distinguishes useful selection from accurate identification of a worst opponent. R1202–1214, S `second_pass/expanded_eval2.json`, `calls`. |
| 007 | Supported | Minor. The confirmation influenced retention. Neither a complete trial ledger nor evidence of repeated adaptive access is established. R640–651, runbook 207–215. Preserve the recorded deferral. |
| 008 | Supported | **Major.** I joined the sealed source to standings and recovered 98 round rows, all ranks 1–8, across 14 event IDs. One event is duplicated. The later snapshot has 1,745 raw confirmation-window rounds in 37 event IDs. Expanded scoring remains retrospective with changed classifications. R813–836,1877–1878. |
| 009 | Uncertain, needs evidence | Non-major independently. Correlation 0.974 and the 0.234 median direct coefficient do not establish dispensability. Direct ablation retains historical pairing content. Served minus ablated changes sign and both intervals include zero. R1578–1587,1656–1664,1872–1876. |
| 010 | Supported as a limit | Non-major. Player effects are omitted. I reproduce 787 handles and 6,586 sides when excluding `Unknown` alone. Excluding both `Unknown` and conflicts as R1529 states gives **780 handles and 6,533 sides** of 30,478 raw sides. The feasibility conclusion stands. Consequential bias remains unidentified. |
| 011 | Supported as a limit | Non-major. Results-dependent selection is real, while its bias in this estimator remains unmeasured. `rounds` has a match index without round boundaries. T2 `parent.md:173–195` and `mac2-pilot-hamilton-swiss-bt.md:16–23` support the qualification. |
| 012 | Supported in part | Non-major independently. Three strength scales and a plan challenger were evaluated. Missing cells get strength 2, supplied cells here generally 15. Coverage failures under the generators remain under 002. A single later binary outcome cannot directly measure latent interval coverage. R1518–1531, `deck_ranking_projection.py:46–61`. |
| 013 | Supported | **Major.** Reproduced 1,390/3,570 pairs above five percentage points of incoherence and 625 above ten. Reconciliation changes both leaders. I found zero differing paired source labels among eligible reversed cells on this page. R1588–1595, S `tranche2/served.py:43–63`. |
| 014 | Supported in part | **Major for unit identity and provenance, raised on new evidence.** The label sensitivity discussion below explains the scope. Real misclassification rates, predictive harm and the best grouping remain uncertain. |
| 015 | Supported as a limit | Non-major independently. I reconstructed 1,470 pre-boundary values, maximum error \(2.3\times10^{-16}\), including 1,468 against eligible opponents and 460 without any historical pairing observation. Validity after disturbance is unresolved. `analytics/matchup.py:992–1016,1040–1051`, R2016–2024,2173. |
| 016 | Supported as a limit | Non-major. The stationary and adoption tests are useful regression evidence. They do not calibrate false alarms, misses and delay at observed densities. R2175 and `tests/analytics/eras/test_ensemble.py:70–158,327–385`. Preserve the deferred study and its trigger. |
| 017 | Supported | **Major.** Independently reproduced 497 entirely exposed, 182 partly exposed, 331 clean and 460 historically unobserved pairing cells. The 24 deciding pre-boundary cells split 12 entirely exposed, eight partly and four clean. Removing exposed pairing observations changes 19 worst opponents and the floor leader. Contract intent remains open. R2115–2132, `analytics/affectedness.py:88–154`. |

### Withdrawals and qualifications

No entire numbered finding is withdrawn. The following earlier claims should remain withdrawn or narrowed on evidence:

- **001/002:** the first-pass reference generator, emulated-estimator fidelity, causal attribution to the cell threshold and deck-by-deck unbiasedness. R1042–1047,1240–1255.
- **005:** absence of evaluator intervals and inability to distinguish any methods. R794. The confirmation reversal as a robust reason for retaining scale 1 is additionally withdrawn by 018.
- **009/012:** treating direct coefficients as proportions of information, and describing prior alternatives as wholly untested. R1568–1573.
- **013/014/015:** directional-window explanation, the approximately 17% label-error interpretation, and direct transfer of the clinical fixed-discount result. R2169–2175.
- **OBS-001:** the third rendered recommendation allegation remains withdrawn. **OBS-002** persists. The local operations projection reports stale evidence since October 9, unavailable legality monitoring and nine pending release candidates.

## 4. METH-014 — Label and grouping sensitivity

### What reproduces

The stored label-kind ledger contains 81,024 agreements. Joining it to the snapshot reproduces all 10,164 current rows and the five reported route counts. I additionally reran classification locally for all 296 historical lists belonging to the two leaders. Their stored names and recovered routes agree in every case.

The classifier's fallback uses common-card copy counts divided by distinct entries and a strict similarity threshold (`archetype/matcher.py:144–177`). Agreement with its own historical output establishes reproducibility, without independently validating the classification.

I recomputed the class totals from the scenario records.

| Perturbation | Runs | Performance changes | Floor changes |
|---|---:|---:|---:|
| Unknown removed | 1 | 0 | 0 |
| Conflicts | 3 | 0 | 1 |
| Fallback | 3 | 1 | 3 |
| Single splits | 12 | 0 | 1 |
| All splits | 1 | 0 | 1 |
| Single merges | 10 | 1 | 2 |
| All base-name merges | 1 | 1 | 1 |
| Random to Unknown | 9 | 2 | 1 |
| Random to sibling | 9 | 3 | 0 |
| **Total** | **49** | **8** | **10** |

The reported correlations also reproduce from the summaries, with minima **0.9043** and **0.8228**. All 49 records completed without a recorded error. The repeated baseline matches at the reported precision.

### Corrections to the interpretation

**1. Era detection was not rerun.** The copies change `decks.archetype` or delete deck and card rows. They retain `entity_eras`. The evaluation adapter reads that ledger and recomputes affectedness and horizon resolution (`S/tranche3_labels.py:16–48`, `workflows/deck_ranking_evaluation.py:184–238`, `analytics/eras/consume.py:457–469,534–575`).

All 40 distinct stored variant names under the 12 split parents already have corresponding named entity rows. Newly named merged and pile units lack such rows and fall back to ban-only handling. The experiment therefore mixes regrouping with unequal access to existing history boundaries. It tests the served projection under altered labels and stored detector results. A full detector refit is untested.

**2. Five floor changes remove the incumbent from eligibility.** Both merges named by the host do so. All three fallback treatments also leave the baseline floor leader with a null rank. Five other floor changes occur while it remains eligible. All eight performance changes occur while Necro Storm remains eligible.

The fallback replacements consequently demonstrate dependence on unit construction and admission. They do not demonstrate that Dimir Reanimator outranks the same unchanged incumbent under three alternative estimates.

**3. The dependence is material.** I recovered the following for 4c (no Red) Midrange:

- 61 of 69 historical lists classified through fallback.
- 180 of 220 full-history decisive match sides associated with fallback lists.
- Both historical matches against its deciding opponent, Cradle Control, belong to fallback lists.
- Two distinct current event/player observations after verified alias removal, one fallback and one rule-labelled.

The full-corpus inclusion threshold is 176.11 match sides on this snapshot (`analytics/matchup.py:924–935`). The 40 remaining rule-labelled sides are well below it. The fallback classification determines whether this recommendation can exist.

This evidence raises **014 to major for the identity and auditability of the recommended unit**. It survives the objections that fallback is intentional and that removal mechanically changes eligibility. The charter requires a competitor to know which deck to play and judge its evidence. The public name currently conceals the dependence on a generic fallback route. Relabelling an unobserved matchup under 001 does not disclose that route. No evidence establishes that these lists are misclassified or that a different taxonomy wins more.

**4. The individual regroupings have narrower meanings.** Splits leave 217 historical and 21 current null-variant lists under their original parents. The base-name families comprise eligible labels assigned by modal recovered base. The White creature grouping matches the five curated entries exactly (`data/superarchetypes/legacy.json:18–38`), including two ineligible baseline labels. It is a real single-grouping counterexample to categorical performance stability.

**5. Noise is hypothetical.** Unknown injection samples non-Unknown lists. Sibling destinations are restricted by current support and weighted by list count. Errors operate across history, with reused seeds. The observed rates cannot be converted into estimates of real failure probability. The 2% Unknown result occurs in seed 1, which also changes the 5% result.

**6. Secondary diagnostics require care.** Common-label rank correlations exclude units that disappear. Opponent-name changes include renamings. The rank helper lacks the publisher's performance tie-break on floor (`tranche3_labels.py:50–56,136–145` versus `refresh_best_call_ranking.py:2108–2112`). The baseline has 85 distinct values on each axis. The retained summaries do not establish tie handling in every scenario.

I audited the scripts, snapshot, route ledger, all scenario summaries and production handoff. I did not regenerate all 49 full projections. Their per-deck scenario grids were not retained, so independent verification of every reported rank and opponent change remains unavailable.

**New choice required.** Decide whether to authorize a design item for disclosure of fallback-dependent candidate identity and support, or explicitly retain that risk. A future experiment separating stored-boundary effects from regrouping would require separate authorization. No taxonomy replacement is justified by these results.

## 5. Cross-component effects

### Reciprocity and exposure exclusions interact

I reconstructed the historical priors from production-resolved decisive records and the localized exposure authorities. Holding eligibility, field and other cells fixed gives the following floor results.

| Historical treatment | Served directions | Reconciled directions |
|---|---|---|
| Existing history | 4c (no Red) Midrange, 0.4753 | Dimir Reanimator, 0.4503 |
| Exclude exposed historical pairing rows | Esper Delver, 0.5000 | Esper Delver, 0.4612 |
| Also exclude exposed rows from historical marginals | Esper Delver, 0.5000 | 4c (no Red) Midrange, 0.4558 |

The last row is significant for design. The previous finding that the leader change survives reconciliation holds for the pairing-only exclusion. It does not generally hold once historical marginals are filtered as well.

The reconstruction matches all 1,470 existing prior means within floating-point precision. Filtering historical pairing rows changes 19 named opponents, filtering marginals too changes 23, and combining those treatments with reconciliation changes 30 and 32 respectively relative to baseline.

The selected direct evidence contract requires clean intersections and physical-match accounting (`feature-ban-localized-evidence-recovery.md:85–101`). The recurrent contract permits disjoint historical priors (`epic-recurrent-stable-era-evidence-interval-consumption.md:110–114`). The operator's decision about admissibility must cover both historical pairing rows and marginal contributors.

### Other dependencies

- **001/013/017:** a 50% floor after exclusion can be set by a missing-cell prior. The relabelling design must distinguish missing cells, historical priors and current direct evidence after reconciliation. The winning value alone cannot establish support.
- **002/010/014/018:** raw match or list thresholds can count repeated publications, heterogeneous fallback members and repeated pilots. The simulated 200-match condition remains exploratory.
- **004/009/013:** the seven field reweightings condition on current served estimates. Reconciliation or a strength-only replacement changes the object whose field sensitivity was measured.
- **005/006/008/018:** the same URL aliases affect validation dependence, support counts and bootstrap units. A larger retrospective outcome set does not recover an untouched confirmation.
- **014/016/017:** changing labels changes detector populations, ban-exposure denominators, eligible opponents and historical marginals together. The stored-horizon sensitivity cannot identify their separate effects.

No implementation regression was observed because no implementation has occurred. The newly established evidence defects concern the existing baseline.

## 6. Authorization and delivery audit

The verbatim decisions at R461–473,1067–1075,1268–1295,1612–1626 and 2204–2217 govern this assessment.

| Authorized action | Assessment |
|---|---|
| Domain map, two refreshes, challenges and three research engagements | **Done as authorized**, subject to the recorded gate limitations below. |
| First simulation and expanded evaluation | **Done as authorized.** The first-pass limitations and withdrawals remain binding. |
| One bounded second pass through production priors and resolving-power calculation | **Done as authorized.** Simulation and power results are conditional. |
| Retain both priorities for now | **Done as authorized.** No new objective choice is needed. |
| Retain field model and defer trial-accounting note | **Unchanged**, under the host's explicitly qualified reading of the first reply. No new decision is warranted solely to strengthen that reading. |
| Retain scripts, outputs, reports and local snapshot | **Done as authorized.** I verified the snapshot, page object, six assessor reports and 97 replicate files. |
| File call-honesty design and add the specified limits | **Done as authorized**, with wording and scope qualifications below. |
| File reciprocal-pairings design | **Done as authorized.** |
| Frozen served, reconciled, pooled and direct-ablation comparison | **Done for the four named predictions.** The additional two-row log-odds challenger exceeds the explicit four-prediction authorization. Constant 50% was previously authorized as a reference. See R1622,1632–1643 and `ablation.py:43–48,111–125`. |
| File excluded-history design | **Done as authorized.** |
| One grouping and label sensitivity analysis | **Done as authorized**, with the stored-era qualification above. |
| Additional reciprocal-estimator comparison, fresh outcomes, detector calibration or historical-validity experiment | **Not done.** The first two remain unauthorized, calibration is explicitly deferred and the historical-validity study was not commissioned. |
| Method, page or sealed-artifact changes | **Not done, correctly.** No such change was authorized. |

### Design-item checks

**`feature-deck-rankings-call-honesty.md:18–70`**

The principal remedies and additions for 001, 002, 005, 006, 008, 010–012, 015 and 016 match the decisions. Three corrections are necessary in design:

- Line 40 should identify the pooled selected-window record, distinguish match-weighted and event-equal evidence, disclose the selected confirmation population, and account for 018.
- Lines 39–46 should retain generator qualifications, distinguish absent from pre-boundary cells, correct mover counts and avoid implying that every empty pairing publishes historical evidence.
- Lines 68–70 suggest removing legacy metadata. That removal has no authorization in these decisions. Keep it outside the accepted remedies.

The item is still a filing. The headline condition, disclosure and evaluator changes remain unverified.

**`feature-deck-rankings-reciprocal-pairings.md:18–69`**

The scope correctly separates coherence from estimator selection. Lines 57–59 conflate varying windows across a pooled row with directional disagreement within a pair. The current paired windows agree. The item should also explicitly coordinate historical marginal treatment with 017. Its two-row comparison is exploratory evidence from the extra analysis identified above.

**`feature-deck-rankings-excluded-history-in-priors.md:18–67`**

The ordering of intent first, then exclusion or disclosure, matches the exact authorization. The calibration revisit trigger and coordination are present. The claim at lines 60–62 about surviving reconciliation requires the pairing-only qualification demonstrated above. No choice between the two contract interpretations has yet been made.

## 7. Coverage against the domain map

The refreshed map has 89 active entries. C6, D17 and H10 are retired. The following distinguishes actual comparison from a baseline, analogy or feasibility discussion. Exclusions refer to the operator-approved sample and public-results constraint, without attributing separate vetoes to the operator.

| Decision | Compared or examined | Excluded, held or unexamined |
|---|---|---|
| **D1** | P2–P6, P8, P10, P12. Baselines or limited treatment P1, P7, P11, P14, P15. | P9 own testing and P13 agent simulation excluded. No direct sparse forward comparison of the exact fitted prior against reciprocal alternatives. |
| **D2** | C1–C5, C8, C9, C11, C13–C15, C17. | C7 excluded. C10, C12, C16 held for source-overlap, repeated-detection and transport feasibility. C2 depends on reliable identity. |
| **D3** | D1, D2, D4–D9, D11, D14–D16, D18, D19. | D3 active sampling, D13 private opinion, D10 multi-event hedging and D12 rule-maker tiers excluded. D20 remains unsampled. D19 has limited comparative support. |
| **D4** | V1–V5, V7–V12, V14–V17. | V6 forecasting tournaments and V13 error decomposition unsampled. Forward decision-level discrimination, vintage reconstruction and physical-event integrity remain limited. |
| **D5** | U2–U4, U7, U8. U1 baseline, U5 map only, U6 documented, U9 conceptual, U10–U12 analogy or limited. | No active U family expressly excluded. No independent local labels or forward grouping comparison. |
| **D6** | H1/H3 source and scope variants, H2, H4, H5. H6 partly implemented, H7–H9 and H11 limited or analogous. | No active H family expressly excluded. No direct local cut-versus-evolving-strength comparison or calibrated detector operating curve. |

Evidence: R127–156,801–803,1608–1610,2142–2151; domain-map `parent.md:164–281`; T1 `parent.md:195–252`; T2 `parent.md:316–338`; T3 `parent.md:155–173,207–233`.

### Specialist-reported possible absences

**T1.** Enumeration of unpublished results, bounded confounding, naive-versus-econometric share forecasting and standardization fit C4/C5/C8–C10/C13–C14 and V11. Good-selection probabilities, hybrid inference, crowd avoidance, finish models and endogenous tournament simulation fit D2/D4/D6/D9/D15 with C13. Ledgers, lower-bound gates, decision-weighted calibration, conditional predictive ability, holdout budgets, disclosure audits and plasmodes fit V1/V3–V5/V8/V11/V14/V16. Release turnover and severity belong with D6. T1 `parent.md:1021–1048`, R2322–2343.

**T2.** Forecast combinations, graph-dependent shrinkage, transitivity diagnostics, sparse cycles, weighted completion, skill-proxy correction, within-player contrasts, trimming bounds, precision-dependent priors, unit-specific coverage, posterior-tail ranking and data thinning have close existing P/C/D/V counterparts. Player identity resolution remains an uncovered prerequisite. The broader P6 description requires the restriction concerning dependence on realized results. T2 `parent.md:921–959`, R2410–2441.

The isolated evaluator's additional hypotheses about hierarchical residuals, content-based borrowing, distribution-free intervals, stacking, false-discovery treatment, draw and game-level modelling, and high-volume service practice remain provisional where no verified source addresses them. R2380–2390.

**T3.** The whole-map reconciliation is incomplete in the host record. My disposition of T3 `parent.md:270–272` follows.

| Candidate | Assessment against map |
|---|---|
| Downstream label-error correction, audit samples and prediction-powered correction | Genuine coverage gap adjacent to U2/U8. These can retain hard labels while correcting downstream quantities. T3 lines 62–74,163,213. |
| Joint membership and outcome estimation | Distinct integration of U2/U4 with P-family estimation. Limited external evidence, no local validation. |
| Post-clustering inference and repeated-fit reproducibility | Missing explicit validation treatment adjacent to U3/V9. |
| Results-based merging, item-covariate paired comparisons, ranges across groupings | Neighbors of U7/U10/U12, P3/P5 and D11. No adequate local forward comparison. |
| Response-profile grouping | U10 exists. Its evidence description should incorporate counter categories, with the dense in-sample target qualification. `mac2-unit-lin-counter-tables.md:14–22`. |
| Shared paired-comparison boundaries, share-vector change detection and severity | H1/H3 scope and signal variants. |
| Spillover outside changed elements | A qualification to H6. T3 lines 105–109. |
| Competitive resets, gate-before-weight borrowing | H9 and H5 variants or combinations. |
| Retrospective smoothing versus online filtering | H4 and V15 timing distinction. |
| Role-dependent memory | H2/H4/H6 variant, without relevant local evidence. |

The label-error correction family warrants inclusion in future coverage work. Its omission alone is not a major finding. The local evidence supporting 014 is independent of that classification.

### Research verification limits

- Map refresh 2 received adversarial approval after correction. Its isolated evaluation was not repeated after correction, and its dispatch used condensed instructions (`dispatch.md:80–95`).
- T1 was accepted on the operator's specified check despite four isolated evaluations requiring revision. The final correction was not independently evaluated and seven minor items remain (`dispatch.md:56–67`).
- T2 was explicitly accepted with corrections 3 and 4 lacking fresh adversarial rereading (`dispatch.md:47–61`). The corrected two-rate interpretation agrees with the local Bober attestation, line 18.
- T3 received approval on both third passes. Its final minor changes were not reread (`dispatch.md:40–50`, `parent.md:291–295`).
- The knowledge-index layers were regenerated after the latest comparison, but their generator searches only `docs/` (`scripts/gen_knowledge_index.py:21–22,67–76`). The campaigns remain undiscoverable through those layers, already documented in `bug-knowledge-index-omits-research-analysis.md`.

The research supports alternative principles and cautions. No verified comparison establishes the best complete method for this tournament population. External generalizations beyond those records remain provisional.

## 8. Effort against charter

| Activity | Charter expectation | Recorded actual through this assessment |
|---|---:|---:|
| Domain-map scout | 1 | 1 plus two refreshes |
| Completeness challenges | 1 | 2 |
| Comparison engagements | 1–3 | 3 |
| Comparison specialist dispatches | Approximately 6–12 | 14, comprising 6 + 4 + 4 |
| Map specialist dispatches | Separate scout | 9, comprising 5 + 3 + 1 |
| Pre-round independent assessments | 1 anticipated | 6 |
| Whole-charter rounds | 1–2 anticipated, maximum 5 | 1 |

Sources: R72–78,206–226,274–278,667,970,1178,1459,1695,1984,2445–2447 and the four campaigns' dispatch records. Comparison verification alone used nine adversarial reads and nine isolated evaluations. The work exceeded the original effort estimate, which was explicitly informational.

## 9. Decisions needed and handback

Two new choices arise from the evidence:

1. **018:** authorize physical-event accounting and corrected retrospective validation disclosure, or explicitly retain the identified identity risk. The reversal of both sealed proper-score comparisons makes this consequential.
2. **014:** authorize a design item for fallback-dependent recommendation identity and support disclosure, or explicitly retain that newly evidenced risk.

The previously authorized 017 design already owns the contract-intent choice. Preserve the existing decisions on objectives, field retention, stated limits and the deferred detector study. The further estimator experiments proposed at R1888–1892 remain unauthorized. No fresh confirmation is needed for unchanged decisions.

**Verification performed:** local read-only code, research, artifact and snapshot inspection; all 97 replicate summaries independently rescored for the principal claims; seven alternative fields reconstructed; historical means and exclusion sensitivities independently reconstructed; sealed duplicate-event scores recalculated; label routes independently checked for both leaders. No external search or project-content transmission.

**Files changed or created:** none inside the repository. The older inbox executable generated a diagnostic log, which I moved to the authorized external job directory as `inbox-legacy-20261222T183144.log`. No commit, implementation, refresh or sealed-artifact modification.

## Exit outcome — Awaiting decision

Nine major findings remain unresolved. The newly demonstrated validation reversal and fallback-dependent recommendation require operator choices beyond the existing design authorizations. Those unanswered choices take precedence over pending delivery and the retained validation limitation.