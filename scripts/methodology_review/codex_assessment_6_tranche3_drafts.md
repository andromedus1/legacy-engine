# Independent assessment — tranche 3, D5 and D6

Baseline `2ba217a153946dea6ae4747a24b88635b27e4c88`, December 22, 2026. I reproduced the measurement script in memory, checked the published snapshot, reconstructed the six evaluation periods and inspected the research and detector evidence.

**The most consequential finding is that excluded ban-exposure evidence can re-enter through pre-disturbance priors. Removing it changes the published floor leader.** The host missed this pathway.

## 1. Measurement accuracy

The script uses the correct production projection, including positive-match interval overrides. Its JSON reproduced exactly after serialization. The host's interpretation contains several errors.

### Served population

| Measure | Host | Reproduced among eligible opponents |
|---|---:|---:|
| Directed non-mirror cells | 7,140 | 7,140 |
| Current-direct | 3,489 | 3,420 |
| Localized-clean-direct | 769 | 764 |
| Era | 2,967 | 2,956 |
| Pre-disturbance | 1,470 | 1,468 |
| Pre-disturbance boundary after August 10 | 625 | 624 |

The host counted all opponents of eligible subjects in the source totals. The extra 85 cells face `Unknown`, which is excluded as a candidate but retained as an opponent. The other 14,790 cells use the missing-cell prior. The complete served population comprises 22,015 directed non-mirror cells.

The source medians of three and seven matches, 7.53% median pre-disturbance field weight, 10.78% era weight, 24 pre-disturbance floors and 25 era floors reproduce.

Evidence in `scripts/methodology_review/tranche3_shape.py:12–32,49–68`, `workflows/deck_ranking_evaluation.py:184–240`, `scripts/refresh_best_call_ranking.py:1942–1976,2007–2020` and the reproduced `deck-rankings-D.json`.

### What a pre-disturbance value means

All 1,470 served pre-disturbance cells have zero direct matches. Their posterior mean equals their prior mean to numerical precision. The prior has strength 15. Literal floating-point equality holds for 1,377.

However, **460 have no pre-boundary head-to-head match either**. Those serve the subject's historical shrunk marginal. The remaining 1,010 have historical pairing observations. All 24 deciding pre-disturbance floors have earlier pairing observations.

The underlying scan covers all available history before the boundary. It does not isolate the immediately preceding stable era.

Evidence in `analytics/matchup.py:85–105,294–298,992–1016,1040–1051` and `advisory/deck_ranking.py:348–355`. My independent reconstruction of all 1,470 means had maximum absolute error `1.11e-16`.

### Boundaries and direction

The 31 dates are effective pairing cutoffs contributed by detected entity horizons. They span May 13, 2024 through November 9, 2026. I identified 51 contributing entities. Their winning boundaries had 33 unattributed, 15 ban and three release attributions. Attribution follows detection. These are neither 31 declared events nor independently detected pairing changes.

The seven apparent direction differences are a measurement bug. `tranche3_shape.py:20–22` stringifies the entire directional `pair_window` when `since` is null. Reversing subject and opponent changes that string. All seven are full-history cases. Published interval strings agreed across every reciprocal pair, as did counts and complementary wins.

Evidence in `analytics/eras/run.py:337–355`, `eras/consume.py:320–348,495–514`, `matchup.py:977–990,1030–1046`. METH-013 survives, with no observed directional-window explanation.

### The approximately 17% figure

I reconstructed 2,519 decisive matches.

| Disposition | Matches |
|---|---:|
| Classified non-mirrors | 2,018 |
| Unclassified | 420 |
| Decisive mirrors | 77 |
| Card metadata quarantine | 4 |

The fraction is 16.67%. The interpretation is wrong. All 420 involved missing round-to-deck matches, including 328 with one missing side and 92 with both missing. All were paper results. The snapshot contains zero null deck archetypes.

`Unknown` is a classifier output and survives classification. It appears in 62 otherwise valid later non-mirrors. The current-regime count of 124/10,164 is also `Unknown`.

The reported 92 mirrors include nondecisive records. The 2,018 are valid evaluation cases, of which 1,862 received at least one scale-one prediction.

Evidence in `workflows/ranking_benchmark.py:823–881`, `workflows/deck_ranking_evaluation.py:486–515,572–585`, `archetype/matcher.py:127–131,144–177` and review record lines 1874–1877.

## 2. Finding assessments

| Finding | Status | Severity | Disposition |
|---|---|---|---|
| METH-014 | Supported in part | Non-major | Correct the population and narrow the evidence gap |
| METH-015 | Supported in part | Non-major as drafted | Retain with corrected description |
| METH-016 | Supported in part | Non-major | Replace provisional wording with the specific calibration gap |
| Proposed METH-017 | Supported | **Major** | Assess admission of excluded exposure evidence through priors |

### METH-014 — Label error and grouping

Hard classification is real. The claim that grouping effects have gone entirely unmeasured is too broad. Existing decision-unit diagnostics measure parent versus camp floors, composition and pilot overlap. The published snapshot has 27 usable comparisons. Eldrazi's pooling uplift is 2.98 percentage points and its parent-minus-weighted-camp floor gap is 9.14 points. The September benchmark's `decision-units.json` had 16 comparisons among 29 parents.

These are descriptive differences. They do not establish which grouping makes better forward decisions. See `docs/analysis/best-call-ranking.md:133–143` and `archetype/labeler.py:74–103`.

**Strongest counterargument.** Sparse pairing evidence, existing expert rules and descriptive camp checks can make additional classification complexity unjustified.

**Proposed analysis.** The suggested independent source label is unavailable. I inspected all 3,272 cached ledger payloads containing 81,999 deck records. Their deck fields contain no archetype name. Matching the September and December databases by tournament, player and exact card-list fingerprint gave 68,929 common labelled lists and zero label differences. These are repeated project labels, unsuitable as independent truth. See also `ingestion/store.py:65–73,667` and `docs/briefs/ingestion-archetype-contracts/parent.md:48–57`.

The cheapest useful test is to reuse the existing camp diagnostics, perturb plausible splits and merges, and recompute both calls. Separately measure sensitivity to fallback labels, conflicts and `Unknown`. A confusion-based correction requires independent adjudication or explicit hypothetical error scenarios. Move unmatched-round selection to METH-008/011.

### METH-015 — Historical borrowing

The zero-current-match observation stands with the corrections above. The cross-era rule is conditional on an era-sourced boundary and `n < 100`. Positive direct interval overrides supersede the scalar estimate. The current method already admits selected clean historical observations directly.

**Strongest counterargument.** Historical pairing information may outperform an unconditional marginal or 50% when current support is absent. Its age alone establishes no error.

**Proposed analysis.** Feasible but weakly discriminating. I joined the six frozen scale-one grids to reconstructed later outcomes. Only **162 physical matches** touched a pre-disturbance prediction, 133 in both directions and 29 in one. The origin counts were 25, 18, 6, 91, 22 and zero. One event supplied 40 of the 91.

Start with those existing predictions, report event-cluster uncertainty, and separate historical head-to-head support from marginal-only borrowing. The previously proposed pooled record mixes windows in 504/519 rows (record:1873). A boundary placebo requires rebuilding evidence selection and priors. It is a more expensive second step. Freeze a meaningful difference before interpreting the comparison.

### METH-016 — Detector reliability

The implementation combines Fisher exact presence tests, selection-corrected permutation tests for composition and share, minimum-p merging, fleet-wide BH correction and a 30-deck floor. Win rate corroborates an existing candidate. The BOCPD alarm is separate.

Evidence in `analytics/eras/detect.py:183–211,302,324–373,404–452,481–487`, `ensemble.py:112–120,143–193` and `run.py:48–63,337–362`.

Existing evidence includes:

- Zero accepted boundaries on 100 deterministic stationary entities, synthetic null candidates and a seeded 40-entity stochastic fleet with 30 buckets and at least 12 decks per bucket (`tests/analytics/eras/test_ensemble.py:70–100,327–385`).
- Three real Flow State adoption fixtures detected within one bucket, a rejected secondary Dimir change and a recorded but initially unaccepted Tron cliff (`test_ensemble.py:103–158`).
- Composition-shift and parameter sensitivity tests (`test_detect.py:87–105,219 onward`).
- Separate recurrent-equivalence controls, a candidate calibration profile and explicit rejection of candidate authority (`src/legacy_engine/data/eras/certification-v1.json:1–22`, `certification-controls-v1.json:1–12`, `eras/consume.py:632–646`).

The snapshot contains 170 detector entities. Among the 51 contributing historical cutoffs, 33 use four-week buckets, six use two-week buckets and 12 use weekly buckets. Median complete-bucket deck counts range from zero to 23.5, with median nine. Thirty-three entities fall below the stochastic fixture's 12-deck minimum. Post-boundary deck counts range from 33 to 1,266.

**Strongest counterargument.** Existing controls provide meaningful regression evidence, and conservative rejection may be appropriate. They do not estimate operating false-alarm rates, power or delay over this observed density distribution. The served snapshot has no recurrent certificate run.

**Proposed analysis.** Retain the reliability experiment, using observed bucket sizes, event dependence, shared field denominators, card selection and the complete detector-to-BH pipeline. Inject presence, composition and share changes separately and jointly. Permuting match outcomes alone tests the wrong signals. Compare against no detection and declared-only cuts. Begin with sparse and leader-relevant entities.

## 3. External evidence

The current synthesis includes correction 3, subsequently approved by its third adversarial and isolated evaluation passes (`parent.md:291–295`).

- **014:** Supported when restricted to the reviewed sources. The simulation and sign-reversal evidence concerns other estimands and domains. No game-specific effect size follows. Random label draws can themselves worsen bias (`parent.md:60–74,99,213`).
- **015:** Overstates the clinical analogy. A fixed 0.5 power-prior discount produced elevated type I error under heterogeneity. That differs from this project's fixed 15-pseudomatch prior with zero current observations. Spillover evidence is observational (`mac3-drift-vanrosmalen-historical-data.md:19–22`, `mac3-bound-he-patch-hte.md:19–22`).
- **016:** The quoted delays and global simulation sizes are supported. The exclusivity claim omits independent multi-series experiments in which local exact tests outperformed global tests under sparse changes. The no-change benchmark qualification applies to default settings (`parent.md:117–122`, `mac3-bound-de-exact-cpd.md:18–22`, `mac3-bound-vdburg-cpd.md:20–24`).

None of these external results establishes failure of this particular ranking system.

## 4. Missed findings and consolidation

### Proposed METH-017 — Exposure exclusions do not consistently govern borrowed history

The localized-ban policy excludes affected exposure periods from selected direct evidence. The scalar cross-era prior scans unrestricted pre-boundary history.

I reconstructed the policy's exposure gaps with `analytics/affectedness.py:88–154` and compared them with every served pre-disturbance cell.

| Historical pairing evidence | Directed cells |
|---|---:|
| Entirely inside excluded gaps | 497 |
| Partly inside excluded gaps | 182 |
| Entirely outside excluded gaps | 331 |
| No earlier pairing matches | 460 |

Of 24 deciding pre-disturbance floors, 20 use some excluded pairing history and 12 use exclusively such history.

Holding eligibility, field and other estimates fixed, removing gap observations from historical pairing tallies changes 19 worst opponents and the floor leader from **4c (no Red) Midrange at 47.53% to Esper Delver at 50.00%**. Filtering historical marginals too changes 23 worst opponents and retains that alternative leader. Necro Storm remains the performance leader. The sensitivity also survives reciprocal reconciliation.

This establishes a material decision dependency. It does not establish that removing all historical borrowing improves future performance. The strongest counterargument is that a deliberately discounted prior can admit information unsuitable for direct evidence. The existing interval contract permits disjoint pre-disturbance priors, while the localized-exposure contract specifically restricts selected history (`.work/active/features/epic-recurrent-stable-era-evidence-interval-consumption.md:110–114`, `feature-ban-localized-evidence-recovery.md:85–101`). Adjudicate whether that distinction is intentional and sufficiently disclosed.

Other corrections:

- D5 should distinguish label uncertainty, unit definition and missing deck coverage. `Unknown` itself determines Ad Nauseam Tendrils' 35.19% floor from five matches concentrated in one event.
- D6 includes mechanism-scoped clean-history recovery already. The host mapping understates it (`eras/consume.py:759–790`).
- Keep METH-015's historical-validity question separate from METH-001's decision-rule defect, but consolidate prior-strength questions with METH-012.
- Withdraw the directional-window explanation under METH-013. Preserve the existing major coherence finding.
- Test grouping and boundary choices jointly where feasible. Changing membership also changes detector inputs and historical admissibility (`parent.md:145–149`).

## 5. Domain-map coverage

| Decision | Substantively compared | Baseline, analogy or limited examination | Remaining gaps |
|---|---|---|---|
| D5 | U2, U3, U4, U7, U8 | U1 baseline, U5 map only, U6 documented, U9 conceptual, U10 dense-game analogy, U11 disputed lineage, U12 decision-relative analogy | Independent local labels, forward expert-versus-regrouped comparison, embedding and concept-first alternatives at decision level |
| D6 | H1/H3 variants, H2 windows, H4 evolving strength, H5 borrowing | H6 mechanism analogy and existing local implementation, H7 theory, H8 recurring-stream analogy, H9 forecasting, H11 meta-analysis | Direct hard-cut versus evolving-strength comparison, local detector calibration, scoped-transfer validation, historical-prior admissibility |

References include record lines 139–156, synthesis lines 155–172, 203–246 and 270–282, `specialists/unit-membership.md:92–102` and `specialists/borrowing-and-drift.md:86–94`.

No active U/H family was explicitly excluded by the operator. H10 is retired. Proprietary telemetry, agent play and own testing remain outside the public-results constraint. The specialist-reported categories still require whole-map reconciliation.

## Changes and verification

- **Repository changes:** None. No commits. Two incidental diagnostic logs from the incompatible PATH `peeragent` executable were relocated to the external job directory. Subsequent inbox checks used the installed compatible executable.
- **Verification:** Read-only snapshot reproduction, published-artifact comparison, cached-source inspection, six-origin reconstruction, detector evidence inspection and in-memory sensitivity analyses completed. No external requests.
- **Operational status:** Local refresh projection is stale since October 9, with legality unavailable and nine release candidates pending. No refresh attempted.
- **Outstanding:** Independent label truth and detector operating characteristics remain unavailable. The historical-prior admission decision warrants operator adjudication before a clean assessment.