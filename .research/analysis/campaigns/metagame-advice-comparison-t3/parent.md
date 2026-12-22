---
description: "Comparison of outside approaches to two choices behind strategy advice from sparse public tournament results: how units of analysis are drawn and labelled, and which history stays admissible after a change. Read when deciding whether to keep hard expert-anchored labels and hard history cuts, soften them, or replace them; it reports evidence by level and the measurements that would settle each choice, and recommends nothing."
type: brief
kind: research
content_type: campaign-parent
slug: metagame-advice-comparison-t3
research_method: /research-orchestrator
provenance: agent-synthesis
verification_status: attested
confidence: speculative
status: draft
updated: 2026-12-22
temporal_contract: re-engage-on-trigger
summary: |
  A non-recommending synthesis of four specialist briefs: how a unit label is made and how its
  error reaches estimates; what a unit is based on and how fine it should be; where history
  boundaries come from and how reliably they can be found; and how evidence is borrowed across a
  boundary or allowed to drift. Fifty-six source records were written for this comparison. Six
  were read at abstract, introduction or extract depth and eighteen more for selected
  sections only; all are named in the document and marked where cited.
key_findings:
  - "No source read measures how label error, the choice of grouping, a history cut or a borrowing rule changes pairing estimates, rankings or the chosen strategy on tournament data. Every measured size comes from another field or another quantity."
  - "Outside the game domain, label error biases estimates built on the label by an amount that depends on how separable the classes are, on whether errors are related to the outcome, and on the size of measurement error relative to sampling error. Where errors were related to the outcome the estimate reversed sign in one simulation. In some real analyses correcting for label error made no significant or no large difference, and in others it changed the estimate substantially."
  - "Merging units by results beat one strength per unit on held-out pairs within a period in two sports studies with different baselines, and finer pairing tables kept improving on one dense game dataset. No source compares a fixed expert grouping with a results-based grouping on a later period."
  - "A declared change is not shown to be a clean cut: in the game studies read, changes reached unchanged elements, were weakly related to a severity index over eleven changes, were read by one study's authors as aimed at outliers, and single bans moved few strategies in or out of a top forty."
  - "Change detection has measured reliability only in settings unlike this one: one binary stream needed about 56 to 239 observations on average to flag a shift of 0.1 in a rate; global paired-comparison detectors were simulated at 400 or more comparisons per segment, where an independent simulation in the same design family found the right number of changes in 69% to 93% of runs with one method; and on a benchmark of annotated series no detector was significantly better than reporting no change at default settings."
  - "No source compares a time-varying paired-comparison model with a fixed-length window or a hard cut at a known date. Against a constant model its log-loss gains on four long histories were 0.003 to 0.062, and within one basketball season a static model had the better Brier score."
  - "In one clinical-trial simulation, borrowing with a fixed discount inflated false positives when old and new evidence differed, borrowing that estimates between-study heterogeneity did not in the scenarios recorded, and no method adapted to a steady trend. No source applies agreement-weighted, scoped, reweighted or spread-only borrowing to tournament data."
related:
  - .research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md
  - .research/analysis/campaigns/metagame-advice-comparison-t1/parent.md
  - .research/analysis/campaigns/metagame-advice-comparison-t2/parent.md
---

# Comparison, tranche 3: units of analysis and admissible history

## Setting and posture

The setting is public, incomplete, sparse head-to-head tournament results of a competitive game whose player-built strategies form a changing metagame: about 80 strategies, most pairings unobserved, hundreds to low thousands of matches per period. Two choices are compared with outside practice: how lists of components are grouped into units and labelled, and which past results remain admissible after a rule or content change. The baseline for the first is one hard label per list from an expert-anchored taxonomy; for the second, a hard cut at declared and at detected boundaries, per unit, with earlier evidence entering only through a prior.

This document composes four specialist briefs in `specialists/`. It ranks nothing and recommends nothing. A claim without a marker is carried by the cited source record. `{inferred: ...}` marks a composition across records or briefs, or a structural reading, that no single source states. `{confidence: ...}` marks a record read below main-text depth. The domain map is a lens and is not cited as evidence. Briefs are cited by section only for statements of what a search did not find and for vocabulary.

Evidence levels, used in each finding and in the table: **designed** (designed or advocated); **documented** (described as in use); **demonstrated** (shown by its proposers); **independently measured** (shown by someone else).

## Depth of reading

Fifty-six source records were written for this comparison.

- Read at abstract, introduction or extract depth only (six): [mac3-memb-thoughtscour-archetypes]{3012}, [mac3-grain-wu-mixture-bt]{3104}, [mac3-grain-youngblood-dyncomm]{3112}, [mac3-drift-nocciola-cointegrated-window]{3303}, [mac3-drift-li-adaptive-window-selection]{3304}, [mac3-drift-dangauthier-ttt]{3310}. Of these only 3112 is cited below, with its marker.
- Read for selected sections only, which differ by record (for most, design and results without method or theory; for 3111, 3011 and 3010, without the results sections): [mac3-grain-pearce-rankcluster]{3103}, [mac3-grain-heo-clashroyale]{3111}, [mac3-bound-tian-spectral-dbt]{3207}, [mac3-bound-anderson-ecpf]{3214}, [mac3-bound-tahmasbi-driftsurf]{3215}, [mac3-drift-bong-nonparam-dbt]{3308}, [mac3-drift-li-abrupt-btl]{3309}, [mac3-drift-weru-robust-mixture-tuning]{3311}, [mac3-drift-zhou-wow-gating]{3312}, [mac3-drift-neuenschwander-mixture-weights]{3313}, [mac3-drift-cortes-importance-weights]{3315}, [mac3-drift-yusupova-adma]{3316}, [mac3-memb-magsarjav-lda-recovery]{3011}, [mac3-memb-agrawal-lda-order]{3010}, [mac3-memb-battaglia-generated]{3003}, [mac3-grain-larson-aggregate]{3106}, [mac3-bound-han-pscare]{3202}, [mac3-bound-pesaran-window]{3206}. Where one is cited below, the cited specifics are from the sections read.
- The rest were read for their main text. Appendices and proofs were mostly not read. All texts were read as extracted PDF text, so a table can be misparsed.
- Earlier records reused here: 106, 113, 501, 505, 716, 403 and 404 are at search-summary depth and are marked where cited; 715, 908 and 2010 are source-direct.

Three sources were attested twice by different facets. The figures used here come from one record of each pair where only one transcribed them: [mac3-bound-li-bt-cpd]{3201} for the change-point paper and [mac3-drift-pesaran-timmermann-window]{3301} for the window paper's panel A; the conclusions of the window paper are quoted from [mac3-bound-pesaran-window]{3206}. The two records of the dynamic paired-comparison paper agree on every figure [mac3-bound-bong-dynamic-bt]{3208} [mac3-drift-bong-nonparam-dbt]{3308}. The two records of the window paper differ in their account of the design (eight experiments in one, sixteen in the other) {ambiguous: the experiment count was not reconciled against the source; the two-break statements in finding 7 rest on the sixteen-experiment record; no other figure used here depends on it}.

## Cross-facet findings

### 1. The decision-level quantity is unmeasured in every facet

Each brief reports the same absence. No source read estimates win rates, pairing tables or ratings under label error; the measured sizes are for regression coefficients, effects and prevalence in other fields (`specialists/unit-membership.md`, section 11). No source reports the effect of a change of grouping on a rank order or a top choice (`specialists/unit-basis-and-grain.md`). No source measures what a wrong or missing cut costs in strength estimates or choices on game data (`specialists/boundaries.md`, section 5). No source reports a change in a chosen strategy from a window or borrowing rule (`specialists/borrowing-and-drift.md`, section 3). {inferred: the four absences are stated separately by the four briefs; that they amount to one absence across the comparison is this document's composition.} These are results of the searches made, not evidence that no such study exists.

### 2. Label error: the size depends on three things

Level: independently measured outside the game domain; nothing on strategy data.

- Class separation. In a simulation with four latent classes and n = 5,000, assigning each case to its most probable class biased one effect (true value 0.300) by 8.0%, 14.8% and 22.5% at entropy 0.90, 0.80 and 0.70; at the poorest separation a bias-adjusted three-step method had 3.5% and a one-step joint model 0.1% [mac3-memb-hammerton-latent-class]{3006}.
- Relation to the outcome. With a misclassified binary independent variable at about 72% accuracy the naive estimate was "severely biased" when errors were unrelated to the outcome, and when the classifier's output depended on the outcome (accuracy 74%) "the naive estimator is opposite in sign to the true parameter" [mac3-memb-teblunthuis-misclass]{3002}. The same source states that "systematic misclassification can bias inference in any direction" [mac3-memb-teblunthuis-misclass]{3002}.
- Measurement error against sampling error. A label from a classifier with 98 to 99% test accuracy, used at 16,315 observations, gave a coefficient (no controls) of 0.648 two-step, 1.052 bias-corrected and 0.563 from a joint model; the authors' reading is that "what matters is not measurement error per se but its magnitude relative to sampling error" [mac3-memb-battaglia-generated]{3003}.

Reporting practice: in one review of 48 studies using automated classifiers, 85% reported metrics such as recall or precision and one reported using an error correction [mac3-memb-teblunthuis-misclass]{3002}.

Cases where correction made little difference, and one where the answer depended on sample size, from the same records. Adjusting a misclassified covariate changed the estimate for one outcome and for two others "does not result in a significant difference" [mac3-memb-hahn-xia-mixture]{3004}. With full data, two corrections moved a topic-weight coefficient from 0.405 to 0.474 and 0.402; with a 10% subsample of the same data the two-step estimate was 0.227 and the bias-corrected one 1.054 [mac3-memb-battaglia-generated]{3003}. A case where a correction method cost more than the plain analysis: when its predictor was degraded to a linear regression, a prediction-powered analysis needed 40 labelled points where the classical one needed 35 [mac3-memb-angelopoulos-ppi]{3009}.

The bridge to pairing estimates is not in any source. {inferred: arithmetic supplied by the membership brief as its own extension: if a fraction of each of two units is mislabelled and mislabelling is unrelated to results, the observed gap between the two units' rates is the true gap times one minus the two fractions.} {inferred: at a few matches per pairing, sampling error is large relative to label error, which by the ratio the generated-variable source states would make correction matter less for single pairings than for well-sampled unit totals; no source tests this.}

### 3. Groups found from the data carry a different kind of error

Level: demonstrated, on continuous features and on text.

When groups are defined by clustering and then compared on the same data, a classical test of their difference "yields an extremely inflated type I error rate", "even if two separate and independent data sets are used to define the groups and to test"; the setting is Gaussian features with known variance [mac3-memb-gao-selective-clustering]{3007}. Topic models returned topics "more similar across repeated fits than they were to the true generating topics" on synthetic corpora [mac3-memb-magsarjav-lda-recovery]{3011}, and reordering the training data left 25 of 40 topics unstable in one reported pair of runs [mac3-memb-agrawal-lda-order]{3010}. {inferred: for a unit definition drawn from results or lists, a difference in win rate between two such units would need its own validity check and a repeat-fit stability check; the sources establish this for continuous features and for text, not for win rates.}

### 4. How fine a unit should be: results differ with data density, and no test runs forward in time

Level: demonstrated for merged strengths within a period (two groups of authors, each testing its own method), for counter categories and for no grouping; documented only for function grouping; disputed for lineage.

Two kinds of regrouping appear, answering different questions.

- Merging strengths. Ordered blocks of players with one shared strength beat a per-player model with a prior on each strength, on leave-one-out predictive density, in every one of 23 tennis seasons with 105 players each (gain 11.17 to 35.49, median 22.52) [mac3-grain-santi-btsbm]{3101}. A fusion penalty lowered held-out negative log-likelihood from 139.90 for unpenalised maximum likelihood to 119.10 and 117.20 on one American football season of 32 teams and 256 matches split at random [mac3-grain-masarotto-ranklasso]{3102}. In both, the held-out matches are from the same period as the training matches.
- Merging response profiles. On 91 decks with about 10.2 million matches, a table of counter categories reached accuracy 81.3, 85.2, 91.3 and 94.8 at sizes 3, 9, 27 and 81 against 95.4 for the direct pairwise value; the target there is the dataset's own average pairwise value [mac2-unit-lin-counter-tables]{2010}.

Stated failure cases. A related ordered-block network model lost to unconstrained blocks where cycles were built into simulated data and was best on four of six small real networks [mac3-grain-santi-tsbm]{3105}; the block paired-comparison model assumes stochastic transitivity [mac3-grain-santi-btsbm]{3101}. A refit within fused groups scored 135.20 and 131.60, close to the unpenalised 139.90, and "the percentage of matches which are predicted better than coin tossing is about 60% for all methods" [mac3-grain-masarotto-ranklasso]{3102}. {inferred: from rows of that paper's accuracy table, for example 63.9 for the counter table against 65.5 for the strength alone on one synthetic game: counter categories added nothing where a scalar strength already fitted} [mac2-unit-lin-counter-tables]{2010}.

No grouping. Outcomes were modelled from the component list on bot play: 299,680 games among 400 decks made by "randomly mutating a set of 13 deck archetypes", best error 5.5734 against 8.8645 for a baseline network; the paper has no grouped comparator, and a representation built from game logs scored worst of four with one model (9.274 against 5.812) [mac3-grain-janusz-aaia18]{3110}.

Redrawing units in general. One chapter reports a correlation of 0.3247 at census-tract level and 0.2800 at block-group level for the same two variables, says "we cannot predict the direction of changes", that "currently, no general solutions exist", and that "the range of possible results should be reported whenever possible" over several partitions [mac3-grain-wong-maup]{3107}.

Function and lineage. No test of function grouping or lineage against later game results was found in the sections read [mac3-grain-heo-clashroyale]{3111} [mac3-grain-youngblood-dyncomm]{3112} {confidence: abstract and introduction}. For artifacts, one source argues that blending between lineages distorts reconstructed trees [msa-gappilot-gabora-cultural-lineage]{715}.

No source read compares a fixed expert grouping with a results-based grouping on a later period (`specialists/unit-basis-and-grain.md`, disconfirming analysis).

### 5. Declared changes: size, scope and timing

Level: documented practice; demonstrated qualifications, all in games other than card-game tournaments.

Documented practice segments by declared change {confidence: search-summary} [msa-practice-riot-balance-framework]{106} [msa-practice-seemeta-tft]{113}.

- Size. A severity index (a survey-weighted count of patch-note changes) fitted behaviour change over 11 patches with p from 0.083 to 0.393 across two measures each taken before and after the patch [mac3-bound-zhang-keegan-psi]{3209}. For four single bans, deleting the banned strategy from the previous ranking reproduced the next period's top 40 with overlap 0.925 to 0.975 {inferred: an aggregate the boundaries brief computes from that paper's table}; its authors write that the bans "caused small shifts in the meta" [mac3-bound-saravanan-ban-meta]{3213}.
- Scope. "changes to champions have an impact on all champions selected by the team, and not just the ones that were changed" [mac3-bound-he-patch-hte]{3210}.
- Timing. By one study's fit on win rates after each patch, changes concentrate on elements whose win rate is far from 50% [mac3-bound-kica-lol-patches]{3211}.

One study found one of six patches separable by clustering sets of banned elements, the one that reworked a whole class, at about 10,000 games per patch, with no false-alarm or delay figures [mac3-bound-peabody-meta-shift]{3212}.

### 6. Detected boundaries: reliability is measured only far from this setting

Level: demonstrated in simulation; one independent simulation in the same design family; one independent benchmark on other data.

- One binary stream. A monitor with an average of 500 observations between false alarms needed on average 98.1 observations to flag a change from 0.4 to 0.5 and 55.6 for 0.1 to 0.2 when the change came after 300 observations; when it came after 50, it needed 238.8 and 163.2 [mac3-bound-ross-bernoulli-cpm]{3203}.
- All units at once. A paired-comparison change-point method found the right number of changes in 100 of 100 simulated trials on complete comparison graphs with 10 to 100 items and 500 to 2,000 comparisons per segment, where a comparator found it in 40, 79 and 57 of 100 in three settings [mac3-bound-li-bt-cpd]{3201}. At 400 to 650 comparisons per segment, another group's simulation found the right count in 96% to 100% of replications with its own method and in 69% to 93% with the first method [mac3-bound-han-pscare]{3202}. {inferred: from the model statement, these models let every item's strength change at a shared date and carry no boundary per item; the record was read for model set-up and application, without theory} [mac3-drift-li-abrupt-btl]{3309}.
- Annotated series. On a benchmark of annotated series (37 real; 42 with quality-control series, mean length 327.7), no detector was significantly better at default settings than a method that never reports a change; this did not hold with settings tuned per series against the annotations [mac3-bound-vdburg-cpd]{3205}.
- Per unit against global. For many independent binary series of which few change, per-series exact tests with false-discovery control were "significantly more powerful" than a global test [mac3-bound-de-exact-cpd]{3204}.

No source read gives false-alarm or delay figures at about 80 units with most pairings unobserved, and none compares declared-only, detected-only and combined boundaries on estimation error (`specialists/boundaries.md`, section 10).

### 7. Time-varying strength and windows: what the comparisons were against

Level: demonstrated by proposers on sports and chess data, with one independent comparison of another group's kernel estimator on basketball [mac3-bound-tian-spectral-dbt]{3207}; window evidence demonstrated in forecasting, with one independent simulation [mac3-drift-hannikainen-window-recent-break]{3302}.

The baselines in the paired-comparison sources are a constant model over all history [mac3-drift-maystre-flexible-dynamics]{3305}, a static model refitted on all matches so far [mac3-drift-cattelan-dynamic-bt]{3306}, per-period fits [mac3-drift-bong-bttv]{3307} [mac3-drift-bong-nonparam-dbt]{3308}, and rating systems [mac3-drift-maystre-flexible-dynamics]{3305}. No source read uses a fixed-length window or a hard cut at a known date as the comparator (`specialists/borrowing-and-drift.md`, section 2).

- A Gaussian-process model against its constant version, chronological split, log loss: 0.552 against 0.581 (tennis), 0.630 against 0.692 (basketball), 0.926 against 0.929 (football), 1.026 against 1.030 (a chess subset) [mac3-drift-maystre-flexible-dynamics]{3305}. Gaps: 0.003 to 0.062.
- An exponentially weighted model against a static one within one basketball season, 638 matches predicted: Brier score 0.421 against 0.409, the static model better. Within one football season, 198 matches predicted: rank probability score 0.451 against 0.450 [mac3-drift-cattelan-dynamic-bt]{3306}.
- Kernel-smoothed strengths against static estimates on three basketball seasons: accuracy 0.6173 to 0.6382 across the four bandwidths reported, against 0.5927 and 0.5946 for two static estimates, with Elo at 0.6355 [mac3-bound-tian-spectral-dbt]{3207}.
- Simulation with one comparison per pair per time point: rank error 5.48 against 10.70 while leave-one-out win or loss error was 0.49 for every method [mac3-drift-bong-nonparam-dbt]{3308}.

Windows, from forecasting with breaks. In one simulated regression design (break dates at 25%, 50% or 75% of the sample; break date unknown to the method), cross-validated, weighted-average and pooled windows scored about 0.74 relative to the full sample when an autoregressive root fell, 1.014 to 1.032 when nothing broke, and 1.020 to 1.034 when only the error scale rose [mac3-drift-pesaran-timmermann-window]{3301}. In the same paper, "an approach that pre-tests for a break and only uses post-break data generally performs well as does the cross-validation and pooling approaches that treat the size of the break as unknown", and with two breaks in the marginal coefficient the post-break window was best, while in four other two-break experiments a cross-validated or pooled window was best at sample size 100 [mac3-bound-pesaran-window]{3206}. With a single recent break, the expanding window was best in 52 of 108 combinations and rolling windows never best, a conclusion its author limits to macroeconomic series [mac3-drift-hannikainen-window-recent-break]{3302}.

### 8. Borrowing across a boundary

Level: independently measured in one clinical-trial simulation; nothing on tournament data.

In that simulation (three historical trials, 150 per arm, authors independent of the methods), a power prior with fixed weight 0.5 had type I error 0.156 and 0.428 at moderate and large between-trial heterogeneity against 0.040 and 0.048 with no borrowing. A prior that estimates heterogeneity had 0.040 and 0.048, with power 0.714 and 0.682 against 0.668 and 0.670. A modified power prior reached 0.076 and 0.102. Under an unadjusted steady trend, every borrowing method except test-then-pool gave a biased estimate and "none of the methods showed adaptive borrowing" [mac3-drift-vanrosmalen-historical-data]{3314}. Tuning of a robust mixture prior "strongly impact[s] the operating characteristics" [mac3-drift-weru-robust-mixture-tuning]{3311}, and a gate deciding whether to borrow at all was proposed because adaptive weights "can still lead to overly aggressive borrowing under prior-data conflict" [mac3-drift-zhou-wow-gating]{3312}.

Transfer scoped to what a change touched, reweighting under covariate shift, weighting several history hypotheses and borrowing spread but not level have no application to tournament data in anything read (`specialists/borrowing-and-drift.md`, section 5). {inferred: whether the fixed-discount result bears on a baseline that borrows through a prior depends on whether that prior's strength is fixed or responds to disagreement between old and new evidence; that is a property of the baseline, which no source describes.}

### 9. Units and history interact

Level: demonstrated in one working paper on non-game data.

Forecasting from components had lower error when components shifted, 1.65% against 2.16% for the aggregate with an intercept correction (2.56% without), and the paper states that "Aggregate models are much more parsimonious and produce better forecasts during periods without breaks" [mac3-grain-larson-aggregate]{3106}. {inferred: by analogy, the preferred grain of a unit may differ before and after a boundary, so the two choices compared here may not be separable; this is one source in another field and the analogy is this document's.} A second point of contact: changes reach elements they do not name [mac3-bound-he-patch-hte]{3210}, while the paired-comparison change-point model has no device to restrict a change to a subset of items {inferred: from the model statement} [mac3-drift-li-abrupt-btl]{3309}.

### 10. Two directions of one pairing

No source read discusses estimating the two directions of a pairing from different windows. {inferred: from the Bradley-Terry form, a model with one score per unit at each time gives the two directions probabilities that sum to one} [mac3-drift-bong-bttv]{3307}. The nearest thing found is separate smoothing for one team's home and away abilities [mac3-drift-cattelan-dynamic-bt]{3306}, which is memory by role, not by direction.

## Approaches in their own terms

"Evidence read" is the result this comparison leans on for the approach, not a ranking.

| Approach | What it changes | Evidence read | Level | Where tested | Stated limit |
|---|---|---|---|---|---|
| Expert signature labels (baseline) | nothing | used as the reference others validate against {confidence: search-summary} [msa-units-pfr974-lda]{501} | documented | game lists | no measure of estimate effect |
| Probabilistic membership carried into the estimate | assignment rule | one-step 0.1% and adjusted three-step 3.5% bias where modal assignment had 22.5% [mac3-memb-hammerton-latent-class]{3006} | independently measured | simulation, n = 5,000 | not at small counts |
| Audit sample with correction | adds a second label | valid without an accurate surrogate if the audit probability is known [mac3-memb-egami-dsl]{3001} | demonstrated | text classification | outcome labels only |
| Consensus of several labellers | label source | in a model of experts and random labellers, majority vote is consistent only if more than half are expert; reliability weighting inferior under one misspecification [mac3-memb-gao-zhou-dawid-skene]{3008} | designed (theory) | none | no strategy data |
| Results-merged strength blocks | number of units | held-out gain in 23 of 23 seasons [mac3-grain-santi-btsbm]{3101} | demonstrated | sports, within period | assumes transitivity; a related network model failed under cycles [mac3-grain-santi-tsbm]{3105} |
| Counter categories | pairing structure | accuracy rises with table size [mac2-unit-lin-counter-tables]{2010} | demonstrated | dense game data | target is an in-sample average |
| No grouping | unit removed | component vectors predict unseen lists [mac3-grain-janusz-aaia18]{3110} | demonstrated | bot play | no grouped comparator |
| Declared cut (baseline) | nothing | behaviour shifts at declared patches [mac3-bound-zhang-keegan-psi]{3209} | documented; demonstrated for behaviour | other games | size, scope and timing qualified (finding 5) |
| Detected boundary | boundary source | simulated recovery [mac3-bound-li-bt-cpd]{3201} | demonstrated | simulation | 69% to 93% in an independent simulation in the same design family [mac3-bound-han-pscare]{3202}; not significantly better than no change at default settings on annotated series [mac3-bound-vdburg-cpd]{3205} |
| Time-varying strength | cut removed | gains over a constant model [mac3-drift-maystre-flexible-dynamics]{3305} | demonstrated | sports, chess | no hard-cut or window comparator |
| Heterogeneity-estimating borrowing | prior strength | type I error near no-borrowing under heterogeneity, where a modified power prior reached 0.076 and 0.102 [mac3-drift-vanrosmalen-historical-data]{3314} | independently measured | trial simulation | no adaptation to a trend; other adaptive weights can over-borrow [mac3-drift-weru-robust-mixture-tuning]{3311} [mac3-drift-zhou-wow-gating]{3312} |
| Window pooling | boundary date not needed | about 0.74 relative error after one kind of break [mac3-drift-pesaran-timmermann-window]{3301} | demonstrated; an independent study found the expanding window most often best after a recent break [mac3-drift-hannikainen-window-recent-break]{3302} | forecasting | 1.4% to 3.2% worse when nothing broke; post-break-only also "generally performs well" [mac3-bound-pesaran-window]{3206} |

## Contradictions

Positions side by side with the relationship named; none is resolved here.

1. **Time-varying against static strength** (`tension`). A Gaussian-process model beats its constant version on four datasets, by 0.003 to 0.062 log loss [mac3-drift-maystre-flexible-dynamics]{3305}; kernel smoothing beats static estimates on three basketball seasons [mac3-bound-tian-spectral-dbt]{3207}; within one season a static model had the better Brier score [mac3-drift-cattelan-dynamic-bt]{3306}. Spans (up to 110 years against one season), baselines and scores differ.
2. **Whether detectors work** (`incommensurable` between simulation and benchmark; `qualifies` within simulation). Recovery in 100 of 100 simulated trials from the model class [mac3-bound-li-bt-cpd]{3201}; the same method at 69% to 93% in another group's simulation at smaller segments [mac3-bound-han-pscare]{3202}; no detector significantly better than reporting no change at default settings on annotated series [mac3-bound-vdburg-cpd]{3205}.
3. **Coarser against finer units** (`tension`). Merged strengths predict held-out pairs better than per-unit strengths in sports seasons [mac3-grain-santi-btsbm]{3101} [mac3-grain-masarotto-ranklasso]{3102}; more categories keep improving accuracy toward the full pairwise table on dense game data [mac2-unit-lin-counter-tables]{2010}. Baselines and scores differ (a prior-regularised model, unpenalised maximum likelihood, classification against in-sample averages). The grain brief infers data density as the divergence; no source tests it.
4. **How a declared change relates to outcomes** (`qualifies`; the positions differ in the quantity studied). One study treats patches as the units around which behaviour change is measured, while noting that many simultaneous changes make "precise causal identification difficult" [mac3-bound-zhang-keegan-psi]{3209}; another reads patches as aimed at elements far from 50% [mac3-bound-kica-lol-patches]{3211}; a third states that as-if-random assignment cannot be guaranteed [mac3-bound-he-patch-hte]{3210}. The first studies pick behaviour, the others win rates.
5. **Correcting for label error** (`incommensurable`). Multiple imputation of the label was consistent but inefficient for a misclassified independent variable and inconsistent in one logistic-outcome simulation [mac3-memb-teblunthuis-misclass]{3002}; it had mean squared error similar to maximum likelihood in four of five settings of an internal-validation design with a continuous exposure [mac3-memb-messer-natarajan-mi]{3005}. Separately (`contested`): a source-reliability model beat voting on a malware benchmark {confidence: search-summary} [msa-units-claravy]{505}; theory favours the vote under one misspecification [mac3-memb-gao-zhou-dawid-skene]{3008}.
6. **How much pre-break history to keep** (`qualifies`). Pooling windows is preferred for small breaks whose date is poorly located, and post-break-only "generally performs well" [mac3-drift-pesaran-timmermann-window]{3301} [mac3-bound-pesaran-window]{3206}; after a recent break the expanding window is most often best (52 of 108 combinations) and rolling windows never [mac3-drift-hannikainen-window-recent-break]{3302}. The break sits 25% to 75% into the sample in the first design and at the forecast origin in the second.
7. **Whether adaptive borrowing is enough** (`tension`). Heterogeneity-estimating priors held type I error at 0.030 to 0.048 in the three scenarios recorded (no trend; moderate and large heterogeneity) and were biased under an unadjusted trend [mac3-drift-vanrosmalen-historical-data]{3314}; adaptive weights can still over-borrow, and a mixture prior's losses can be unbounded for some tunings [mac3-drift-zhou-wow-gating]{3312} [mac3-drift-weru-robust-mixture-tuning]{3311}. 
8. **Within one source** (`tension`). The severity paper's abstract says severity "is correlated with the magnitude of behavioral changes" while its fits have p from 0.083 to 0.393, and it gives two different match totals [mac3-bound-zhang-keegan-psi]{3209}.
9. **Lineage for artifacts** (`qualifies`, by domain). Blending distorts trees [msa-gappilot-gabora-cultural-lineage]{715}; topologies are accurate at realistic borrowing in simulated language data {confidence: search-summary} [msa-gappilot-greenhill-horizontal]{716}; one introduction attributes the difference to domain, with horizontal transmission lower in language than in material culture [mac3-grain-youngblood-dyncomm]{3112} {confidence: abstract and introduction}.

## Disconfirming analysis

For each cross-facet finding, the counter-case looked for and what was found.

- Finding 1 (decision-level quantity unmeasured): the nearest things found are a decision loss on a proxy task in an unrelated field (0.701 against 0.723) [mac3-grain-poli-origami]{3108} and overlap of top-40 sets after bans [mac3-bound-saravanan-ban-meta]{3213}; neither measures a chosen strategy under a change of labels, grouping or history rule.
- Finding 2 (label error matters): counter-cases exist and are cited there; the supported form is conditional. No study was found at hundreds to low thousands of observations over about 80 classes.
- Finding 3 (data-drawn groups carry selection error): the corrected test "may lead to lower power" [mac3-memb-gao-selective-clustering]{3007}; no case was found where data-drawn groups on game lists were shown valid against outcomes; one deck clustering reported repeat-run stability (ARI 0.88, NMI 0.95) [mac3-grain-heo-clashroyale]{3111}, and one topic model matched 36 of 44 checked topics to an external archetype list {confidence: search-summary} [msa-units-pfr974-lda]{501}.
- Finding 4 (regrouping helps): helps within a period, in sports, against per-unit strengths; no forward test; one forecasting study found the gain of a clustering-built hierarchy came "from the structure of the hierarchy", not from similarity [msa-gap2-zhang-hierarchy-clustering]{908}.
- Finding 5 (declared cuts qualified): one of six patches did separate from all earlier ones [mac3-bound-peabody-meta-shift]{3212}, and behaviour shifted around declared patches, with an "immediate drop" in similarity at four of eleven [mac3-bound-zhang-keegan-psi]{3209}. The finding qualifies the cut; it does not show the cut is wrong.
- Finding 6 (detection reliability): the figures are for single streams and global models; a detector tuned for this setting was not found, so unreliability here is unmeasured, not shown. With settings tuned per series against the annotations, which the authors call not necessarily a realistic measure, detectors did beat reporting no change [mac3-bound-vdburg-cpd]{3205}.
- Finding 7 (time-varying strength unproven against a cut): no report was found of a time-varying model beaten by a hard cut or fixed window either. In forecasting, the analogue of the cut (post-break data only) "generally performs well" [mac3-bound-pesaran-window]{3206}.
- Finding 8 (fixed discount fails): one simulation, clinical trials, three historical studies; the gains of the heterogeneity-estimating prior were described by its authors as "useful, they are not spectacular" [mac3-drift-vanrosmalen-historical-data]{3314}.
- Finding 9 (units and history interact): one working paper; no counter-case was searched for beyond it.
- Finding 10 (two directions): an absence; nothing found for or against.

## Decision relevance

Non-recommending. For each option: what the evidence read shows, what would have to hold for it to be warranted, and which measurement below would settle it.

### Units and labelling

**Retain hard expert-anchored labels.** Evidence: not shown to be dominated; no source tests them against an alternative on later results. Would need: label disagreement small, unrelated to results, and small relative to sampling error per estimate (finding 2); and the range of estimates across plausible groupings small relative to the gaps that drive the choice [mac3-grain-wong-maup]{3107}. Settled by measurements 1 to 3.

**Add a sensitivity check.** Evidence: outside sizes range from no significant difference to a reversed sign (finding 2). Warranted if an audit shows non-trivial disagreement, concentrated where units differ in results, or related to results. Needs no second labeller if a plausible confusion table is assumed. Settled by measurements 1 and 2.

**Correct for label error, or carry membership as a probability.** Evidence: in simulation at n = 5,000 and poor class separation, a one-step joint model and a bias-adjusted three-step method had 0.1% and 3.5% bias where modal assignment had 22.5%, while random draws of the class that do not condition on the analysis variables had 29.9% [mac3-memb-hammerton-latent-class]{3006}; not measured at small counts. Would need an audit sample with known sampling probability [mac3-memb-egami-dsl]{3001} or structural assumptions [mac3-memb-hahn-xia-mixture]{3004}, and label error large relative to sampling error. Settled by measurements 1 and 2.

**Redraw units from results (merged strength blocks; counter categories).** Evidence: gains within a period in sports; for counter categories on dense data only (finding 4). Would need near-transitive strengths for ordered blocks, residual pairing structure stable across periods for counter categories, and stability across refits (finding 3). Settled by measurement 3.

**Remove the unit (model outcomes from components).** Evidence: bot play with dense data and no grouped comparator. Would need lower held-out loss at the owner's counts. Settled by measurement 3.

**Function, lineage or decision-relative units.** A decision-relative unit splits lists only where the split would change the decision. Evidence: none against later game results; lineage disputed for artifacts. Would need, respectively, function groups that track outcomes, low or modelled borrowing between lineages, and a fixed decision whose loss is stated. Settled by measurement 3 where the grouping can be constructed.

### Admissible history

**Retain hard per-unit cuts at declared and detected boundaries.** Evidence: declared changes coincide with behaviour shifts in other games but are qualified in size, scope and timing (finding 5); per-unit detection has measured delays of tens to hundreds of observations for one stream (finding 6); in forecasting, post-break-only estimation after a pre-test for the break generally performed well, though for small breaks treating the date as unknown was better (finding 7). Would need boundaries large relative to noise, enough post-boundary matches per unit, per-unit detection that works at the unit's counts, and a prior whose behaviour under conflict between old and new evidence is stated (finding 8). Settled by measurements 4 to 6.

**Soften the cut with pooled windows or decay.** Evidence: pooling scored about 0.74 after one kind of break and 1.4% to 3.2% worse where nothing broke, in forecasting. Warranted if boundaries are small or poorly located. Settled by measurements 4 and 5.

**Agreement-weighted borrowing.** Evidence: heterogeneity-estimating borrowing kept error near nominal where a fixed discount did not, in one trial simulation; no method adapted to a trend. Warranted if the baseline's prior is a fixed discount and old and new evidence disagree without a trend. Settled by measurement 4 with the prior's behaviour documented.

**Time-varying strength.** Evidence: gains over a constant model of 0.003 to 0.062 log loss on long histories; none within one season in one study; no comparison with a cut. Warranted if a forward test on the owner's records shows a gain over the hard cut at the owner's counts per period. Settled by measurement 4.

**One shared boundary for all units.** Evidence: simulated recovery at 400 or more comparisons per segment, lower in an independent simulation; per-series tests more powerful when few series change (finding 6). Spillover onto unchanged elements [mac3-bound-he-patch-hte]{3210} and the small reach of single bans [mac3-bound-saravanan-ban-meta]{3213} bear on which case a game's changes resemble without settling it. Settled by measurements 6 and 7.

**Scoped transfer, reweighting, weighted history hypotheses, spread-only borrowing.** Evidence: none on tournament data. Would need, respectively: a rule for which units a change touched; known importance weights with a bounded second moment [mac3-drift-cortes-importance-weights]{3315}; a set of history rules with a record of their later performance; a set of past boundary events from which to estimate spread. Measurement 4 can include weighted history rules; the others have no design here.

### Measurements

All four briefs name measurements on the owner's own records as the next evidence; the membership brief adds that further literature is unlikely to settle the size. {inferred: the list below is the union of the four briefs' designs, reduced to those that report the decision.}

1. Label audit: a second, independent label on a stratified sample; the confusion table; a test of whether disagreement relates to results.
2. Perturb and recompute: redraw labels from the confusion table, or from a plausible one, many times; report the share of calls that change against each estimate's sampling interval.
3. Regrouping forward test: hold the estimator fixed; fit under each candidate unit definition up to a date; score the next period; report the rank and top-choice changes and the range across groupings.
4. History-rule forward test: the same, across hard cut, all history, fixed windows, decay, pooled windows and a time-varying model; report by distance from the nearest boundary.
5. Boundary placebo: move each boundary or draw dates at random and recompute; gives the cost of a false cut.
6. Detector reliability at the owner's counts: permute outcomes within periods for false alarms; inject shifts of known size for power and delay; compare with never reporting a change.
7. Scope and severity: for each declared change that names units, compare the change in named and unnamed units; relate share-vector change to strength change.
8. Before any of these, state the difference that would matter and the number of later matches needed to detect it. The log-loss gaps above were 0.003 to 0.062 on histories of about 19,000 to 620,000 matches [mac3-drift-maystre-flexible-dynamics]{3305}; the within-season comparisons predicted 638 and 198 matches [mac3-drift-cattelan-dynamic-bt]{3306}.

## Questions

1. How often do two independent labellers, or the label rule and a second rule, disagree on a list, and between which units?
2. Is label disagreement related to results?
3. Does either published call change under plausible relabelling, by more than its stated uncertainty?
4. Does a results-based or finer grouping predict the next period better than the expert grouping at these counts?
5. Are data-drawn units stable across refits and input order?
6. How large is the change in strengths across a declared boundary, for named and unnamed units?
7. What are the false-alarm rate and delay of per-unit detection at the counts available?
8. Does a hard cut beat all history, a decay window and a time-varying model on the next period, and by how much near and far from a boundary?
9. Does the prior that carries pre-boundary evidence respond to disagreement with post-boundary evidence?
10. Do the two directions of a pairing ever draw on different windows, and what does that cost?
11. What happens to lists that fit no unit, and does a residual group distort the units it borders? No source read measures this.

## Vocabulary

- Boundary, break, change point, drift, regime, patch, ban: one idea across econometrics, statistics, stream learning and games (`specialists/boundaries.md`, section 8).
- Borrowing, discounting, pooling, commensurability (trials); window, forgetting factor (forecasting, streams); rating deviation, volatility (ratings) (`specialists/borrowing-and-drift.md`, section 7).
- Misclassification, surrogate label, generated regressor, modal assignment, entropy as class separation (`specialists/unit-membership.md`, section 9). "Accuracy" and "entropy" are different handles for label error and are not interchangeable.
- Rank-cluster, block, fusion; counter category; zoning and scale effects; abstraction (`specialists/unit-basis-and-grain.md`).
- "Oracle" means the setting tuned per series in one benchmark and knowledge of the true change times in another paper [mac3-bound-vdburg-cpd]{3205} [mac3-bound-tahmasbi-driftsurf]{3215}. "Window" means the estimation sample in the break literature and the compared segments of a detector in stream learning.

## Categories reported as possibly absent from the map

Reported by the specialists; not checked against the whole map here. Units: correction of downstream estimates for label error; audit-sample and prediction-powered designs; inference after clustering; joint estimation of membership and outcome; repeat-fit reproducibility of data-drawn groups; results-based merging of strengths; item-covariate paired-comparison models; reporting a range over several groupings; the grain brief also reads the map's "not found" for grouping by response profile as out of date given counter categories. History: paired-comparison change-point models with a shared boundary; detecting or sizing a change from the share vector; severity indices; spillover of a change beyond named elements; resetting only when a new model overtakes the old; a gate that decides whether to borrow before a weight decides how much; retrospective smoothing against online filtering; memory that differs by a unit's role.

## Limits

- No source uses card-game tournament pair data for any comparison in this document. Sizes come from sports, chess, other games, text classification, epidemiology, clinical trials and macroeconomic forecasting.
- Reading depth is as listed above; several numeric tables were not transcribed.
- The time-varying strength evidence comes from one methods tradition, and the borrowing evidence from one independent simulation.
- Three sources could not be fetched and are not cited: a paper on change detection in multinomial data, and the full texts of two papers whose existing records are at search-summary depth. Those two records, on commensurate priors and on stochastic-variance paired comparison [msa-temporal-hobbs-commensurate]{404} [msa-temporal-glickman-dynamic-pc]{403} {confidence: search-summary}, carry no finding here.
- Embedding-based grouping and concept-first definition received no new source.
- All specialists and this synthesis were written by one model family.
- The measurement designs are designs. None was run.

## Revisit if

- A source is found that measures pairing estimates, rankings or choices under label perturbation, regrouping, or a history rule on competitive game data.
- A time-varying paired-comparison model is compared with a hard cut or a fixed window.
- The owner's audit or forward tests are run.
- The blocked sources become readable.

## Revisions

- Correction 1, 2026-12-22, after the first adversarial read (13 material, 27 minor) and the first isolated evaluation (5 material, 7 minor). All items applied. Two quotations not present in their records were replaced with what the records carry; unit counts, a break location, a span and a scenario count not in the records were corrected; qualifiers restored on the detector benchmark, the prediction-powered example and one quotation; an independent rerun of a detection method and the post-break result of the window paper were added; evidence levels were applied to each finding and the table; reduced-depth records are listed and marked; contradictions carry a relationship type; each alternative has its own conditions and settling measurement; claims about sources cite records, not briefs. The specialist briefs were not corrected at that point (superseded by correction 2) and are superseded by this document on: the two replaced quotations, the unit counts in the aggregation example, "all six scenarios", the 72-year span as the longest, and "usually best" for the expanding window.
- Correction 2, 2026-12-22, after the second adversarial read (5 material, 14 minor; 38 of 40 earlier items resolved, 2 partly) and the second isolated evaluation (2 material, 4 minor). All items applied: evidence levels for merged strengths and window pooling lowered to demonstrated, and one independent comparison of a kernel estimator noted; an unsupported sentence removed from contradiction 7; the membership evidence now names which methods had low bias and which did not; a relative-error range corrected (1.014 to 1.032 with no break); a game-domain stability result and a topic-match result added to the disconfirming analysis; the modified power prior no longer described as estimating its weight; depth lists completed; contradictions 4 and 9 retyped. The three specialist briefs holding superseded statements now carry a dated correction note and corrected passages.
- Correction 3, 2026-12-22, after the third adversarial read (approved; 0 material, 9 minor) and the third isolated evaluation (approved; 3 minor). All minor items applied here and in the briefs: the window result names all three window methods; a sample-size condition restored; the ambiguity note and the depth heading made exact. Not re-read by a fresh reader.
