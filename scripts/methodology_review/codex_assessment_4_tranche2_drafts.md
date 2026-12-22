## Errors found

**The host measurements describe a different table from the served projection.** This materially changes METH-009 and METH-012.

- `shape2.py` measures the legacy era ledger. `weight.py` obtains the published performance correctly, then compares it with statistics calculated from that ledger. Neither uses the selected projection cells for its explanatory measurements.
- `scripts/refresh_best_call_ranking.py:1829–1840,1954–1958` constructs fresh recency-weighted shares and applies positive-support interval overrides. `deck_ranking_projection.py:175–218` and `deck_ranking.py:99–116` resolve override first, then era if present, then fallback. An era cell with zero matches wins over a populated fallback absent an override.
- Of 7,826 ledger cells, 4,351 receive overrides, 2,174 change wins or sample size, and 4,350 change prior mean. Of 838 empty era cells with populated fallbacks, 442 gain direct evidence through overrides and 396 remain empty.
- All 260 published field labels have positive share. The 174 opponents outside the ledger account for 5.11% of field mass and receive weak Beta(1,1) priors. All 7,826 ledger shares differ from their published equivalents. Structural mirrors contribute 50% to performance.
- `n/(n+K)` is the correct coefficient on a selected cell's observed rate conditional on its prior. It does not measure the fraction of the performance number attributable to matching information. Every positive-support selected cell here uses a strength-15 leave-cell-out marginal (`analytics/eras/consume.py:875–902`). Other cells borrow marginal or pre-disturbance evidence, potentially including earlier results of that very pairing. The prior is itself estimated from matches.
- The draft's overall-record formula matches the second pass's `row-pooled` formula, but its inputs differ for **all 85 eligible decks**. `expanded_eval2.py:98–122` pools selected source cells. The first pass's `row-marginal` is a different, opponent-dependent comparator.

The synthesis's adversarial gate remains open. My source checks also found material qualifications below.

## Numbers reproduced

I independently reran the production inputs and projection read-only. All 92 performance values and all 23,834 published non-mirror cells' wins, counts, means and prior parameters matched the retained page exactly.

| Measurement | Host calculation reproduced | Served calculation |
|---|---:|---:|
| Empty non-mirror cells, 92 rows | 4,256/7,826 = 54.38% | 19,483/23,834 = 81.75% |
| Median non-mirror field mass under five matches, 92 rows | 83.45% | 55.13% |
| Same, 85 eligible rows | 81.10% | 53.09% |
| Median direct coefficient, eligible rows | 13.94% | 23.40% |
| Median direct coefficient, 200+ matches | 50.88%, 24 decks | 45.61%, 44 decks |
| Performance versus shrunk pooled record, Pearson | 0.849 | 0.974 |
| Same, tie-aware Spearman | 0.784 | 0.963 |
| Mean absolute difference | 0.02586 | 0.01111 |
| Necro Storm matches / direct coefficient | 70 / 8.46% | 125 / 16.06% |
| Necro Storm shrunk pooled record | 0.6176 | 0.6107 |

Served direct coefficients use the full performance denominator, assigning zero direct coefficient to mirrors. Renormalizing over non-mirrors gives 23.60% and 45.92%. Holding the host's original 24 large decks fixed gives 55.65% on the full denominator. Necro Storm remains first by both performance and pooled record.

The earlier 80.7% empty figure is correct for eligible rows, 17,757/22,015. The published median empty field mass there is 15.93%. Among eligible decks, 1,489 of 3,570 unordered pairs have at least two matches. The draft's 2,249 are directed legacy cells. Its graph also confuses six isolated vertices with six zero-match rows. Grixis Stompy has 14 ledger matches but lacks a reverse field column.

The expanded-outcome differences and intervals agree with `second_pass/power.json`. The source/event counts reproduce. The 6,254 mover names and 891 cross-source names reproduce. The 72% mover share is approximately right among event-and-name-linked sides, 143,026/198,402. Across all recorded sides it is 69.66%.

## Finding by finding

**METH-009.** The corrected correlation strengthens the descriptive similarity; the corrected weights weaken the account of extreme sparsity. Neither establishes incremental predictive value. Strong shrinkage is expected at low counts and can be optimal. A small coefficient on a systematic departure can still change a close decision. The strongest counterargument is that the pooled rate inherits historical opponent mix, whereas the headline targets a specified future field. The matchup table and floor also retain independent uses, so the claimed avoidable operating burden is unmeasured.

The Tang attestation confirms `(5+w)/(10+n)`, the 38.7–200.7 games-per-player range, losses to scalar ratings on documented sparse sets, and the slight dense Hearthstone advantage. Its neutral prior differs materially from a fitted deck prior. The StarCraft II accuracy gains are real but contested across samples and metrics. Tennis also had a reported accuracy tie, and Dota 2 little improvement. Dense deck results concern recovery.

The Bober CS:GO comparison is mischaracterized. Its prediction is `(1+w(A)−w(B))/2`, explicitly using the opponent. Random acquisition gives the quoted 0.3–1.3 points against team rating systems. Weighted acquisition gives 1.7–2.2 against Glicko-2, **2.5–3.1 against the best player-based system**. Acquisition was nonchronological. This is weak evidence for the project's opponent-blind baseline.

**METH-010.** The served estimates omit player effects. The template already cautions that intervals omit some pilot effects. The existing experimental `feature-player-effect-diagnostic` and `analytics/players/` distinguish player-aware prediction from player-neutral deck assessment. That distinction is missing from the proposal. The strongest counterargument concerns the target population and whether adjustment would remove relevant familiarity or introduce selection bias.

Chen's source records show player terms improved accuracy in **both** games, by 3.20 and 0.37 points. Interactions added 1.42 and a nonsignificant 0.13. The cited chess figure is a residual adjusted difference; the informal Hearthstone range extends to −4.64 points. These are incomparable quantities, not a common adjustment range.

**METH-011.** Hamilton and Tawn support extremising finite-sample Bradley–Terry bias under simulated Swiss schedules. Crippa explicitly excludes outcome-selected graphs. Shah and Fang describe fixed or homogeneous random settings. These results do not establish bias in the served estimator.

The unsourced counterargument is mathematically substantive. With complete observed history, a correctly specified conditional outcome model and a parameter-independent pairing rule given that history, the sequential likelihood factors into outcome terms and ignorable scheduling terms. Finite-sample estimator bias can remain. Missing earlier rounds, omitted skill, changing strength and selective publication can violate the conditions. Pilot skill is one possible channel; its dominance is unproved.

**METH-012.** “Untested” is inaccurate. Strength scales 0.5, 1 and 2 and plan borrowing were scored. Interval coverage was simulated. The unresolved questions concern calibration, causes and alternatives. Strength 15 applies to supplied cells here; absent cells have strength 2.

Yoshimori–Lahiri supports the corrected plug-in coverage ranges of 88.1–94.8% overall and 78.1–88.0% for a difficult area. Armstrong and Hoff support the average-versus-selected coverage warning. These are normal-model analogies. Jensen's fixed recipe nearly matched MAE, 4.41 versus 4.40, with worse RMSE. The 71.7% project coverage is generator-specific. An empty pairing **can** be named lowest, including through a pre-disturbance prior. The synthesis's inference about an average row prior cannot be generalized to this pipeline.

## Can the proposed analysis settle it

**Partly.** The whole-corpus comparison can measure retrospective relative predictive performance of estimator classes under declared historical conditions. It cannot establish the best current served headline by itself.

- The 106,578 records include exclusions, training observations and multiple regimes. Approximately 84,500 were decisive differently labelled matches in the earlier simulation. Effective test volume depends on event concentration, overlapping origins and eligibility.
- Fixed retrospective taxonomy introduces hindsight. Era-specific results and recent-regime replication matter more for transfer than a pooled historical victory. Simple implementations omit consequential differences in selected evidence, prior construction and field weighting.
- A cheaper discriminating comparison uses frozen selected cells, pooled rows, a reciprocal two-row baseline and an explicit pairing residual ablation on identical outcomes. End-to-end checks at additional recent origins distinguish estimator effects from pipeline effects. A decision-relevant tolerance and call-level outcomes are needed to establish equivalence or practical benefit.
- METH-010 can establish incremental prediction for recognizable repeat handles. It cannot identify causal deck strength or the reader's expected advantage. Source-local identities, earlier-event-only histories and player-neutral evaluation distinguish those questions. Under source-specific matching, excluding Unknown/Conflict and requiring separate events, only 787 mover handles cover 6,586 of 30,478 current-regime match sides.
- METH-011's online/paper contrast confounds venue with selection. `ingestion/cache.py:46–60` flattens rounds and `store.py:678` enumerates matches. Index alone establishes neither chronology nor round boundaries. Within-player comparisons still condition on survival. Verified within-event round metadata or simulated adaptive schedules would isolate more of the mechanism.
- METH-012 can compare prediction and simulated coverage. Single later binary outcomes cannot directly verify latent probability interval coverage. Uniform and strength-15 neutral priors give identical empty-cell point predictions. Spread comparisons need to account for binomial noise, reciprocal duplication and estimated row means.

## Coverage

| Domain-map families | Coverage |
|---|---|
| P2, P3, P4, P5, P6, P8, P10, P12 | Substantively compared, with P6's applicability narrowed and P8's evidence qualified above |
| P1, P7, P11, P14, P15 | Examined as baselines, neighbours or analogies; little direct decision evidence |
| P9, P13 | Explicitly excluded under the public-results constraint |

No sampled P-family appears wholly omitted from the synthesis. The proposed empirical package covers considerably fewer families. P15 remains particularly remote from an operational event-level comparison.

I broadly agree with the category crosswalk. Within-player contrasts are not automatically negative controls. Data thinning is distinct from temporal validation. Graph topology remains diagnostically relevant even when active sampling is unavailable. Forecast combination is broader than shrinking toward a model prediction. Identity resolution is a genuine prerequisite. The P6 correction is justified.

## Finding statuses

| Finding | Status | Severity | Assessment |
|---|---|---|---|
| MR-DRTE/METH-009 | Supported in part | Not major independently | Incremental benefit remains unresolved. Restate separately from METH-008, which concerns selected validation populations. The disclosure overlaps METH-005/008; the estimator question is distinct. |
| MR-DRTE/METH-010 | Supported in part | Not major | Player composition is unadjusted. Material distortion of the intended deck comparison remains unmeasured. |
| MR-DRTE/METH-011 | Supported in part | Not major | Selection mechanisms exist. Evidence does not establish consequential bias in these estimates. |
| MR-DRTE/METH-012 | Supported in part | Not major independently | Several choices have already been tested. The demonstrated interval risk remains material under METH-002. |

**Missing D1 finding — reciprocal inconsistency. Supported, major.** Among 3,570 eligible unordered pairs, observed wins and counts are perfectly reciprocal, yet 625 estimated probability sums differ from one by over ten percentage points. The maximum discrepancy is 36.14 points. Averaging each direction with the complement of its reverse, holding other cells fixed, changes the performance leader from Necro Storm to Sultai Hogaak and the floor leader from 4c (no Red) Midrange to Dimir Reanimator. This is a sensitivity result, not evidence that either replacement wins more. For the same decisive match scored in both directions, convexity guarantees that this reconciliation cannot worsen their equally weighted log or Brier loss. The existing evaluator already records reciprocity discrepancies.

METH-001 remains supported and major, METH-002 supported in part and major, and METH-008 supported and major. The corrected measurements reinforce the importance of distinguishing the actual served estimator from approximations.

**Verification and workspace.** Read-only DuckDB and independent projection checks completed. No tracked files changed. Scratch work stayed in the specified directory. The initial legacy `peeragent inbox` executable created one ignored failure log under `.peeragent/runs/`; subsequent inbox checks used the current executable. The local operations projection reports a stale refresh and pending release candidates. No refresh or external search was performed.