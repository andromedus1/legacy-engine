---
description: "Comparison of outside approaches for estimating strategy-against-strategy strength from sparse public tournament results: one estimate per pair, one strength per unit, structured pair models, joint player-and-strategy effects, bounds, or no pair layer; and how priors, unobserved pairs and intervals are handled. Read when weighing a change to a pairwise estimator, or when designing the measurements that would settle it."
type: brief
kind: research
content_type: campaign-parent
slug: metagame-advice-comparison-t2
research_method: /research-orchestrator
provenance: agent-synthesis
verification_status: attested
confidence: speculative
status: draft
updated: 2026-12-21
temporal_contract: re-engage-on-trigger
summary: |
  A non-recommending synthesis of four specialist briefs on how pairwise strength is estimated
  from sparse results: per-pair estimates with shrinkage, one strength per unit, structured pair
  models, joint player-and-strategy effects, bounds, and no pair layer, with the handling of
  priors, unobserved pairs and intervals. It reports evidence by level, the conditions under
  which adopting or retaining each would be warranted, and measurements a data owner could run.
  Of 64 source records written for this comparison, 56 were read from the source's extracted
  text and 8 at abstract, search-result or tool-extract depth; those cited here are marked.
key_findings:
  - "No source read compares per-pair shrinkage toward a unit-level value with a strength-difference model or an opponent-blind rate on later matches at a few matches per pair. The nearest test shrinks each pair toward one half with ten pseudo-games, and it was behind scalar ratings on game sets with tens to hundreds of games per player."
  - "Where a per-pair rate or a richer pair model was tested against one strength per unit on later matches, the simpler model was ahead on log loss or level on accuracy where games per unit were few, with small log-likelihood gains for added structure in some. StarCraft II is contested: two papers whose records may overlap find a structured model about five accuracy points ahead, and a third finds a scalar rating ahead on log loss. Pair structure was recovered on dense deck and civilisation data, where the label was the data's own pair rate."
  - "With matches taken in random order, an opponent-blind overall rate was within 0.3 to 1.3 accuracy points of three rating systems in one professional esports study; under that study's best match order the gap was 1.7 to 2.2 points to the leading team rating and 2.5 to 3.1 to a per-player rating. It was level with a linear strength model on two strategy data sets. Most sources do not include it as a baseline."
  - "Composed across briefs: the recovery and identification guarantees read for one strength per unit (a fixed or random comparison graph), low-rank completion and identified sets assume an observation pattern fixed in advance or independent of realised results; worst-case and trimming bounds need no such assumption, at the cost of width. Record-based pairing and elimination cuts break that assumption, and one simulation study finds one-strength estimates pushed to the extremes under results-dependent pairing. No source measures the effect on real tournament pair estimates."
  - "No source applies a joint player-and-strategy model or a selection correction to card-game tournament pair data. Where player terms were tested on game data they added about three accuracy points in one game and about half a point in another."
  - "Composed across briefs: no approach in any facet arrives with an interval for a pair probability whose coverage was checked on later results. Plug-in shrinkage intervals can under-cover in normal-model studies, by an amount that depends on how the prior variance is estimated; no binomial empirical-Bayes or tournament version was found, and average coverage does not protect a selected or outlying pair."
  - "No source compares treatments of an unobserved pair against later results. Plug-in minima and maxima over noisy cells are biased, shrunk estimates are under-dispersed as a set, and no source analyses a minimum over a table whose empty cells take a prior value."
related:
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md, relationship: extends}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/parent.md, relationship: extends}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t2/specialists/unit-strength.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t2/specialists/pair-structure.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t2/specialists/pilot-and-selection.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t2/specialists/cell-priors-and-intervals.md, relationship: depends-on}
---

# Comparison: estimating pairwise strength from sparse public results

This synthesis joins four specialist briefs. It ranks no approach and recommends nothing. Each
approach's fuller native description, scenario traces and evidence table are in the brief named
for it under `specialists/`; this document carries the cross-facet joins, the contradictions and
the decision-relevance statements.

**The setting compared.** A table of strategy-against-strategy results is built from public
tournament records. Most pairs have no matches, most observed pairs have a few, the people
playing each strategy differ, and which matches exist depends partly on earlier results. One
choice is compared: whether pair strength is estimated pair by pair with shrinkage, through a
structure shared across pairs, or not at pair level at all; with it, how priors, unobserved
pairs and intervals are treated.

**Evidence levels.** Designed or advocated (described by its proposers); documented (a worked
or operated example); demonstrated (applied to data with the proposers' own check);
independently measured (evaluated by others against a known or later truth). A documentation
gap is unknown, not absence. An application in another field is not evidence that an approach
works on tournament data.

**Depth of reading.** 64 source records were written for this comparison; 56 were read from
the source's extracted text, in whole or in the sections each record names, and 8 as an
abstract, search-result text or a tool-made extract. Four of the 8 are cited here and
each such claim carries `{confidence: search-summary}`; one carried record at that depth is
also cited and marked. Records carried from the domain map
and the first comparison are cited only for specifics they already hold. Five papers were read by
more than one specialist (one of them by three); where several records carry a specific, one
handle is cited.

**Which sense of sparse the setting has.** Sources use "sparse" in three senses that do not
convert (contradiction 2). {inferred: assuming a strategy table has tens
of units with tens to hundreds of matches each, which the setting does not state; the two dense
strategy sets read have 45 and 91 units [mac2-unit-lin-counter-tables]{2010}. Then
in games per unit it resembles the sparser game sets of the rating study (39 to 201 games per
player [mac2-unit-tang-elo-misspec]{2003}) for its better-observed units and is thinner for the
rest. In share of pairs observed it is likely denser than the 1.9% and 6.4% of the low-rank
study [mac2-pair-lee-chen-skewsym]{2106}, though most pairs are still unobserved. In matches per observed pair it is thin. Results
that tighten as the number of units grows say little at tens of units.} Below, "sparse" is
qualified by the sense a source uses.

**Markers.** A claim without a marker is carried by the cited source record. `{inferred: ...}`
marks composition across records or arithmetic on reported numbers; it is this document's
reasoning, not a source's statement.

## Cross-facet findings

**1. The comparison the decision needs was not found.** No source read scores per-pair
shrinkage toward a unit-level value against a strength-difference model, or against an
opponent-blind rate, on later matches at a few matches per pair {inferred: absence across the
records of three facets}. The nearest published checks are: a running pair rate shrunk toward one
half with ten pseudo-games, (5 + wins) / (10 + games), against scalar ratings on game sets
[mac2-unit-tang-elo-misspec]{2003}; a head-to-head graph signal
combined with a rating in tennis [mac2-unit-clegg-tennis-gnn]{2006}; a last-meetings feature
added to team identity in football [mac2-unit-kiraly-bt-elo]{2009}; and an add-one-smoothed proportion,
apparently per pair, used as the "naive" baseline of one structured-model paper
[mac2-pair-chen-joachims-bladechest]{2102}. {inferred: per-pair shrinkage toward a neutral
value has therefore been tested against one strength per unit; shrinkage toward a unit-level
value has not.}

**2. On later matches, simpler models were ahead or level where games per unit were few;
StarCraft II is contested.**

- Scalar ratings against richer models. On next-game log loss, Elo was ahead of a
  four-dimensional Elo and of the shrunk pair rate on tennis (0.6242, 0.6365, 0.6820) and
  StarCraft (0.5713, 0.5832, 0.6753), and slightly behind both on a Hearthstone set of 27
  players with thousands of games each (0.6898, 0.6847, 0.6853)
  [mac2-unit-tang-elo-misspec]{2003}. The same paper rejects the one-strength model by a
  likelihood-ratio test on all eight sets, so a rejected model still predicted best where games
  per player were few [mac2-unit-tang-elo-misspec]{2003}.
- Structured pair models against one strength. Two papers report about five points of test
  accuracy for a structured model over Bradley-Terry on StarCraft II
  [mac2-pair-chen-joachims-bladechest]{2102} [mac2-pair-lee-chen-skewsym]{2106}, against the
  rating study's StarCraft result above (contradiction 1). Neither
  finds an accuracy gain on tennis: one reports a small log-likelihood gain with "no boost in
  terms of test accuracy" there, and a "limited but significant boost" in log-likelihood with
  "little improvement in test accuracy" on Dota 2 [mac2-pair-chen-joachims-bladechest]{2102}; the other has Bradley-Terry
  marginally ahead on tennis [mac2-pair-lee-chen-skewsym]{2106} (contradiction 18). Extra latent
  factors did not help on Premier League football [mac2-unit-kiraly-bt-elo]{2009}.
- Dense strategy data. On Hearthstone decks and Age of Empires II civilisations with millions
  of matches, a neural pair-rate predictor and a counter-table model scored 95.4% and 94.8% on
  Hearthstone and 75.7% and 75.4% on Age of Empires II, against 81.2% and 64.5% for the same
  paper's neural rating alone [mac2-unit-lin-counter-tables]{2010}. The label is "calculated based on the average pairwise
  win value in the dataset", so the task is recovery of observed pair structure, not forecasting
  later matches [mac2-pair-lin-counter-tables]{2104}. In the same paper's sparse game
  the methods sit between 50.9% and 53.6% on test, with a linear strength model highest, which
  the authors call "clear overfitting"
  [mac2-pair-lin-counter-tables]{2104}.
- Small gains from pair records elsewhere. In tennis a graph model and a weighted rating had
  equal Brier scores alone (0.214) and combined to 0.2113 against 0.2130 for the recalibrated
  rating, while a head-to-head leader indicator added nothing where it disagreed with the
  rating [mac2-unit-clegg-tennis-gnn]{2006}. In football a last-meetings record improved
  log-likelihood from -1.0123 to -0.9969, less than moving-average features (-0.9797)
  [mac2-unit-kiraly-bt-elo]{2009}.

{inferred: composed across the two briefs, the held-out gains of several accuracy points
for pair-specific structure in the sources read are the two StarCraft II results. Elsewhere
the held-out gains are small: about 0.005 of log loss with thousands of games per player,
0.015 of log-likelihood in football, log-likelihood gains of unstated size on Dota 2 and tennis
with little or no accuracy gain, and 0.0017 of Brier score from a combination in tennis; one
tennis result favours Bradley-Terry. The dense deck and civilisation results are recovery of
observed structure, not forecasts of later matches.} An out-of-sample gain for a
pair-clustering model on baseball is reported at abstract depth
[mac2-pair-spearing-baseball]{2117} {confidence: search-summary}. No source tests per-pair
shrinkage toward a unit-level value. One stated mechanism: with few games per player
"regret becomes the dominant factor", favouring "simpler models like Elo, which incur lower
regret despite higher misspecification error" [mac2-unit-tang-elo-misspec]{2003}.

**3. An opponent-blind rate was close to rating systems where it was tested, and is seldom
tested.** "Opponent-blind" here means using no record of the pair. The form tested in the
esports study, (1 + w(A) - w(B))/2, uses both units' overall rates
[mac2-unit-bober-csgo-ratings]{2015}; a predictor from the subject's overall rate alone is a
different object and is not tested in any source read. In that study matches were also taken
in a non-chronological order, so it is weak evidence for forecasting later matches {inferred:
from the study's design}. On professional CS:GO at 500, 1,000 and 2,000 training matches, with matches taken in
random order, accuracy was 58.8, 60.5 and 61.9 for the opponent-blind win rate against 60.1,
61.4 and 62.6 for Glicko-2, with Elo and team TrueSkill between (TrueSkill 0.3 above the win
rate at each size) and a per-player TrueSkill at 59.6, 60.7 and 61.8, below the win rate at the
largest size; under the study's best match order the win rate scored 59.0, 60.7 and 61.3
against 61.2, 62.4 and 63.1 for Glicko-2 and 62.1, 63.2 and 64.1 for a per-player TrueSkill
[mac2-unit-bober-csgo-ratings]{2015}. On strategies, in the
same paper as the dense results of finding 2, an overall win value matched a linear strength
model on Hearthstone (80.9 against 81.1) and Age of Empires II (64.5 against 64.5), and on a
team-composition game scored 79.7 against 53.0 for the linear model and 82.8 for the neural
rating
[mac2-unit-lin-counter-tables]{2010}. In a tennis thesis, row-mean and
column-mean predictors "do not score as bad as expected" and beat one completion method
[mac2-pair-massion-results]{2110}. Under uniform matchmaking the one-strength ranking equals the
ranking by average win rate [mac2-unit-tang-elo-misspec]{2003}; the stated objection to the
overall rate is that it "is biased by the skill of the teams they have played against"
[mac2-unit-bober-csgo-ratings]{2015}. {inferred: most structured-model papers read use Bradley-Terry or a per-pair table as their
baseline; the counter-table paper and the tennis thesis include an overall-value or row-mean
baseline, and neither scores it on later matches.}

**4. The recovery and identification guarantees read assume an observation pattern fixed in
advance or independent of results, and one-strength estimates are sensitive to departures.**

- One strength per unit is identifiable only on a connected comparison graph
  [mac2-unit-shah-minimax-topology]{2005}, and a finite maximum-likelihood estimate needs more:
  a unit with only wins or only losses has none [mac2-unit-fang-bt-survey]{2013}.
- Low-rank recovery theorems assume independent sampling with comparable rates across pairs
  [mac2-pair-lee-chen-skewsym]{2106} [mac2-pair-davenport-onebit]{2105}; for a fixed non-uniform
  pattern "debiasing is essential" and some patterns cannot be recovered from
  [mac2-pair-foucart-weighted-mc]{2112} (introduction only read).
- The identified-set approach lets the graph depend on latent merit, but the graph and the
  number of games per pair "do not depend on the realized values" of outcomes: "Sequential
  elimination tournaments, such as playoff brackets in which later matchups depend on previous
  wins, are therefore not covered by the baseline assumption without an additional model for the
  selection of observed comparisons" [mac2-pilot-crippa-partial-ident]{2204}.
- When the table has a cyclic part, the long-run Elo rating "depends on the selection matrix"
  [mac2-pair-hamilton-elo-intransitivity]{2103}.
- Results-dependent schedules such as Swiss pairing push Bradley-Terry estimates to the
  extremes in simulation, and a bootstrap-based penalty reduces the bias
  [mac2-pilot-hamilton-swiss-bt]{2205}.

Bounds are the exception: worst-case bounds hold "without assumptions about the unobserved
values" [mac1-obs-horowitz-manski-bounds]{1002}, and trimming bounds allow selection related to
outcomes under their own conditions [mac2-pilot-lee-trimming]{2207}; each pays in width. A
separate device, conditional inference on a selected winner, concerns which result is reported,
not which pairs are observed [mac1-choice-akm-winners]{1202}.

{inferred: composed across three briefs, record-based pairing and elimination cuts put
tournament data outside the stated conditions of the low-rank and identified-set approaches.
The one-strength recovery guarantees read are for a fixed comparison graph
[mac2-unit-shah-minimax-topology]{2005} or a random homogeneous one
[mac2-unit-fang-bt-survey]{2013}, so a graph that depends on results is outside their stated
setting; on behaviour under such dependence the evidence is the simulation above, the dependence
of a long-run rating on which pairs play, and inconsistent Elo orderings under arbitrary
matchmaking "even in transitive datasets" [mac2-unit-tang-elo-misspec]{2003}. The per-pair approach makes no such assumption explicit,
and no source read examines whether it is affected. Elimination brackets and record-based pairing with a cut are
different forms of the dependence.} No source measures the effect of results-dependent pairing on
pair estimates from real tournament data; the absence is a gap, not evidence of safety.

**5. No joint player-and-strategy model has been applied to card-game pair data.** The nearest
are a sensitivity bound on a uniform skill bias [mac1-obs-ramos-pokemon-provenance]{1012} and a
forum estimate between two rank groups [mac2-pilot-hs-dr279]{2209} {confidence:
search-summary}. Joint person-and-unit models
are demonstrated on wages and team sports [mac2-pilot-kss-leaveout]{2200}
[mac2-pilot-gramacy-hockey]{2202}. On game records, adding player terms to a champion-only
model raised accuracy from 55.62% to 58.82% in League of Legends and from 59.16% to 59.53% in
Dota 2, and a player-by-champion term added 1.42 points in the first and 0.13 in the second
[mac2-pilot-chen-moba-skill]{2203}. After adjusting for the rating gap, one chess analysis
found a residual first-move effect of about 0.2 percentage points of score (2 points per 1,000
games), reversing the raw preference [mac2-pilot-chessbase-best-by-test]{2208}; the forum
analysis found per-deck changes between two rank groups from +3.55 to -4.64 points, averaging
about 1.75 [mac2-pilot-hs-dr279]{2209} {confidence: search-summary}. These measure different
things and cannot be set on one scale. No source
applies a joint player-and-strategy model to card-game tournament pair tables. {inferred: a
one-strength or structured model fitted on strategies carries the same player mix as a per-pair
table does; none of the strategy-level sources in the other briefs includes a player term, so
the question is open for every option compared here.}

**6. No approach arrives with a checked interval for a pair probability.** The one-strength
papers report covariance matrices or asymptotic intervals for strengths, and none reads a pair
probability off with an interval and checks it on held-out matches
[mac2-unit-ragain-eb-pairwise]{2001} [mac2-unit-fang-bt-survey]{2013}. Glicko reports a rating
with a 95% interval [mac2-unit-glickman-glicko]{2007}; no source read tests its coverage. The
structured pair models give point predictions [mac2-pair-chen-joachims-bladechest]{2102}
[mac2-pair-balduzzi-reeval]{2100}, and the low-rank guarantees are averages over the table, or
under stronger assumptions a bound on the largest entry error, with unstated constants; none is
an interval for one cell [mac2-pair-lee-chen-skewsym]{2106}. The one interval checked on later
results in the sources read is for season counts, not pair probabilities: a hierarchical
model's 80% predictive intervals covered 85.5% of a later season, and 64.4% for a reduced model
[mac2-cell-jensen-baseball-hier]{2312}. For per-cell shrinkage, intervals that
treat an estimated prior as known under-cover in normal-model studies (finding 8), and no
binomial empirical-Bayes or tournament version was found. {inferred: composed across the briefs, whichever
option is used, interval calibration at this sparsity would have to be measured by the data
owner; the literature read supplies no ready answer for any of them.}

**7. The options treat an unobserved pair differently, and no source compares the treatments
on later results.** A
tabular pair method has no prediction for an unseen pair, and one study scores it as wrong
[mac2-unit-lin-counter-tables]{2010}. A practitioner model fills never-played pairs with 50%
"somewhat arbitrarily" [msa-practice-sixprizes-matchup-model]{112} {confidence:
search-summary}; the shrunk pair rate of finding 1 predicts one half for an unseen pair
[mac2-unit-tang-elo-misspec]{2003}. A one-strength model
predicts from the strength difference, with uncertainty that depends on the graph path between
the two units [mac2-unit-ragain-eb-pairwise]{2001}. Latent-vector and low-rank models add a
term learned from each unit's other matches; the theory assumes the table is approximately
low rank and that no entry is extreme (non-"spiky"), so a cell far from the low-rank fit is
outside the first assumption [mac2-pair-davenport-onebit]{2105}. No source
read scores these treatments against later results for pairs unseen at the cut-off.

**8. Intervals from estimated priors can under-cover in the cases studied, and the
empirical-Bayes cases are normal models.**

- Plug-in intervals that ignore estimation of the between-unit variance have coverage error of
  order 1/m; in a 15-area normal simulation at nominal 95% they covered 88.3% to 93.8%
  with the Wang-Fuller estimator of the between-area variance, 88.1% to 93.1% with REML and
  93.7% to 94.8% with the Li-Lahiri estimator; for one high-variance area the three covered
  78.1%, 85.3% and 88.0%, where a parametric bootstrap covered 94.7%; the source says the
  choice of estimator matters
  [mac2-cell-yoshimori-lahiri-ebci]{2304}.
- A parametric interval assuming normal effects can have coverage as low as 74% at nominal 95%
  when effects are not normal [mac2-cell-armstrong-robust-ebci]{2300}.
- Average coverage does not protect particular units. A nominal 95% empirical-Bayes interval
  "may have a frequentist coverage rate that is arbitrarily close to zero" for a group far from
  the others [mac2-cell-hoff-coverage-discussion]{2302}; average coverage "is typically
  inappropriate" when interest is in "the true effect for the largest observed Y_i"
  [mac2-cell-armstrong-robust-ebci]{2300}.
- For a single proportion, the Wald interval is reported to under-cover, more so for small and
  large proportions [mac2-cell-nchs-presentation-standards]{2313}.
- For binomial data with an unrestricted prior, the prior is only partly identified
  [mac2-cell-ignatiadis-wager-ebci]{2301}; risk-based weight estimation "requires n >= 2"
  [mac2-cell-chen-lei-compound-binomials]{2307}.

**9. Summaries over cells have their own errors.** Choosing the top of several unbiased noisy
estimates overstates it, by an amount that grows with the number of alternatives
[mac1-choice-smith-winkler]{1200}; one simulation shows the raw values of both the 20 largest
and the 20 smallest of many estimates to be biased, with a shrinkage correction effective in
both groups [mac2-cell-efron-tweedie-selection]{2309}. For the share of
units below a cutoff, unshrunk estimates "tend to be more dispersed" than the true values and
shrunk ones less, with "biases typically running in opposite directions"; the variance of
shrunk estimates is biased downward unless noisier units are less likely to be outliers
[mac2-cell-hull-kolesar-shrink-responsibly]{2308}. {inferred: two targets differ. For the true
value of the cell selected as lowest, shrinkage reduces the selection bias. For the lowest true
value anywhere in the row, a minimum of raw rates understates it and a minimum of shrunk values
tends to overstate it, because the shrunk set is less dispersed than the truth.} Shrinkage
corrects selection only to the degree the prior is estimated and fits: one source calls the
empirical-Bayes posterior mean "immune to selection bias" in the oracle case
[mac2-cell-efron-tweedie-selection]{2309}, another finds the bias "reduced, but not eliminated"
in an application [mac1-choice-akm-winners]{1202}. {inferred: if an unobserved pair is given a
prior value centred on its row's level, and that level is an average over the observed pairs,
the pair cannot be the row's lowest point estimate, so a true minimum located in an unobserved
pair is not reportable as a point estimate, though an interval bound could still flag it; no
source analyses this case.}

**10. Reported differences between options are small; where significance was reported, the
test sets were large.** A Brier
difference of 0.0017 reached p < 0.001 on 12,052 tennis matches
[mac2-unit-clegg-tennis-gnn]{2006}. On 2,048 football test matches the 95% interval for
one model's accuracy was 50.2% to 54.6%, and the authors compared models by one-sided tests
[mac2-unit-kiraly-bt-elo]{2009}. The CS:GO differences of 0.3 to 1.3 points are each an average
over 100 runs, with the authors noting that
"any two skill rating systems could achieve comparable performance"
[mac2-unit-bober-csgo-ratings]{2015}. No source gives the number of matches needed to separate
pair-layer options on sparse strategy data.

## The approaches compared

Fuller descriptions are in the briefs. Identifiers in brackets are the domain map's row labels,
used as an index only.

| Approach | In one line | Brief | Highest evidence level found, and on what |
|---|---|---|---|
| Raw per-pair record [P1] | Wins and losses per pair; blank or neutral fill when unseen | `unit-strength`, `cell-priors-and-intervals` | Documented as practice [mac1-obs-magicmeta-methodology]{1005}; a form shrunk toward one half independently measured, behind scalar ratings at tens to hundreds of games per player [mac2-unit-tang-elo-misspec]{2003} |
| Per-pair shrinkage toward a pooled or unit-level value [P2] | One estimate per pair, pulled toward a prior mean with a fitted or fixed strength | `cell-priors-and-intervals` | Demonstrated for many proportions on batting data [mac1-choice-brown-batting-text]{1218}; not applied to a tournament pair table in any source read |
| Per-pair shrinkage toward a one-strength prediction [P2 with P3] | One estimate per pair, pulled toward the strength-difference prediction | none | None found; nearest are a combination of a rating with a pair signal in tennis [mac2-unit-clegg-tennis-gnn]{2006} and a counter table fitted to residuals from a rating on dense data [mac2-pair-lin-counter-tables]{2104} |
| One strength per unit, batch [P3] | Pair probability from a strength difference; ridge or empirical-Bayes shrinkage when sparse | `unit-strength` | Demonstrated by proposers on sport [mac2-unit-varin-firth-ridge]{2002} [mac2-unit-ragain-eb-pairwise]{2001} |
| Sequential ratings [P4] | A rating updated after each result, with or without a deviation term | `unit-strength` | Independently measured on game and esports sets [mac2-unit-tang-elo-misspec]{2003} [mac2-unit-bober-csgo-ratings]{2015} |
| Non-transitive structure [P5] | A cyclic or counter term added to strength: multidimensional Elo, blade-chest, counter tables, cycle selection | `pair-structure` | Demonstrated on StarCraft II [mac2-pair-chen-joachims-bladechest]{2102}; one re-implementation by another group trails their Elo [mac2-unit-lin-elo-rcc]{2011} |
| Low-rank completion [P12] | Assume the table has few degrees of freedom and fill unobserved cells | `pair-structure` | Theory with minimax rates; demonstrated on StarCraft II, not ahead on tennis [mac2-pair-lee-chen-skewsym]{2106} |
| Option-by-environment profiles [P15] | Main effects plus a few interaction components, from replicated trials | `pair-structure` | Documented for crop trials [mac2-pair-qin-gxestat]{2113}; no sport or game application found |
| Joint player-and-unit effects [P10] | Separate the person from the unit through people seen with several units | `pilot-and-selection` | Demonstrated on wages, hockey and two games [mac2-pilot-kss-leaveout]{2200} [mac2-pilot-gramacy-hockey]{2202} [mac2-pilot-chen-moba-skill]{2203} |
| Skill stratification or proxy adjustment [P7] | Report by skill band, or adjust by a rating proxy | `pilot-and-selection` | Informal demonstrations in games and chess [mac2-pilot-chessbase-best-by-test]{2208} |
| Player-dependent strategy effects [P11] | Let the strategy's effect vary with the player | `pilot-and-selection` | Prediction only [mac2-pilot-chen-moba-skill]{2203} |
| Identified sets and bounds [P6] | Report what the observed graph supports, or bound what selection hides | `pilot-and-selection` | Designed; one labour application [mac2-pilot-crippa-partial-ident]{2204} |
| Minimum-sample suppression [P14] | Hide or flag a cell below a denominator or interval-width rule | `cell-priors-and-intervals` | Documented agency standards [mac2-cell-nchs-presentation-standards]{2313}; effect on users' decisions not measured |
| No pair layer [P8] | Overall rate, placement or usage in place of pair estimates | `unit-strength` | Demonstrated as a baseline in two game studies [mac2-unit-bober-csgo-ratings]{2015} [mac2-unit-lin-counter-tables]{2010} |

No row has independent measurement on card-game tournament pair tables.

## Scenarios across the facets

**A unit with ten matches in total.** A per-pair table spreads the ten over several opponents,
so each cell holds one to a few matches, the range where one practitioner page shows no
percentage [mac1-obs-magicmeta-methodology]{1005}. A one-strength model uses all ten for one
number; a 10-0 or 0-10 record has no finite maximum-likelihood estimate, and a ridge or prior
keeps it finite [mac2-unit-fang-bt-survey]{2013}. Latent-vector models have more parameters per
unit than such a unit has matches, and heavy regularisation returns them to the one-strength
model [mac2-pair-chen-joachims-bladechest]{2102}. Per-cell shrinkage toward the unit's own rate
inherits that rate's sampling error {inferred: arithmetic, a rate from ten matches near one
half has a standard error of about 0.16}; a source on hierarchical models notes that using the
data to set the prior and again in the estimate "would seem to cause us to overestimate our
precision" [mac2-cell-bda3-hierarchical-binomial]{2305}.

**A pair never observed between two well-observed units.** What each does is in finding 7.
How a wrong value would show: only through later matches of that pair, which may be few or
none, so the error can persist unseen {inferred: from the setting}. Correction paths in the
sources: a stated default with its uncertainty; a prediction from structure, with pairwise
uncertainty reported for one-strength estimates only [mac2-pair-ragain-eb]{2111}; or leaving
the cell out, which changes what a weighted summary measures {inferred: renormalised weights}.
None of the structured sources gives an interval for the cell.

**Five matches that contradict the unit-level expectation.** A per-pair record reports them; a
one-strength model treats them as noise unless an interaction term is added. The published
checks point both ways: in tennis the head-to-head leader added nothing where it disagreed with
the rating, and the authors say "one meeting cannot establish that a head-to-head relationship
persists" [mac2-unit-clegg-tennis-gnn]{2006}; on dense deck data recurrent pair contrasts are
recoverable [mac2-unit-lin-counter-tables]{2010}. A resampling bootstrap cannot measure uncertainty
for a pair observed once, because every replicate repeats the one result; a parametric
bootstrap from the fitted model avoids this [mac2-unit-ragain-eb-pairwise]{2001}.

**A suspected three-way cycle among popular units.** The cycle is visible only if all three
pairs are observed [mac2-pair-jiang-hodgerank]{2101}. Failure runs both ways: a one-strength
model cannot represent it, and predicts one half for every pair of a pure cycle
[mac2-unit-balduzzi-reevaluating]{2016}; a structured model can fit a cycle that is noise, and
in one football season a selected set of three cyclic triads had better in-sample criteria, after
a lack-of-fit test rejected the transitive model (p < 0.001), with no held-out check reported in
the section read [mac2-pair-singh-davidov-cyclic]{2109}. The correction path is a test against
tables simulated from the one-strength fit; the two sources differ on how much data that needs
(contradiction 3).

**Strength that drifts between rule changes.** A static fit averages over the window. A
sequential rating follows at a speed set by its step size or added variance, and widens a
unit's deviation with inactivity [mac2-unit-glickman-glicko]{2007}; Glicko-2 adds a volatility
per unit [mac2-unit-glickman-glicko2]{2008}. One record of the rating study,
at summary depth, says it finds non-stationarity in its real sets
[msa-estimation-elo-sparsity]{204} {confidence: search-summary}. {inferred: thin per-pair
cells need a longer window than one strength per unit to reach a given count, so drift may
cost the per-pair form more; no source read tests this.}
No source read compares how the per-pair, one-strength and structured options track drift in
pair strength; how much history to admit is outside this comparison's registered decision.

**A new unit after a rules change.** Glicko starts a new unit at a default with a wide deviation
[mac2-unit-glickman-glicko]{2007}; default ratings produced ties "randomly broken" in one study
[mac1-dval-battleroyale-rank]{1405}. {inferred: from the
model definitions, latent-vector and low-rank models have nothing for a unit with no matches.}
One composition study's baselines are "trained from neural networks for better generalizing
unseen compositions" [mac2-pair-lin-counter-tables]{2104}. One
StarCraft study fits the old and new rule sets separately because the expansion "is often
considered as a different game" [mac2-pair-chen-joachims-bladechest]{2102}. No source read
treats a rule change that shifts every unit at once.

**A strategy played almost only by a few specialists.** If those players use no other strategy
they are not movers, and the player and strategy effects are joined by a single edge, the
configuration linked to limited-mobility bias [msa-gappilot-abowd-mixed-effects]{703}. With a
penalty, the split between player and strategy is set by the prior: in the hockey design "Most
players do not stand out as measurably strong (positive or negative) contributors"
[mac2-pilot-gramacy-hockey]{2202}. Unadjusted, each figure measures the strategy with its
specialists; no source sizes this for card-game data.

**A strategy whose results come mostly from elimination rounds.** Those matches are selected
on both players' earlier results, outside the identified-set baseline
[mac2-pilot-crippa-partial-ident]{2204} and a case of conditioning on success, for which "there
is, at present, no universal solution" [mac2-pilot-elwert-winship]{2206}. Worst-case bounds
widen with the unobserved share [mac1-obs-horowitz-manski-bounds]{1002}. One informal analysis
of a single event finds tracked top players winning 75.1% on the first day and 63.09% on the
second [mac2-pilot-pokemon-top-players]{2210} {confidence: search-summary}. No source estimates
pair rates from advanced-only matches against all-round matches.

**Player names that are unstable across sources.** Missed matches split one person and false
matches merge two; even low error rates can bias results when errors are unevenly distributed
[mac2-pilot-harron-linkage]{2213}. Pooling unidentified players under one identifier lowered
accuracy in one game study while player terms still helped [mac2-pilot-chen-moba-skill]{2203}.

## Contradictions

Each is carried side by side with a relation label. None is resolved here.

**1. Do structured pair models beat one strength per unit on StarCraft II?** Position A: on
about 22,000 players at 38.7 games per player, online scalar Elo had lower log loss than a
four-dimensional Elo and far lower than the shrunk pair rate
[mac2-unit-tang-elo-misspec]{2003}. Position B: on 1,958 players with 1.9% of pairs observed, a
low-rank skew-symmetric model beat batch Bradley-Terry, accuracy 0.766 against 0.713
[mac2-pair-lee-chen-skewsym]{2106}; a blade-chest model gained about five points on two
StarCraft II sets [mac2-pair-chen-joachims-bladechest]{2102}. Relation: `tension`. Model
classes, protocols (online next-game against random or batch splits), metrics and samples
differ, and no paper runs another's comparison. {inferred: the Position A study and
one Position B study both name the same public record site, and both Position B studies use the
same expansion of the game; overlap between them is not stated in any record, so the three are
possibly less independent than results from different games.}

**2. What "sparse" means.** Games per player [mac2-unit-tang-elo-misspec]{2003}; share of pairs
observed [mac2-pair-lee-chen-skewsym]{2106}; total comparisons of order n log n, about log n per object
[mac2-unit-fang-bt-survey]{2013}. Relation: `incommensurable`; the three are not convertible
without the comparison graph. A result stated as holding "on sparse data" in one sense does not
transfer to another, which is part of why contradiction 1 cannot be settled from the papers.

**3. Can cyclic structure be detected with little data?** Position A: detection of lack of fit
"is possible even for small m", and on very sparse graphs if the cyclic subset is known in
advance, while exact recovery of which cycles exist "remains challenging unless m is large"
[mac2-pair-singh-davidov-cyclic]{2109} [mac2-pair-singh-davidov-lof]{2108}. Position B:
a measure of the cyclic share "requires a large amount of data", with "more than 1000 per pair"
for strong convergence in a three-player simulation, "but we get a very clear indication much,
much earlier"; the measure is "hard to use directly on typical competition data"
[mac2-pair-hamilton-elo-intransitivity]{2103}. Relation: `qualifies`; a test
of a named null on cardinal data against convergence of a magnitude. The first treats binary
outcomes as preliminary.

**4. Multidimensional Elo.** It predicts a three-program Go cycle that Elo gets wrong, on a
fully observed table with no held-out split described [mac2-pair-balduzzi-reeval]{2100};
another group's implementation scores 61.1% on Hearthstone decks and 51.0% on Age of Empires II
civilisations [mac2-pair-lin-counter-tables]{2104} against 74.9% and 52.4% for the same group's
plain Elo on the same two sets; with a smaller step size that Elo reaches 81.3% and 64.7%, so the gap depends on tuning [mac2-unit-lin-elo-rcc]{2011}. Relation:
`tension`; fitted against held-out, and the implementation may differ.

**5. Is a rating meaningful when results cycle?** The long-run Elo rating depends on which
pairs play [mac2-unit-hamilton-elo-intransitivity]{2004}; scalar ratings still had the lowest
log loss at tens to hundreds of games per player on data where the one-strength model was rejected
[mac2-unit-tang-elo-misspec]{2003}. Relation: `qualifies`; one concerns what the number means,
the other how well it predicts.

**6. Rating-period size.** Glicko is said to work best at 5 to 10 games per player per period
and Glicko-2 at an average of at least 10 to 15 [mac2-unit-glickman-glicko]{2007} [mac2-unit-glickman-glicko2]{2008};
on CS:GO at "roughly 1-4 matches per team" Glicko-2 was the best team-level system
[mac2-unit-bober-csgo-ratings]{2015}. Relation: `tension`; a recommended range against measured
behaviour outside it.

**7. Rank two.** A one-strength table of score differences is itself rank two
[mac2-pair-gleich-lim-skew]{2107}; extra rank-two blocks represent cycles
[mac2-pair-balduzzi-reeval]{2100}. Relation: `incommensurable` until the base is stated.

**8. Does the player matter for strategy outcomes?** In League of Legends player and
player-by-champion terms add accuracy; in Dota 2 they add 0.4 and a non-significant 0.13 points
[mac2-pilot-chen-moba-skill]{2203}. The authors name matchmaking, game design and anonymity as
candidate reasons and argue against anonymity alone. Relation: `tension`, within one source
{ambiguous: matchmaking or game design}.

**9. Does adjusting for the player change a conclusion?** A chess adjustment overturned the
raw preference between two first moves and left about 0.2 percentage points of score
[mac2-pilot-chessbase-best-by-test]{2208}; a bachelor-thesis reweighting on 397 Dota 2 games
found adjusted and unadjusted estimates mostly close [mac2-pilot-goedhart-dota-ipw]{2211}.
Relation: `incommensurable`; different games, outcomes, proxies and sample sizes.

**10. Mixed against fixed effects under limited mobility.** One source states that
well-implemented mixed-effects methods do not suffer limited-mobility bias
[msa-gappilot-abowd-mixed-effects]{703}; two show plug-in fixed-effects bias and weak
identification when mobility is limited, and do not evaluate mixed-effects estimators
[mac2-pilot-kss-leaveout]{2200} [mac2-pilot-andrews-limited-mobility]{2201}. Relation:
`tension` {contested: whether random effects remove the problem or move it into the variance
assumptions}.

**11. How large a skill bias is plausible?** One trading-card analysis judges a uniform
correction above 3.4 points implausible, as a stated judgement
[mac1-obs-ramos-pokemon-provenance]{1012}; a forum analysis of another card game reports
per-deck effects from +3.55 to -4.64 points [mac2-pilot-hs-dr279]{2209} {confidence:
search-summary}, both extremes larger in size than that judgement allows. Relation: `incommensurable`;
a uniform bias in one, per-deck differences between rank groups in the other.

**12. Do selection corrections work?** "No universal solution" exists
[mac2-pilot-elwert-winship]{2206}; a two-step correction moved estimates toward full-sample
values in a multiple regression and mis-signed in simple ones
[mac1-obs-carhart-survivorship]{1007}. Relation: `qualifies`.

**13. Do shrinkage intervals cover?** With one hyperprior, 95% intervals covered at or above
94.5% for 4, 10 and 20 exchangeable units with equal variances, not accounting for skewness at
extreme units [mac2-cell-morris-lysy-shrinkage]{2303}; a
normal-prior parametric interval can fall to 74% under non-normal effects
[mac2-cell-armstrong-robust-ebci]{2300}; plug-in intervals covered 88.1% to 94.8% across three variance
estimators in a 15-area simulation, and 78.1% to 88.0% for one high-variance area
[mac2-cell-yoshimori-lahiri-ebci]{2304}. Relation: `qualifies`; a full hierarchy
against plug-in estimates, normal effects against worst-case distributions, and no common data.
All three are normal-model results.

**14. What coverage means.** Average over units and draws [mac2-cell-armstrong-robust-ebci]{2300}
against coverage for each unit's own value, which matters for outliers
[mac2-cell-hoff-coverage-discussion]{2302}. Relation: `incommensurable`.

**15. Does shrinkage cure selection of an extreme?** Position A: the posterior mean is "immune
to selection bias" in the oracle case, and an estimated version was effective for both the
largest and the smallest of many estimates in simulation
[mac2-cell-efron-tweedie-selection]{2309}. Position B: an empirical-Bayes correction "reduced,
but not eliminated" the bias in an application, and corrects it only when the normal prior
matches the distribution of true effects [mac1-choice-akm-winners]{1202}. Relation: `tension`.

**16. Estimate the prior from the data at all?** A point estimate "necessarily ignores some
posterior uncertainty", with a full hierarchy preferred
[mac2-cell-bda3-hierarchical-binomial]{2305}; moment-based estimates with leave-out corrections
are defended for variance targets [mac2-cell-hull-kolesar-shrink-responsibly]{2308}. Relation:
`incommensurable`; different targets.

**17. Parametric or nonparametric prior for binomial data.** Unrestricted priors are partly
identified from binomial data [mac2-cell-ignatiadis-wager-ebci]{2301}; a nonparametric method did
best on all batters and worse on a homogeneous subset [mac1-choice-brown-batting-text]{1218}.
Relation: `qualifies`.

**18. Do non-transitive or pair signals add anything on tennis?** Position A: a small held-out
log-likelihood gain with no accuracy gain [mac2-pair-chen-joachims-bladechest]{2102}; a graph
signal combined with a weighted rating lowered Brier score by 0.0017
[mac2-unit-clegg-tennis-gnn]{2006}. Position B: Bradley-Terry marginally ahead of a low-rank
model in accuracy and log-likelihood [mac2-pair-lee-chen-skewsym]{2106}; a head-to-head leader
indicator added nothing where it disagreed with the rating [mac2-unit-clegg-tennis-gnn]{2006}.
Relation: `qualifies`; different models, windows, metrics and tuning.

**19. Share of a skill effect across two snapshots of one source.** A forum analysis puts skill
at about half of the combined skill-and-field effect, against about 70% in its previous report
[mac2-pilot-hs-dr279]{2209} {confidence: search-summary}. Relation: `tension`, within one source over time.

**Cross-facet tension composed here.** The unit-strength sources treat the comparison graph as
given and ask how well strengths are recovered on it [mac2-unit-shah-minimax-topology]{2005};
the selection sources say that when the graph depends on results the recovered strengths are
biased [mac2-pilot-hamilton-swiss-bt]{2205}. {inferred: the favourable results for
one strength per unit at few games per unit in finding 2 come from ladders, leagues and tours. The tennis tours are
seeded elimination brackets [mac2-pair-chen-joachims-bladechest]{2102}, a form of
results-dependent observation [mac2-pilot-crippa-partial-ident]{2204}, so those results were
obtained under elimination dependence but not under record-based pairing with a cut. The
StarCraft II records are professional competitions too, many pairing "by random draw without
seeding" [mac2-pair-chen-joachims-bladechest]{2102}. No source
shows whether the advantage survives the latter, and the selection sources do not show that it
fails.}

## Disconfirming analysis

- **"One strength per unit predicts as well as pair-specific estimates at few games per unit."**
  Against: StarCraft II in two papers [mac2-pair-chen-joachims-bladechest]{2102}
  [mac2-pair-lee-chen-skewsym]{2106}; the dense Hearthstone-players set
  [mac2-unit-tang-elo-misspec]{2003}; dense deck data [mac2-unit-lin-counter-tables]{2010}; a
  complementary graph signal in tennis [mac2-unit-clegg-tennis-gnn]{2006}. None of these is a
  free per-pair cell at a thin count. In the sources the claim holds against per-pair rates
  shrunk toward one half [mac2-unit-tang-elo-misspec]{2003} and is untested against per-pair rates shrunk
  toward a unit-level value.
- **"A pair layer adds nothing over an overall rate."** For: finding 3. Against: the same
  CS:GO study reports "significant differences between average performance across many runs"
  [mac2-unit-bober-csgo-ratings]{2015}; under the study's best match order the gap widens (finding 3); the dense pair-rate results show pair structure exists
  to be found when data allow [mac2-unit-lin-counter-tables]{2010}. The claim is supported at
  few matches per unit in two studies and is not established for tournament pair tables.
- **"Shrinkage beats raw rates at small counts."** For: batting [mac1-choice-brown-batting-text]{1218};
  for one-strength parameters on sport leagues, shrinkage beat the unshrunk maximum-likelihood
  fit, which is not a comparison with raw pair rates [mac2-cell-ragain-eb-pairwise]{2311}. Qualifying: for homogeneous units a plain
  group mean beat elaborate estimators (0.127 against 0.164 and 0.212 of the naive error)
  [mac1-choice-brown-batting-text]{1218}; in a well-connected league pair-level gains were under
  1% [mac2-pair-ragain-eb]{2111}.
- **"A fitted hierarchy matters more than a fixed recipe."** Against: a fixed-recipe projection
  had mean absolute error 4.41 against 4.40 for a hierarchical model, with root mean square
  error 7.82 against 7.33 [mac2-cell-jensen-baseball-hier]{2312}. For: the same study's eight
  young players (2.62 against 4.15 and 4.62), and the spread between two ways of fitting the
  prior on batting data (0.593 against 0.902 of the naive error)
  [mac2-cell-jensen-baseball-hier]{2312} [mac1-choice-brown-batting-text]{1218}.
- **"Plug-in intervals under-cover."** Against: contradiction 13, position one. Mixed: one
  variance estimator gave 93.7% to 94.8% on average and still 88.0% for a high-variance area
  [mac2-cell-yoshimori-lahiri-ebci]{2304}; with 71 units a point-estimate
  analysis was "superficially similar" to the full one, but "posterior variability is higher in
  the full Bayesian analysis" [mac2-cell-bda3-hierarchical-binomial]{2305}.
- **Against per-pair shrinkage toward a unit-level value.** No direct test exists. The nearest
  evidence against: the same idea with a neutral target was behind scalar ratings at tens to
  hundreds of games per player [mac2-unit-tang-elo-misspec]{2003}; using the row's data to set
  the prior and again in the estimate overstates precision
  [mac2-cell-bda3-hierarchical-binomial]{2305}. Nearest evidence for: shrinkage of many
  proportions beat raw rates on batting data [mac1-choice-brown-batting-text]{1218}.
- **Against a structured pair term.** Overfitting in a game with few matches per composition
  [mac2-pair-lin-counter-tables]{2104}; no accuracy gain on tennis (contradiction 18); a
  re-implementation of multidimensional Elo behind plain Elo (contradiction 4); extra factors no
  help in football [mac2-unit-kiraly-bt-elo]{2009}. For: StarCraft II (contradiction 1).
- **Against joint player terms.** About half a point in one of two games
  [mac2-pilot-chen-moba-skill]{2203}; with heavy shrinkage most player effects are not
  separable from zero [mac2-pilot-gramacy-hockey]{2202}; plug-in decompositions are biased when
  few people move between units [mac2-pilot-andrews-limited-mobility]{2201}. For: about three
  points in the other game [mac2-pilot-chen-moba-skill]{2203}.
- **Against bounds.** The worst-case width is the outcome range times the unobserved share
  [mac1-obs-horowitz-manski-bounds]{1002}, which is uninformative when most of a pair's
  potential matches are unobserved {inferred: consequence of the width formula}.
- **"Results from top finishers bias pair estimates."** No measured comparison was found. The
  support is structural [mac2-pilot-crippa-partial-ident]{2204} [mac2-pilot-elwert-winship]{2206},
  analogical [mac1-obs-carhart-survivorship]{1007} and descriptive
  [mac2-pilot-pokemon-top-players]{2210} {confidence: search-summary}. It is a mechanism, not a
  measured size.
- **"Strong players choose particular strategies."** Chess players vary the first move with
  the rating gap [mac2-pilot-chessbase-best-by-test]{2208}; hero pick rates follow win rates
  weakly in an undergraduate thesis [mac1-field-metsamaa-dota-pickrate]{1115}. No direct
  measurement at the level of individual players was found for a card game.

## Decision relevance

Non-recommending. The registered decision is whether pair strength is estimated pair by pair
with shrinkage toward each unit's overall rate, replaced by a pooled structure, or not
estimated at pair level; and how unobserved pairs and interval width are treated. For each
option: the evidence by level, what would have to hold for adopting it to be warranted, what
retaining the per-pair form against it would need, and the next evidence that would settle it
(experiment numbers refer to "Decisive experiments"). Conditions are not predictions.

### Per-pair estimates with shrinkage toward a unit-level value

- **Evidence.** Shrinkage of many proportions is designed, documented and demonstrated outside
  tournaments [mac2-cell-bda3-hierarchical-binomial]{2305} [mac1-choice-brown-batting-text]{1218}.
  The exact form that uses a row's own observed rate as the prior mean with a fixed strength is
  described in no source read; the nearest are fixed-recipe projections that shrink to a league
  mean by sample size [mac2-cell-jensen-baseball-hier]{2312}. A per-pair rate shrunk
  toward one half is behind scalar ratings at tens to hundreds of games per player [mac2-unit-tang-elo-misspec]{2003}. No source measures it on a
  tournament pair table.
- **Retaining it would need:** that pair-specific departures from the unit-level value persist
  on later matches at the counts the cells hold; that it is not behind the one-strength and
  opponent-blind alternatives on later matches by more than the resolvable difference; that its intervals are calibrated by
  sample-size band, including pairs far from their row's level
  [mac2-cell-hoff-coverage-discussion]{2302}; that the sampling error of the row rate is carried
  into any summary built on it [mac2-cell-bda3-hierarchical-binomial]{2305}; that the chosen
  strength lies in a range later results tolerate; and a stated treatment of unobserved pairs,
  since tabular methods have no prediction for an unseen pair
  [mac2-pair-lin-counter-tables]{2104}.
- **Next evidence:** experiments 1, 7, 8 and 9.

### Per-pair shrinkage toward a one-strength prediction

- **Evidence.** None found at any level for this form. The nearest are a rating combined with a
  pair signal in tennis, where two forecasts with equal scores combined to a better one
  [mac2-unit-clegg-tennis-gnn]{2006}, and a counter table fitted to residuals from a rating on dense
  data [mac2-pair-lin-counter-tables]{2104}.
- **Adopting it would need:** a held-out gain over both of its parents in the strata where
  pairs have matches, and no loss where they have none.
- **Retaining the current form against it would need:** that the row's own rate is as good a
  target as the strength-difference prediction on later matches.
- **Next evidence:** experiment 1, which includes it as an arm.

### One strength per unit (batch or sequential)

- **Evidence.** Shrunk versions are demonstrated by their proposers as better than
  maximum likelihood when sparse [mac2-unit-varin-firth-ridge]{2002}
  [mac2-unit-ragain-eb-pairwise]{2001}, with no independent measurement found. Scalar ratings
  are independently measured as ahead on game sets with tens to hundreds of games per player
  and slightly behind on one with thousands
  [mac2-unit-tang-elo-misspec]{2003}. The strategy-level evidence found is from dense ladder data
  [mac2-unit-lin-counter-tables]{2010}.
- **Adopting it would need:** a comparison graph that is connected, with a penalty for units
  with one-sided records [mac2-unit-fang-bt-survey]{2013}; predictions of later matches better
  than both the per-pair form and the opponent-blind rate, by more than the resolvable
  difference; residual pair structure small enough that a scalar loses little; and evidence that
  record-based pairing does not distort the fit [mac2-pilot-hamilton-swiss-bt]{2205}.
- **Retaining the per-pair form against it would need:** that pair-specific departures from
  the strength difference persist on later matches at the counts the cells hold.
- **Next evidence:** experiments 1, 3 and 4.

### A structured pair term (cyclic, counter or low-rank)

- **Evidence.** Demonstrated gains on StarCraft II; on tennis, no accuracy gain, with
  log-likelihood slightly positive in one paper and slightly negative in the other; on Dota 2, a
  small log-likelihood gain and little accuracy gain [mac2-pair-chen-joachims-bladechest]{2102}
  [mac2-pair-lee-chen-skewsym]{2106};
  overfitting in a game with few matches per composition [mac2-pair-lin-counter-tables]{2104}.
  Independently measured: a four-dimensional Elo behind scalar Elo on tennis and StarCraft, between
  Elo and the other scalar ratings on chess, and slightly ahead on the Hearthstone set with
  thousands of games per player [mac2-unit-tang-elo-misspec]{2003}; another group's
  multidimensional Elo behind their plain Elo [mac2-unit-lin-elo-rcc]{2011}. Theory covers independent,
  comparable-rate sampling, asymptotically, with unstated constants
  [mac2-pair-lee-chen-skewsym]{2106}.
- **Adopting it would need:** structure beyond sampling noise under the table's own observation
  pattern; a held-out gain over both the opponent-blind rate and a shrunk one-strength model in
  the thin-pair strata; regularisation chosen without the test matches; stability under
  re-weighting of pair frequencies [mac2-pair-hamilton-elo-intransitivity]{2103}; and a plan for
  new units and rule changes, which the sources do not provide.
- **Retaining the per-pair form against it would need:** that the structured term shows no
  held-out gain in the strata where the per-pair form is used, or that no structure beyond
  noise is found.
- **Next evidence:** experiments 1, 2 and 3.

### Joint player-and-strategy effects, or a player adjustment

- **Evidence.** Demonstrated outside card games; mixed on game data
  [mac2-pilot-chen-moba-skill]{2203}. Proxy adjustment is demonstrated informally, with theory
  warning that conditioning on a proxy affected by both the strategy and the unmeasured skill
  induces selection bias, and that if the proxy also affects the outcome, controlling for it
  blocks part of the effect
  [mac2-pilot-elwert-winship]{2206}.
- **Adopting it would need:** stable identities on a large share of matches, checked for
  linkage error [mac2-pilot-harron-linkage]{2213}; a connected set of players seen under
  several strategies that survives leave-out trimming [mac2-pilot-kss-leaveout]{2200}; a player
  variance component that is not negligible beside the strategy component; and a held-out gain
  on later events over the strategy-only model.
- **Retaining estimates without a player term would need:** a stated limit that each figure
  includes its player mix, with either a balance check across strategies or a bound stating how
  much player advantage would change a conclusion
  [mac1-obs-ramos-pokemon-provenance]{1012}.
- **Next evidence:** experiments 5 and 6.

### Identified sets, and bounds

- **Evidence.** Identified sets: designed, with one labour application;
  elimination-dependent observation is outside the baseline assumption
  [mac2-pilot-crippa-partial-ident]{2204}. Worst-case bounds: designed and demonstrated on
  survey data, with width equal to the outcome range times the unobserved share, under no
  assumption about what is unobserved [mac1-obs-horowitz-manski-bounds]{1002}.
- **Adopting identified sets would need:** an observation rule that does not depend on
  realised outcomes, or an added selection model.
- **Adopting worst-case bounds would need:** an unobserved share small enough that the width
  informs a decision. {inferred: for a pair with no matches the worst-case width is the whole
  range.}
- **Retaining point estimates against them would need:** a stated limit that observation
  depends on results, and evidence that estimates from differently selected matches agree.
- **Next evidence:** experiment 4.

### No pair layer

- **Evidence.** Demonstrated as a baseline close to ratings at few matches per unit under a
  random match order, and further behind under a chosen order
  [mac2-unit-bober-csgo-ratings]{2015} [mac2-unit-lin-counter-tables]{2010}.
- **Adopting it would need:** that neither the per-pair form nor a one-strength model shows a
  held-out gain over the opponent-blind rate, with an interval on the difference that excludes
  any gain worth having; that opponent-mix bias is immaterial for the units compared; and that
  no decision the estimates feed depends on pair-level information.
- **Retaining the per-pair form against it would need:** a held-out gain over the
  opponent-blind rate that exceeds the resolvable difference.
- **Next evidence:** experiment 1.

### Priors, unobserved pairs and intervals, if per-pair estimates are kept

- **Prior strength.** A fixed strength is a design choice no source tests on win-loss pair
  data. In one textbook example the moment estimate of strength from 70 historical units was about
  10 and the posterior mode with 71 units about 16.4 [mac2-cell-bda3-hierarchical-binomial]{2305}. When the prior
  mean or spread depends on how precisely a unit is estimated, a common prior misfits
  [mac2-cell-hull-kolesar-shrink-responsibly]{2308}. {inferred: under a beta family the strength
  is identified through pairs with two or more matches, which may be a minority in a very sparse
  table.}
- **Unobserved pairs.** Finding 7. "A flat prior at 50%" has two readings with different stated
  uncertainty {inferred: arithmetic, a uniform prior has a 95% range of 0.025 to 0.975, while a
  prior centred at one half with a strength of 15 pseudo-matches has about 0.26 to 0.74}.
- **Intervals.** Findings 6, 8 and 9. Changing the method would need a by-band calibration gap
  larger than a tolerance the owner sets, and a candidate (hyperprior, bootstrap over
  hyperparameters, a robust interval) that closes it on the same held-out records. For a
  selected minimum or maximum, selection-aware constructions exist
  [mac1-choice-akm-winners]{1202}.
- **Suppression.** Agency standards pair suppression with stated reasons and review
  [mac2-cell-nchs-presentation-standards]{2313}; whether a flag changes users' choices for the
  better is unmeasured in the sources read.

### Next evidence across the options

{inferred: from the absences recorded above, no option has evidence from later matches on a
table with tens of units and thin pairs.} Each option's next evidence is named with it;
experiment 1 bears on five of the seven.

## Decisive experiments

Designs a data owner could run. No outcome is predicted.

1. **Frozen-origin comparison of pair layers.** At several cut-off dates, using only earlier
   results, fit: a constant; the opponent-blind rate in the form (1 + w(A) - w(B))/2
   [mac2-unit-bober-csgo-ratings]{2015}; the current per-pair shrinkage; a one-strength model
   with a ridge or empirical-Bayes penalty whose weight is chosen without the test matches
   [mac2-unit-varin-firth-ridge]{2002}; per-pair shrinkage toward that model's prediction; and
   optionally a rank-two skew term and a sequential rating. Score later matches by log loss and
   Brier score. Fairness: identical windows, eligibility and tuning budget; identical test
   matches including unseen pairs, with a stated prediction for each model there; labels are
   later matches, not the training data's own pair rates; paired per-match differences with
   intervals resampled by event; results by the pair's prior match count (0, 1 to 2, 3 to 4, 5
   or more); and a combination test, since two forecasts with equal scores still combined to a
   better one in tennis [mac2-unit-clegg-tennis-gnn]{2006}. Volume: {inferred: textbook formula,
   detecting a difference d with 80% power at the 5% level needs about ((1.96 + 0.84) s / d)
   squared effectively independent matches, where s is the standard deviation of the paired
   per-match differences from a pilot origin}.
2. **Is there pair structure beyond noise?** Count closed triads whose three pairs each have a
   stated minimum of matches [mac2-pair-singh-davidov-lof]{2108}. Fit the one-strength model,
   simulate tables from it at the observed per-pair counts, and compare a lack-of-fit statistic,
   or the held-out gain of a rank-two term, between real and simulated tables. Repeat after
   re-weighting pair frequencies to see whether the one-strength fit moves
   [mac2-pair-hamilton-elo-intransitivity]{2103}.
3. **Known-truth simulation at the real observation pattern.** Simulate from a one-strength
   truth and from a rank-two truth at the observed counts, run every candidate in experiment 1,
   and record how each fails when the other is true.
4. **Selection and pairing check.** For events with all rounds recorded, compare pair estimates
   from all rounds with those from later or elimination rounds, with intervals by event
   bootstrap; add the within-player contrast between early and later rounds. Test whether which
   pairs are observed depends on earlier results or on fitted strengths. If no all-round events
   exist, the output is a worst-case width [mac1-obs-horowitz-manski-bounds]{1002}.
5. **Mover census and identity audit.** Count players seen under two or more strategies and
   events; report the largest connected set's share of matches before and after leave-one-out
   trimming [mac2-pilot-kss-leaveout]{2200}; audit a random sample of name matches by hand with
   implausible-sequence checks [mac2-pilot-harron-linkage]{2213}; repeat under conservative and
   liberal merging.
6. **Nested player terms.** On the same matches, fit strategy only, strategy plus player, and
   strategy plus player plus pair; compare on later events with folds by event
   [mac2-pilot-chen-moba-skill]{2203}, noting that cross-validation "works poorly" in very sparse
   designs [mac2-pilot-gramacy-hockey]{2202}.
7. **Interval calibration by sample-size band.** Through the owner's own pipeline: draw tables
   from the fitted model including hyperparameter uncertainty, on the real schedule, and record
   coverage by band of pair count (0, 1, 2 to 3, 4 to 9, 10 or more) and by distance from the
   row's level. A held-out version compares the predictive distribution of later counts with
   the later counts, as one baseball study does for a later season
   [mac2-cell-jensen-baseball-hier]{2312}; thinning each count into independent training and holdout parts gives a
   within-origin version [mac2-cell-chen-lei-compound-binomials]{2307}. {inferred: arithmetic,
   the standard error of an estimated 95% coverage is about 0.022 with 100 cells and 0.011 with
   400, so thin bands will not separate 90% from 95%.}
8. **Unobserved-pair treatments on later outcomes.** For pairs with no earlier matches and at
   least one later match, score each treatment (uniform prior, a fixed-strength prior at one
   half, the row-rate prior, a one-strength prediction) on identical later matches, paired, with
   a bootstrap over events.
9. **Prior-strength and precision-dependence checks.** Refit with strength fixed at several
   values, estimated by beta-binomial likelihood, and with a hyperprior; report the change in
   each decision-relevant output. Bin pairs by count and check whether the level and spread of
   their rates around the row rate differ across bins
   [mac2-cell-hull-kolesar-shrink-responsibly]{2308}.
10. **Summary-level checks.** In synthetic worlds that reproduce the real sparsity and field
    weights, compare the estimated weighted average and the estimated minimum with the true
    values, with and without a shared row-level error term in the interval, across several
    assumed spreads of row levels.

## Questions list

1. On the owner's frozen origins, does a shrunk one-strength model beat the per-pair shrinkage
   and the opponent-blind rate on later matches, and by how much per match?
2. Does shrinking each pair toward the one-strength prediction beat either parent?
3. How do results vary by the pair's prior match count?
4. How large is the paired per-match loss standard deviation on a pilot origin, and so how many
   later matches would resolve a difference of the size seen in tennis or football?
5. How many closed triads have all three pairs observed with a few matches each?
6. Does a rank-two term add held-out log-likelihood over a shrunk one-strength model?
7. Does pairing in the owner's data depend on earlier results, and do later-round pair rates
   differ from all-round rates in the same events?
8. How many players appear under two or more strategies, and does the connected set survive a
   leave-one-out trim?
9. What share of matches has an unambiguous player identity, and does the error rate differ by
   source or region?
10. What is the player variance component beside the strategy component on held-out events?
11. How many observed pairs have two or more matches, and can the prior strength be estimated
    from them?
12. Which summaries consume the pair estimates, and is each interval's target the pair's own
    rate, a selected pair's rate, or a weighted sum?
13. How much of the row rate's own sampling error reaches those summaries?
14. What does "flat prior" for an unobserved pair mean in the method in use?
15. What fraction of pairs unobserved at a cut-off have later matches?
16. Does the rule change act as a common shift across units, and how would a static fit, a
    windowed fit and a sequential rating each handle it?
17. Would a coverage target by band be acceptable, and at what tolerance?
18. Do users act differently on a flagged or suppressed pair? No evidence was found.

## Vocabulary across the facets

- **Strength.** "Quality score" and "utility" in the paired-comparison statistics literature
  [mac2-unit-shah-minimax-topology]{2005}; "rating" in Elo-type work
  [mac2-unit-glickman-glicko]{2007}; "win value" in a composition study
  [mac2-unit-lin-counter-tables]{2010}; "firm effect" and "person effect" in labour economics
  [mac2-pilot-kss-leaveout]{2200}.
- **The pair table.** Advantage matrix [mac2-unit-hamilton-elo-intransitivity]{2004};
  "Pairwise" for a running pair rate shrunk toward one half [mac2-unit-tang-elo-misspec]{2003}; counter
  table [mac2-unit-lin-counter-tables]{2010}; head-to-head [mac2-unit-clegg-tennis-gnn]{2006}.
- **Who meets whom.** Comparison graph [mac2-unit-shah-minimax-topology]{2005}; selection
  matrix [mac2-unit-hamilton-elo-intransitivity]{2004}; matchmaking
  [mac2-unit-tang-elo-misspec]{2003}; connected set and movers
  [msa-gappilot-abowd-mixed-effects]{703}; adaptive scheduling for Swiss pairing
  [mac2-pilot-hamilton-swiss-bt]{2205}.
- **Sparse.** Three meanings (contradiction 2).
- **Intransitivity.** Stochastic intransitivity of triples [mac2-pair-lee-chen-skewsym]{2106};
  cyclic component of a flow [mac2-pair-jiang-hodgerank]{2101}; counter relationship
  [mac2-pair-lin-counter-tables]{2104}; crossover interaction in crop trials
  [mac2-pair-qin-gxestat]{2113}.
- **Interaction.** An option-by-environment residual in trial analysis
  [mac2-pair-qin-gxestat]{2113}; a unit-pair effect in game papers
  [mac2-pair-chen-joachims-bladechest]{2102}; a player-by-champion term
  [mac2-pilot-chen-moba-skill]{2203}.
- **Naive baseline.** Marginal outcome rates [mac2-unit-varin-firth-ridge]{2002}; an add-one-smoothed
  proportion, apparently per pair [mac2-pair-chen-joachims-bladechest]{2102}; row and column means
  [mac2-pair-massion-results]{2110}; the opponent-blind "WinRate"
  [mac2-unit-bober-csgo-ratings]{2015}. The four are different objects.
- **Prior strength.** Alpha plus beta as a prior "sample size"
  [mac2-cell-bda3-hierarchical-binomial]{2305}; a shrinkage factor and a shrinkage weight that
  are complements of each other [mac2-cell-morris-lysy-shrinkage]{2303}
  [mac2-cell-armstrong-robust-ebci]{2300}.
- **Coverage.** Average, empirical-Bayes, group-specific (contradiction 14).
- **Regret and variance.** "Regret" in online learning [mac2-unit-tang-elo-misspec]{2003} and
  "variance" in shrinkage [mac2-unit-ragain-eb-pairwise]{2001} name the same cost of fitting
  more than the data support {inferred: reading across the two}.
- **Selection.** Collider or endogenous selection [mac2-pilot-elwert-winship]{2206};
  survivorship [mac1-obs-carhart-survivorship]{1007}; conversion, for advancement between days
  [mac1-field-pto1-day2-conversion]{1106}.

## Categories flagged as possibly new

Approaches met in the sources that looked absent from the domain map's rows for pair
estimation. Only part of the map was compared, so these are candidates to check against the
whole map, not findings that the map lacks them.

- Combining a rating with a pair signal by forecast encompassing
  [mac2-unit-clegg-tennis-gnn]{2006}.
- Shrinkage whose amount depends on the covariance induced by the comparison graph
  [mac2-unit-ragain-eb-pairwise]{2001}.
- Lack-of-fit tests for transitivity as a step before any structured model
  [mac2-pair-singh-davidov-lof]{2108}; selection of a few cycles
  [mac2-pair-singh-davidov-cyclic]{2109}; clustering of pairs into intransitivity levels
  [mac2-pair-spearing-baseball]{2117} {confidence: search-summary}.
- Weighted or debiased completion for known non-uniform sampling
  [mac2-pair-foucart-weighted-mc]{2112}.
- Identity resolution as a precondition of any player adjustment, with its own error taxonomy
  [mac2-pilot-harron-linkage]{2213}.
- Skill control corrected for measurement error in the proxy
  [mac2-pilot-pav-chess-piece-values]{2214} {confidence: search-summary}.
- Within-player contrasts across rounds or days as a reading of selection
  [mac2-pilot-pokemon-top-players]{2210} {confidence: search-summary}.
- Trimming bounds for selectively observed outcomes [mac2-pilot-lee-trimming]{2207}.
- Bias in strength estimation from results-dependent pairing
  [mac2-pilot-hamilton-swiss-bt]{2205}.
- Risk-estimated shrinkage weights for binomial data with an aggregate that matches the raw
  total, and data thinning for evaluation [mac2-cell-chen-lei-compound-binomials]{2307}.
- Priors that depend on a unit's precision, and estimating a spread or a threshold share without
  passing through shrunk estimates [mac2-cell-hull-kolesar-shrink-responsibly]{2308}.
- Intervals with coverage for each unit's own value that still borrow strength
  [mac2-cell-hoff-coverage-discussion]{2302}.
- Ranking by posterior tail probability in place of posterior mean
  [mac2-cell-gu-koenker-invidious]{2310}.

**A scope boundary on the identified-set approach.** The paper read at full text allows the
observation graph to depend on latent merit and excludes dependence on realised outcomes
[mac2-pilot-crippa-partial-ident]{2204}. The domain map's description of the approach as applying "when
pairing is not random" is broader than the source supports.

## Limits

- No source read uses card-game tournament pair tables with later-outcome checks for any
  option. Evidence on strategies comes from dense ladder data; evidence at sparsity comes from
  players and teams.
- Eight records are at abstract, search-result or tool-extract depth; claims resting on them
  are marked and none carries a cross-facet finding alone.
- One weighted-completion paper was read at introduction depth only
  [mac2-pair-foucart-weighted-mc]{2112}. Of the eight-data-set rating study's appendices, only
  the baseline definitions and data sizes were read [mac2-unit-tang-elo-misspec]{2003}.
- How much history to admit, and how drift between rule changes is handled, are outside the
  registered decision and appear only where an estimator handles them itself. Errors in
  strategy labels, and variation within a label, are outside the registered decision; they
  affect every option compared and are not covered.
- Two corrections for empirical-Bayes intervals are named in a review and were not read at
  source; they are not described here.
- One specialist brief contains a simulation of interval coverage and of a minimum over cells
  that is its author's own arithmetic, not a source. It is not used as evidence here.
- The StarCraft II studies may share records (contradiction 1).
- The empirical-Bayes interval coverage studies read are for normal models; the one held-out
  check is for season counts (finding 6).
- Several player-adjustment sources are forum posts, blog articles or student theses, named as
  such where cited.
- One figure differs between two specialists' records of the same paper because they report
  different columns of its table: out-of-sample error on a basketball season improved 8.8% with
  the parametric block bootstrap and 9.1% with the parametric bootstrap without blocks
  [mac2-unit-ragain-eb-pairwise]{2001}.

## Revisit if

- A source reports an out-of-sample comparison of per-pair shrinkage, a one-strength model and
  an opponent-blind rate on sparse tournament or card-game data.
- A source applies a joint player-and-strategy model or a selection model to card-game
  tournament pair data.
- A measured comparison of advanced-only against all-round pair estimates is found or run.
- A binomial version of a robust empirical-Bayes interval, or a coverage test of rating
  deviations on held-out results, appears.
- Another group replicates the StarCraft II results on a game with strategies fixed before
  play.
- The binary-data lack-of-fit test is published with sample-size results.
- The data owner runs any of the decisive experiments.

## Revisions

- 2026-12-21: first composition from the four specialist briefs.
- 2026-12-21, correction 1, after the adversarial read (`verification-checklist.md`, 18
  material and 26 minor items, all applied). Positions are preserved. Changes of substance: the
  per-pair baseline of the eight-data-set rating study is a rate shrunk toward one half with ten
  pseudo-games, not an unshrunk rate (source re-read; record extended); the opponent-blind
  comparison now gives both match orders; finding 4 is limited to point-identification and
  recovery guarantees and names the bounds that need no such assumption; log-likelihood gains
  for structure outside StarCraft II are stated; two contradictions added (18, 19); the one
  held-out interval check is cited; several quotations had dropped qualifiers restored. Three
  source records were extended from the fetched texts.
- 2026-12-21, correction 2, after the second adversarial read
  (`verification-checklist-round2.md`, one material and 15 minor items) and the isolated
  evaluation (`campaign-evaluation.md`), all applied. Positions are preserved. Changes of
  substance: the three variance estimators in finding 8 are named with their values, and the
  disconfirming entry that relied on one of them is corrected; StarCraft II is stated as
  contested, not as an exception; the sense of "sparse" that fits the setting is stated; finding
  4 is limited to what the low-rank and identified-set sources state, with the one-strength
  evidence separated; decision relevance now gives, for every option, what retaining the
  per-pair form would need and the next evidence, splits identified sets from bounds, and adds
  per-pair shrinkage toward a one-strength prediction as an option with no evidence found;
  disconfirming entries added per option; three scenarios expanded and a drift scenario added;
    contradiction 15 stated side by side.
- 2026-12-21, correction 3, after the third adversarial read
  (`verification-checklist-round3.md`, one material and 13 minor items) and the second isolated
  evaluation (`campaign-evaluation-round2.md`, approved with 8 minor items), all applied.
  Positions are preserved. Change of substance: finding 4 again covers one strength per unit,
  now citing what its sources state (guarantees for a fixed or a random homogeneous comparison
    graph); correction 2 had narrowed it further than the records support.
- 2026-12-21, correction 4, from the commissioning review's assessor: finding 3 now states that
  the tested opponent-blind form uses both units' overall rates and a non-chronological match
  order.
