---
description: "Comparison of outside approaches for three choices in advising a strategy from sparse public tournament results: how the field is modelled, which rule picks the strategy, and what a validation protocol scores. Read when weighing a change to any of the three, or when designing the measurements that would settle them."
type: brief
kind: research
content_type: campaign-parent
slug: metagame-advice-comparison-t1
research_method: /research-orchestrator
provenance: agent-synthesis
verification_status: attested
confidence: speculative
status: draft
updated: 2026-12-19
temporal_contract: re-engage-on-trigger
summary: |
  A non-recommending synthesis of six specialist briefs comparing 44 approach rows across
  three decisions: the field model, the decision rule and the validation protocol. It reports
  each approach's evidence by level, the conditions under which adopting or retaining an
  approach would be warranted, and the measurements a data owner could run. Of 110 source
  records written for the comparison, 102 were read from the source's text in whole or in
  named sections and 8 at abstract or search-result depth; the latter are marked.
key_findings:
  - "No fetched source applies a selection model, bounds, a reporting-delay correction, a winner's-curse correction, off-policy evaluation, risk-coverage reporting, vintage reconstruction or overfitting accounting to tournament strategy data and checks it against later outcomes. This is an absence in the sources read."
  - "Composed across briefs: where a correction or richer model was compared with a simpler baseline, the sources report results in both directions in the field, rule and hygiene facets; the disagreements are listed as contradictions and are not resolved."
  - "Composed here, beyond what the sources state: for an objective linear in uncertain win rates with fixed weights, or weights uncorrelated with the win rates, ranking by posterior means and averaging over a posterior coincide. They can differ when weights and win rates are correlated or when the statistic is a minimum or maximum across noisy items. No source read analyses a worst-pairing statistic."
  - "Choosing the top of several noisy estimates overstates its value by an amount that grows with the number of options and shrinks as they separate; the published sizes are for stylised cases and no source gives the size for tournament-scale data."
  - "Ordering strategies by mean win rate and by chance of a finish differed in one practitioner simulation, but its leaders were separated by less than the author treated as meaningful, and no source checks simulated finish chances against realised finishes for a card game."
  - "No source read gives the number of events needed to compare decision rules or forecasting methods. The worked cases are large (a narrow score interval over 25,165 games) or show a standard paired test over-rejecting at forty periods; one season of betting returns separated two models that accuracy barely separated."
  - "No source evaluates a window length or decay rate for strategy shares, and no source validates a model of which opposing strategies a competitor meets by round and record against observed pairings."
related:
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md, relationship: extends}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/specialists/observation-process.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/specialists/encounter-and-dynamics.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/specialists/choice-under-estimate-error.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/specialists/objective-and-strategic-response.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/specialists/decision-level-validation.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-advice-comparison-t1/specialists/validation-hygiene.md, relationship: depends-on}
---

# Comparison: field model, decision rule and validation for strategy advice from sparse public results

This synthesis joins six specialist briefs. It ranks no approach and recommends nothing. Each
approach's fuller native description, scenario traces and evidence table are in the brief named
for it under `specialists/`; this document carries the cross-facet joins, the contradictions and
the decision-relevance statements.

**The setting compared.** A competitor chooses one strategy for an upcoming event from public
tournament results that are incomplete, sparse per pairing and drawn from a changing metagame.
Three choices in building such advice are compared: how the opposing field is modelled, which
rule turns estimates into one pick, and what a validation protocol scores.

**Evidence levels.** Designed or advocated (described by its proposers); documented (a worked
or operated example); demonstrated (applied to data with the proposers' own check);
independently measured (evaluated by others against a known or later truth). A documentation
gap is unknown, not absence. An application in another field is not evidence that an approach
works on tournament data.

**Depth of reading.** 110 source records were written for this comparison. 102 were read from
the source's extracted text, in whole or in the sections each record names. Eight were read only as an abstract, a tool extract or search-result text. Seven of these are
cited here and carry `{confidence: search-summary}` or `{confidence: snippet}`; the eighth, a
paper on monitoring calibration, is not cited. One further record was read at abstract and
introduction only and is marked where cited. Composed statements carry
`{inferred: ...}` or `extends`.

**One source under several handles.** A single preprint on a card game's matchup table was
recorded separately as [mac1-obs-ramos-pokemon-provenance]{1012},
[mac1-field-ramos-pokemon-replicator]{1103}, [mac1-strat-pokemon-nash-lean]{1310} and
[mac1-dval-pokemon-nash]{1410}. It counts once as evidence. The same holds for one paper on
sequential forecaster comparison, [mac1-dval-choe-sequential]{1407} and
[mac1-hyg-choe-ramdas]{1511}, and for one paper on holdout reuse in multiclass benchmarks,
[mac1-choice-feldman-reuse]{1215} and [mac1-hyg-feldman-multiclass]{1505}.

**One self-reported in-domain source.** A single maintainer's public repository
[mac1-field-pokemon-meta-analyzer-repo]{1120} supplies most of the game-data results on share
dynamics and on opponents met. Its tests are its author's own and unreviewed. Wherever it
appears below it is a self-reported demonstration, never an independent measurement.

## Cross-facet findings

Every item joins results from more than one brief and is a composition of this synthesis.

1. **No application to tournament strategy advice with a later-outcome check by a party other
   than its author, in any facet.** No fetched source
   applies selection models, bounds, truncation estimators, nowcasts or data-driven sets to
   tournament composition; none applies a winner's-curse correction to selecting one strategy
   from tournament results; none applies off-policy evaluation, risk-coverage reporting,
   vintage evaluation or overfitting accounting to tournament or game data {inferred: aggregate
   of the "applied to game data" columns in the tables below}. In-domain sources exist for
   counting with stated limits [mac1-obs-magicmeta-methodology]{1005}, Day 1 to Day 2 tables
   [mac1-field-pto1-day2-conversion]{1106}, finish simulation
   [mac1-strat-worlds-deck-sim]{1312}[mac1-strat-metabreaker-faq]{1313}, equilibrium analysis
   [mac1-strat-hsreplay-gametheory]{1311}[mac1-strat-pokemon-nash-lean]{1310} and the
   repository above; none reports an out-of-sample check of advice against later results by a party other than its
   author. The repository's ledger of pre-stated claims (finding 7) is its author's own scoring.

2. **Simpler baselines against corrections: results in both directions.** In the field, rule
   and hygiene facets the sources report cases on each side {inferred: aggregate; the
   decision-level validation facet has no such comparison}. No single account of when each
   occurs is offered here; the underlying disagreements are contradictions 1, 2, 6, 8 and 14 below and stay unresolved.
   - *A correction failed, or did no better than the simpler version.* Under heterogeneity, interval coverage of
     one selection correction fell to 48.0% when the true selection rule differed from the
     assumed one [mac1-obs-almalik-copas]{1001}. A model without truncation adjustment (itself
     a Bayesian model, not a raw count) scored better near the present when delays changed
     [mac1-obs-hohle-nowcast]{1003}. A momentum rule did not beat no-change on one game's
     weekly deck shares [mac1-field-pokemon-meta-analyzer-repo]{1120}. Corrected estimators of
     a selected arm cut median bias from 0.61 to -0.18 yet had slightly higher median absolute
     error (0.65 and 0.64 against 0.61) [mac1-choice-akm-winners]{1202}.
   - *The uncorrected or unprotected version was badly wrong.* Uncorrected series carried about five times the
     error of most nowcasts {inferred: arithmetic on the "roughly 80%" reduction in
     [mac1-obs-wolffram-nowcast-hub]{1004}}. The naive predictor was worst in every situation
     in a batting-average test [mac1-choice-brown-batting-text]{1218}. A reused holdout
     reported over 63% accuracy with no signal [mac1-hyg-dwork-holdout]{1502}. Leakage errors
     affected 329 papers in 17 fields [mac1-hyg-kapoor-leakage]{1516}.
   - *A protection that mattered little in practice.* About 120 competitions showed "little to
     no signs of overfitting" from holdout reuse [mac1-hyg-roelofs-meta]{1504}.

3. **A published top-finisher subset and a post-cut field are two views of one filter.**
   Counting published top finishers over-represents decks that "convert well", by a
   practitioner's own statement and with no measured size
   [mac1-obs-magicmeta-methodology]{1005}. In official tables the positive changes in share
   between Day 1 and Day 2 sum to about 17.8, 13.5 and 5.0 percentage points at three events
   {inferred: arithmetic on the complete table rows in
   [mac1-field-pto3-day2-breakdown]{1111}[mac1-field-pto12-standard-review]{1108}[mac1-field-mc4-day2-breakdown]{1109};
   shares are rounded in the sources and the events differ in size, format and cut}. A count
   built from top finishers therefore resembles a late-stage field more than an entry field
   (`extends`: no source states this). Whether that is a distortion or the wanted quantity
   depends on which opponents the estimate is meant to describe.

4. **A finish objective depends on a field-by-stage model that is itself unvalidated.** The
   practitioner finish simulation builds its second-day field from first-day conversion
   [mac1-strat-worlds-deck-sim]{1312}. The repository's strategy-level pairing simulation
   "spreads decks ~1.2x further apart than reality" by its author's own test, and adding
   tiebreak modelling "did not improve the simulation"
   [mac1-field-pokemon-meta-analyzer-repo]{1120}. No source validates the opposing strategies
   met by round and record against observed pairings. {inferred: an attainment objective
   inherits the open question of the encounter model.}

5. **A set-valued field leads to choosing against a set.** Bounds on a share under declared
   missingness yield an identified set [mac1-obs-horowitz-manski-bounds]{1002}. Criteria for
   deciding over such a set are expected welfare under a subjective distribution, maximin and
   minimax regret [mac1-obs-manski-mmr]{1014}; a hybrid takes the worst case over the set and
   averages over estimation noise [mac1-choice-cms-plugin]{1203}. These criteria pursue
   different objectives and are not interchangeable (see contradiction 12). Bounds are
   non-smooth functions of the estimated parameter, the case in which plug-in and averaged
   rules can differ [mac1-choice-cms-plugin]{1203}. {inferred: adopting bounds for the field
   changes the decision-rule question as well as the field question.} For scale: with a
   quarter of entrants published and a 20% published share, the no-assumption bound on the
   entrant share is 0.05 to 0.80 {inferred: arithmetic on the bound in
   [mac1-obs-horowitz-manski-bounds]{1002}}.

6. **Abstention and its evaluation: what the sources read cover.** The formal foundation read
   for the risk-coverage trade-off covers only the noise-free case and lists the noisy case as
   open [mac1-choice-elyaniv-wiener]{1211}. Evaluation metrics for abstaining systems are
   demonstrated on image and medical classification only [mac1-dval-augrc-full]{1406}. One
   source makes "keep the baseline" a formal output of evaluation; it needed about 900, 400 or
   as few as 50 trajectories to change a policy depending on the bound used, the last with a
   bound that can miss its stated error rate [mac1-dval-hcpe-safe]{1409}. {inferred:
   aggregate; none of the three concerns tournament data.}

7. **Claimed-against-realised tracking bears on both the rule and the validation question.**
   The expected gap between a top pick's true value and its estimate is negative
   [mac1-choice-smith-winkler]{1200}. A method's developers compared estimates with paired
   re-tests of 167 experiments [mac1-choice-mudd-hybrid-shrinkage]{1213}. A public repository
   keeps a ledger of pre-stated claims scored later
   [mac1-field-pokemon-meta-analyzer-repo]{1120}. {inferred: one contradicted call is
   therefore not by itself evidence of a bad process; the average surprise over many calls,
   or a paired replication, is the diagnostic these sources point to.}

8. **Resampling the decision statistic covers one error source.** Resampling matchup cells and
   recomputing the output is described for equilibrium regret
   [mac1-strat-wellman-egta-survey]{1301} and was run on a card-game table
   [mac1-strat-pokemon-nash-lean]{1310}, whose authors list self-selection in result reporting
   as an unmodelled bias [mac1-dval-pokemon-nash]{1410}. {inferred: such resampling shows
   sensitivity to cell sampling error given the table, and is silent on who reports.}

9. **Sample requirements of table-based strategic methods against documented cell counts.**
   About 10³ samples per profile were needed for reasonably accurate dynamical rankings in
   simulated meta-games [mac1-strat-rowland-incomplete]{1303}; 1,097 samples per joint
   strategy would be needed for an equilibrium guarantee at ε = 0.05 and 95% confidence in one
   worked case [mac1-strat-tuyls-bounds]{1300}. One operating site reports 59% of the cells
   in its 90-day top-16 matchup matrix under 5 matches
   [mac1-obs-magicmeta-methodology]{1005}. {inferred: divergence between the stated requirements and one documented table's density. The
   requirement is a sufficient condition for a guarantee, so falling short of it does not show
   the output is wrong; and the site is one example.}

## The approaches compared

Each row points to the brief holding the native description. "Game data" means tournament, card-game, sport or betting data in a fetched source. The
evidence cells name the kind of evidence found. Where a cell does not use one of the four level
names, this synthesis reads it as follows: a proof, theorem or framework is designed; a
narrative illustration or operating practice is documented; a simulation, laboratory fit,
benchmark or single applied case by the proposers is demonstrated. The rows span the range found, from
counting what is published to models that estimate the filter, and from a point-estimate pick
to rules that decline to pick.

### Field model (briefs `observation-process`, `encounter-and-dynamics`)

| Approach | What it needs | Highest evidence level found | On game data |
|---|---|---|---|
| Count published records, state the limit | Labelled published standings; a rule for which events count | Documented [mac1-obs-magicmeta-methodology]{1005}; error against a full field not measured | Yes |
| Latest-window or decayed count | A window or decay value | Documented practice [mac1-field-smogon-usage-stats-code]{1112}; window choice untested for shares; trade-off only [mac1-field-gama-fading-windows]{1117} | Yes, unevaluated |
| Selection model for result-dependent availability | Estimates with standard errors; an assumed selection form | Independently measured in simulation [mac1-obs-almalik-copas]{1001}[mac1-obs-carter-bias-methods]{1006} | None found |
| Bounds under declared missingness | Observed fraction and the quantity's range | Demonstrated on survey and public-health data [mac1-obs-horowitz-manski-bounds]{1002}[mac1-obs-manski-molinari-covid]{1013} | None found |
| Truncation and survivorship estimators | Known truncation limits per record | Independently measured with known truth [mac1-obs-bryant-efron-petrosian]{1008}[mac1-obs-carhart-survivorship]{1007} | None found |
| Reporting-delay nowcast | Event date and availability date per record | Multi-team preregistered evaluation, partly independent [mac1-obs-wolffram-nowcast-hub]{1004} | None found |
| A set or scenarios in place of one forecast | A sample assumed drawn from one distribution, or a simulation model | Data-driven sets demonstrated by proposers on synthetic cases [mac1-obs-bgk-datadriven-sets]{1009}; scenario discovery designed, its case studies not read [mac1-obs-kwakkel-scenario-discovery]{1017} {confidence: abstract and introduction only} | None found |
| Opponents met by round and record | Pairing rule; strengths or matchup rates; shares | Player-level simulation [mac1-field-cseh-swiss-gambit]{1104}[mac1-field-sauer-swiss-pairing]{1105}; self-reported strategy-level simulation [mac1-field-pokemon-meta-analyzer-repo]{1120} | Chess players simulated; one card game |
| Day 1 to Day 2 composition tables | Deck labels on both days | Documented observations [mac1-field-pto1-day2-conversion]{1106}[mac1-field-mc4-day2-breakdown]{1109} | Yes |
| Choice-from-history and replicator rules | Matchup table, share series, a response rule | Self-reported held-out comparison [mac1-field-pokemon-meta-analyzer-repo]{1120}; three one-day calls [mac1-field-ramos-pokemon-replicator]{1103} | Yes |
| Switching-transition matrices | Share series only | Narrative illustration [mac1-field-chiba-brand-transitions]{1121} | No |
| Growth-advantage and compositional models | Counts per category per period | Retrospective evaluation with vintage reconstruction, by the authors [mac1-field-abousamra-variant-forecast]{1100} | No |
| Reweighting to a target population | Covariates per respondent and known target totals | One election with a later benchmark [mac1-field-wang-xbox-mrp]{1113} | No |
| Skill-weighted usage | A rating and deviation per player-game | Open code, unevaluated [mac1-field-smogon-usage-stats-code]{1112} | Yes, unevaluated |

### Decision rule (briefs `choice-under-estimate-error`, `objective-and-strategic-response`)

| Approach | What it needs | Highest evidence level found | On game data |
|---|---|---|---|
| Top point estimate | Estimates | Its optimism is proved [mac1-choice-smith-winkler]{1200} and simulated [mac1-choice-akm-winners]{1202} | Not found |
| Shrinkage to posterior means | A prior or a fitted prior across comparable items | Field test of prediction for all players [mac1-choice-brown-batting-text]{1218}; paired replications by method authors [mac1-choice-mudd-hybrid-shrinkage]{1213} | Baseball prediction only |
| Conditional and hybrid inference for the selected option | Estimates and their covariance | A simulation calibrated to one experiment's data [mac1-choice-akm-winners]{1202} | Not found |
| Risk averaged over input uncertainty | A joint distribution of the estimates | Asymptotic theorem and one illustration [mac1-choice-cms-plugin]{1203} | Not found |
| Probability of being best | Posterior draws | Documented in A/B practice [mac1-choice-kamalbasha-bayes-ab]{1204}; pathologies shown by worked example [mac1-choice-rucker-pscore]{1206} | Not found |
| Expected loss; probability of good selection within a tolerance | Draws; a tolerance | Advocated and in A/B use [mac1-choice-hayden-dirichlet-ab]{1205}[mac1-choice-eckman-pgs]{1208} | Not found |
| Tail risk (CVaR) and minimax regret | A scenario distribution and tail fraction; a declared set | Theory [mac1-choice-rockafellar-cvar-text]{1210}[mac1-choice-cms-plugin]{1203} | Not found |
| Abstention | A confidence score and threshold | Noise-free theory [mac1-choice-elyaniv-wiener]{1211} | Not found |
| Deferral by value of information | Cost and timing of new evidence | Framework with a hypothetical exemplar [mac1-choice-hall-enpvsi]{1212} | Not found |
| Presenting distributions with no single pick | A display | One incentivised experiment on a single uncertain quantity [mac1-choice-fernandes-uncertainty-displays]{1216} | Not found |
| Finish-attainment objective by event simulation | Matchup table, field by stage, event structure, payoff | Documented practitioner tools [mac1-strat-worlds-deck-sim]{1312}[mac1-strat-metabreaker-faq]{1313}; a standing-to-finish model measured in poker [mac1-strat-icm-validation]{1308} | Card games (no calibration found); poker |
| Crowd-avoiding expected return | True win chances and the crowd's pick fractions | Documented with input sensitivity [mac1-strat-clair-letscher]{1307} | Betting pools |
| Equilibrium of the matchup table | A square table including the remainder | Documented on two card games; in-window resampling [mac1-strat-hsreplay-gametheory]{1311}[mac1-strat-pokemon-nash-lean]{1310} | Card games, descriptive |
| Dynamical and response-graph ranking | Table, population size, ranking intensity | Simulated noisy meta-games [mac1-strat-rowland-incomplete]{1303} | No |
| Bounded-depth reasoning | A depth parameter and a step-0 rule | Laboratory fits [mac1-strat-camerer-ch]{1305}[mac1-strat-costa-gomes-levelk]{1306} | No |

### Validation protocol (briefs `decision-level-validation`, `validation-hygiene`)

| Approach | What it needs | Highest evidence level found | On game data |
|---|---|---|---|
| Decision scoring by payoff | A payoff reference and an observed outcome per decision | One season, one model pair [mac1-dval-walsh-betting]{1401} | Sport betting |
| Off-policy evaluation from logged choices | Known or estimated choice probabilities with support | Benchmarks with uniform logging [mac1-dval-dudik-dr]{1402} | No |
| Bounds under unobserved confounding | Nominal propensities and an assumed odds-ratio limit | Simulation, and policies learned from an observational study scored on a randomised trial [mac1-dval-kz18-robust]{1403} | No |
| Gate a change on a lower bound | Logged trajectories | Simulated tasks and one marketing data set [mac1-dval-hcpe-safe]{1409} | No |
| Forward scoring of orderings | A rank-probability matrix fixed before the event | Simulation and one tournament [mac1-dval-trps]{1404}; six rank metrics without intervals [mac1-dval-battleroyale-rank]{1405} | Sport; a video game |
| Risk-coverage reporting | Confidence scores and outcomes | Six classification benchmarks [mac1-dval-augrc-full]{1406} | No |
| Within-sample resampling | The table | One card-game window [mac1-dval-pokemon-nash]{1410} | Card game |
| Vintage evaluation | Dated snapshots of every input | One macroeconomic example [mac1-hyg-croushore-vintage]{1507} | No |
| Overfitting accounting across trials | The full list of configurations tried and their results | Synthetic demonstrations [mac1-hyg-bailey-pbo]{1500}[mac1-hyg-bailey-dsr]{1501} | No |
| Reusable holdout and leaderboard mechanisms | A holdout whose access is controlled and counted | Proofs, a synthetic experiment and a test on one competition's real submissions [mac1-hyg-dwork-holdout]{1502}[mac1-hyg-blum-ladder]{1503}; a study of about 120 competitions sharing an author with both mechanisms [mac1-hyg-roelofs-meta]{1504} | No |
| Paired accuracy tests | A loss-difference series; a variance estimator | Simulated size at 40 and 120 periods [mac1-hyg-coroneo-iacone]{1508}; one football application [mac1-hyg-csurilla-uefa]{1520} | Football |
| Anytime-valid comparison | Bounded scores, one-step-ahead forecasts | 25,165 baseball games [mac1-hyg-choe-ramdas]{1511} | Baseball |
| Synthetic ground truth | A generative model | Computational correctness only [mac1-hyg-talts-sbc]{1514} | No |
| Negative controls, permutation baselines, leakage audits | A control unaffected by the factor; dated inputs | Third-party re-analyses of published work [mac1-hyg-kapoor-leakage]{1516} | No |
| Sealed protocols and preregistration | A dated plan and sealing rule | Observational comparison [mac1-hyg-scheel-regreports]{1518}; adherence audit [mac1-hyg-claesen-prereg]{1519} | No |

## Scenarios across the three choices

Each scenario joins what the briefs trace separately; none predicts an outcome. Where a choice
has no trace, no source read speaks to it.

- **A thin pairing.** *Field and estimates:* counting suppresses or bands thin cells
  [mac1-obs-magicmeta-methodology]{1005}; one live tool holds thin cells near 50% with a
  Beta(8, 8) prior [mac1-strat-metabreaker-faq]{1313}. *Rule:* under shrinkage a favourable
  thin record moves toward the prior more than a well-measured rival, which can change the
  ranking when precision differs across options [mac1-choice-smith-winkler]{1200}; in the
  two-option normal case a probability of being better favours "the treatment with the greater
  point estimate ... regardless of the variances" [mac1-choice-rucker-pscore]{1206}.
  *Validation:* no source read addresses scoring a thin cell's contribution.
- **A new strategy after a release.** *Field:* a count shows nothing until a list is
  published; growth models are least accurate while a category is emerging
  [mac1-field-abousamra-variant-forecast]{1100}; a choice-from-history rule lost explanatory
  power right after large changes [mac1-field-zuparic-hearthstone-choice]{1102}.
  *Validation:* newcomers with default ratings produced ties that distorted a rank correlation early [mac1-dval-battleroyale-rank]{1405}.
- **A ban.** *Field:* no fetched source analyses a ban's effect on shares; the nearest are
  rotation and patch studies
  [mac1-field-zuparic-hearthstone-choice]{1102}[mac1-field-zhang-patch-disruptions]{1116}.
  Reporting delays were not stable across regime changes in other fields
  [mac1-obs-hohle-nowcast]{1003}[mac1-obs-sangari-cyber-delay]{1011}. *Rule:* one preprint
  names "what if a card is banned?" as an analysis its framework could support and reports
  none [mac1-field-ramos-pokemon-replicator]{1103}. *Validation:* an overfitting estimate
  cannot see a structural break outside its data [mac1-hyg-bailey-pbo]{1500}.
- **A label hiding two builds, or labels revised later.** Practitioners tag a label with a
  stated rule when it covers two builds [mac1-field-pto3-day1-breakdown]{1110}; a label
  correction moved one conversion cell from absent to 100%
  [mac1-field-pto1-day2-conversion]{1106}. Scoring a past forecast with information dated
  after it is temporal leakage by one taxonomy [mac1-hyg-kapoor-leakage]{1516}; the vintage
  source studies numeric revisions, not relabelling, so the size for label revisions is
  unknown (`extends`).
- **The field shifts before the event.** One week after a deck dominated two events its Day 1 share fell from 34.3% to 23.8% while a
  counter-deck rose from 8.2% to 24.5% {inferred: the earlier shares are from the combined table
  for the first two events and the later shares from the third event's report, which itself
  describes the earlier weekend}
  [mac1-field-pto12-standard-review]{1108}[mac1-field-pto3-day1-breakdown]{1110}. On one
  game's weekly shares a replicator rule beat no-change by 20 log-likelihood over 17,123
  held-out players, which its author calls real but "only visible above 0.5% share", while a
  momentum rule did no better than no-change [mac1-field-pokemon-meta-analyzer-repo]{1120}.
  A nowcast estimates the present, not the later, composition {inferred: from the
  definitions in [mac1-obs-hohle-nowcast]{1003}}.
- **A local field differing from online results.** *Field:* reweighting needs covariates for
  both the sample and the target [mac1-field-arletti-online-polls]{1114}; no fetched source
  quantifies the online-to-local difference for a card game. *Rule and validation:* no source
  read addresses choosing or validating against a field other than the one sampled.
- **A call later contradicted.** The expected post-decision surprise of a top pick is negative
  [mac1-choice-smith-winkler]{1200}. In one tournament a rank-probability score and log loss
  ordered the two best predictions differently [mac1-dval-trps]{1404}. A one-step directional
  call failed within a day because a counter-deck rose
  [mac1-field-ramos-pokemon-replicator]{1103}. An overfitting estimate reproduces a
  development winner falling below the median out of sample on pure noise, and cannot see a
  break outside its data [mac1-hyg-bailey-pbo]{1500}. {inferred: a reversal of a
  development-chosen setting on confirmation data therefore has two readings, selection noise
  or a regime change, which these sources do not separate without further data.}

## Contradictions

Positions stand side by side; none is resolved here. The first list holds pairs of sources that disagree or that qualify one another. The second
holds qualifications a single source makes of its own result, kept apart so they do not pass
for disagreements.

### Between sources

1. **Do corrections for result-dependent availability help?** In one simulation with known truth, with no heterogeneity and only significant results published, two newer estimators did 4% to 15% worse on error than a selection model, and the
   authors conclude selection methods are better used for sensitivity analysis than for a
   single adjusted estimate [mac1-obs-mcshane2016]{1000}. Another simulation found no method
   "consistently outperformed all others" [mac1-obs-carter-bias-methods]{1006}. A real-world
   benchmark, which takes preregistered replications to be free of bias as its own premise,
   reports corrections that "do not substantively improve" agreement with them
   [mac1-obs-kvarven-rrr]{1018} {confidence: search-summary}. Relationship: `tension`
   (simulation under an assumed mechanism against a real-world benchmark read at abstract
   depth).
2. **Do trend or growth models forecast shares better than a recent count?** In virus-variant
   data at a 30-day lead a growth model's median error was 0.7% against 2.0% for a seven-day
   average in one country [mac1-field-abousamra-variant-forecast]{1100}. In deck-share data a
   momentum rule "collapses to inertia" [mac1-field-pokemon-meta-analyzer-repo]{1120}.
   Relationship: `tension`; populations, horizons, baselines and scoring differ.
3. **Does a competitor's record change which opponents are met?** Yes at player level: "a
   weaker performance generally leads to weaker opponents"
   [mac1-field-cseh-swiss-gambit]{1104}. At deck level one repository's fitted schedule correction "is a null result" because "Swiss pairs
   everyone into much the same field" [mac1-field-pokemon-meta-analyzer-repo]{1120}. Relationship:
   `incommensurable` (player strength against deck mix). The repository's own two statements on
   this are in the single-source list below.
4. **Does a Bayesian estimate need a selection correction?** Choosing by highest posterior
   mean gives no expected disappointment [mac1-choice-smith-winkler]{1200}. With a fitted
   normal prior that does not match the distribution of true effects, bias remains
   [mac1-choice-akm-winners]{1202}; a platform paper says the no-adjustment view holds "only
   under certain" assumptions [mac1-choice-mudd-hybrid-shrinkage]{1213}. Relationship:
   `qualifies`; {contested: how far fitted priors are adequate in practice}.
5. **Is probability of being best a sound metric?** Advocated for business users, reported
   with expected loss [mac1-choice-kamalbasha-bayes-ab]{1204}. Described as misleading without
   magnitude and uncertainty
   [mac1-choice-rucker-pscore]{1206}[mac1-choice-mbuagbaw-sucra]{1207}[mac1-choice-hayden-dirichlet-ab]{1205}.
   Relationship: `tension`.
6. **Is reusing a holdout dangerous?** A reused standard holdout reported over 63% accuracy
   with no signal in a synthetic experiment [mac1-hyg-dwork-holdout]{1502}. Real competitions
   showed little overfitting, with exceptions for small test sets and non-i.i.d. splits
   [mac1-hyg-roelofs-meta]{1504}[mac1-hyg-feldman-multiclass]{1505}. Relationship: `tension`
   (worst-case and synthetic against empirical).
7. **Is calibration decision-relevant?** A calibration-selected model returned more than an
   accuracy-selected one over one betting season, a difference that "disappeared in the
   second half of the season" when the two placed almost identical bets
   [mac1-dval-walsh-betting]{1401}. A calibration error of 0.2 caused zero payoff loss for a
   threshold decision [mac1-dval-huwu-cdl]{1408}. Relationship: `incommensurable` (a criterion comparison in one season against a theoretical loss bound).
8. **Do nowcast corrections beat no correction?** Most methods removed "roughly 80%" of the
   uncorrected series' error [mac1-obs-wolffram-nowcast-hub]{1004}. A model without truncation
   adjustment scored better near the present when delays changed; that comparator was a
   Bayesian model, not a raw count [mac1-obs-hohle-nowcast]{1003}. Relationship:
   `incommensurable` (different baselines and scores; stable against changing delays).
9. **Do past results drive choice?** A rule weighted by previous frequency and win rate
   "explains approximately 20%" of one game's field
   [mac1-field-zuparic-hearthstone-choice]{1102}; practitioners describe counter-picking
   [mac1-field-pto3-day1-breakdown]{1110}. A thesis finds the correlation of win rate with
   pick rate "relatively weak to moderate" [mac1-field-metsamaa-dota-pickrate]{1115}; a
   held-out gain for a response rule over no-change exists but is small
   [mac1-field-pokemon-meta-analyzer-repo]{1120}. Relationship: `incommensurable` between the information-share result and the pick-rate
   thesis (an information share is not forecast skill); the repository's small held-out gain
   `qualifies` the practitioner accounts of counter-picking.
10. **Is conversion informative?** One report's author reads conversion above the baseline as
    a performance signal [mac1-field-pto1-day2-conversion]{1106}. A different author calls it
    "a muddy statistic" and prefers win rate
    [mac1-field-mc4-day2-breakdown]{1109}[mac1-field-pto3-day2-breakdown]{1111}.
    Relationship: `tension`.
11. **Is a standing-to-finish model accurate?** It beat a baseline on 33,478 players yet
    underestimated large stacks and overestimated short ones, agreeing with one earlier study
    on large stacks and with another on small ones [mac1-strat-icm-validation]{1308}. Exact
    three-player calculation under equal skill shows it "inadequate"
    [mac1-strat-icm-gamblers-ruin]{1309}. Relationship: `qualifies` (aggregate error against
    exact elimination probabilities).
12. **Robust optimisation against a data-built set, and minimax regret over an identified
    set.** The first optimises against the worst case in the set
    [mac1-obs-bgk-datadriven-sets]{1009}; the second minimises the worst distance from the
    best action [mac1-obs-manski-mmr]{1014}. Relationship: `incommensurable` (different
    objectives).
13. **Do professionals play minimax?** Penalty-kick data are consistent with it
    [mac1-strat-palacios-minimax]{1314}; laboratory re-analysis and replication find
    departures [mac1-strat-wooders-experience]{1316}[mac1-strat-levitt-list-reiley]{1315}.
    All three {confidence: search-summary}. Relationship: `tension`.
14. **Does estimation noise defeat elaborate methods?** Shrinkage beat the naive predictor in
    batting prediction [mac1-choice-brown-batting-text]{1218}. Fourteen portfolio models were
    not consistently better than equal weights out of sample
    [mac1-choice-demiguel-naive]{1217} {confidence: search-summary}. Relationship: `incommensurable` (prediction accuracy per unit against out-of-sample performance of an optimised allocation).
15. **Trial counts in overfitting accounting.** Hiding trials "will lead to an underestimation of
    the overfit", so every trial is to be reported [mac1-hyg-bailey-pbo]{1500}. A companion paper by
    overlapping authors advises that tests be "carefully planned in advance, so as to avoid running
    an unnecessarily large number of trials" [mac1-hyg-bailey-dsr]{1501}. Relationship: `qualifies`;
    as recorded the two are complementary requirements (report all, plan few), not a disagreement.
16. **Which rank measure?** One comparison judged a top-weighted gain measure the most reliable of six on a video game [mac1-dval-battleroyale-rank]{1405}; another source
    proposes a tie-aware weighted correlation as the remedy for unweighted rank correlation
    [mac1-dval-vigna-weighted-tau]{1411}. Relationship: `qualifies`; no common comparison
    exists.
17. **Value of preregistration.** Registered reports showed 44% positive results against 96%
    [mac1-hyg-scheel-regreports]{1518}; of 27 preregistered studies 24 had an undisclosed
    deviation [mac1-hyg-claesen-prereg]{1519}. Relationship: `incommensurable` (publication
    outcomes against adherence).
No pair was found that is incompatible within one shared frame, so no relationship is marked
`contradicts`; each pair either differs in population, baseline, score or objective, states
complementary requirements (item 15), or is an evaluative disagreement about one statistic
tagged `tension` (items 5 and 10).

### Qualifications within one source

- **Equilibrium of a noisy matchup table.** A three-deck core appeared in 96.5% to 98.3% of
  resampled equilibria; the exact support was recovered in 2.1%
  [mac1-strat-pokemon-nash-lean]{1310}.
- **Plug-in rules.** Asymptotically equivalent to the averaged rule when risk is fully
  differentiable in the estimated parameter; not when it is only directionally differentiable
  [mac1-choice-cms-plugin]{1203}.
- **Vintage.** Long-sample error statistics were insensitive (2.38 against 2.40) while
  forecasts for isolated periods "can diverge" [mac1-hyg-croushore-vintage]{1507}.
- **Anytime validity and power.** E-values stayed valid under optional stopping and agreed
  with classical tests in one case study; the t-test "generally achieves a higher power"
  [mac1-hyg-henzi-ziegel]{1510}.
- **Survivorship correction.** It moved estimates toward the full sample in multiple
  regressions but not in simple ones [mac1-obs-carhart-survivorship]{1007}.
- **Which score orders tournament predictions.** In one tournament log loss "swaps the order of
  the two best predictions" relative to a rank-probability score [mac1-dval-trps]{1404}; no source
  adjudicates which order better predicts decisions.
- **Opponents met at deck level.** One repository's method note says "late-round opponents skew
  toward whatever is doing well", while its fitted schedule correction "is a null result" and its
  cut comparison "changes little" after adjusting for opponent mix, with three decks moving
  significantly [mac1-field-pokemon-meta-analyzer-repo]{1120}.

## Disconfirming analysis

Searches run across the source records before the load-bearing statements above.

- *"No tournament application with a later-outcome check."* Looked for counter-examples in
  every brief. Nearest: three one-day directional calls, two of which held
  [mac1-field-ramos-pokemon-replicator]{1103}; a self-reported held-out weekly comparison of
  share rules [mac1-field-pokemon-meta-analyzer-repo]{1120}; a standing-to-finish model
  measured against poker outcomes [mac1-strat-icm-validation]{1308}; a betting-return
  comparison over one basketball season [mac1-dval-walsh-betting]{1401}; forecaster
  comparison on baseball [mac1-hyg-choe-ramdas]{1511}. None evaluates strategy advice from a
  matchup table and field against later tournament results. The statement stands as an
  absence in the sources read.
- *"Simpler baselines against corrections go both ways."* Looked for a facet with results in
  one direction only. The decision-level validation brief has no correction-against-baseline
  comparison, so the statement is limited to three facets. Within the field facet the
  game-data evidence is from one self-reported source and itself points both ways (a
  replicator rule beat no-change; a momentum rule did not)
  [mac1-field-pokemon-meta-analyzer-repo]{1120}.
- *"A top-finisher count resembles a late-stage field."* Against: the Day 1 to Day 2 change
  was about five points at one of three events {inferred: arithmetic on
  [mac1-field-mc4-day2-breakdown]{1109}}, and the repository's cut-against-Swiss comparison
  "changes little" after adjusting for opponent mix, with three decks moving significantly
  [mac1-field-pokemon-meta-analyzer-repo]{1120}. The size of the resemblance is unmeasured.
- *"Table-based methods need more samples than a documented table holds."* Against: a card-game equilibrium's three-deck core was stable under resampling
  [mac1-strat-pokemon-nash-lean]{1310}; and {inferred: the sample requirement is a sufficient
  condition for a guarantee, not a necessary one}. The
  statement holds for guarantees, not for every use of the output.
- *"Averaging over a posterior equals ranking by posterior means under linear utility."*
  Supporting: one decision framework takes the option that "maximises net benefit ... for the
  expected mean" of the uncertain parameters [mac1-choice-hall-enpvsi]{1212}; where risk is
  fully differentiable "the plug-in and Bayes rules are asymptotically equivalent"
  [mac1-choice-cms-plugin]{1203}. Against: that equivalence is asymptotic; numerical
  experiments reported through the same paper found plug-in rules "may perform poorly under
  finite-sample minimax regret criteria" [mac1-choice-cms-plugin]{1203}; and no source read
  treats a product of uncertain shares and uncertain win rates, or a minimum across pairings.
  The statement holds for the linear part with fixed or uncorrelated weights and is open for
  the rest.
- *"Mean-performance and finish-attainment orderings differ."* Supporting: win rate against
  the field and event-win chance ranked different decks first
  [mac1-strat-worlds-deck-sim]{1312}. Against: the top four event-win chances differed by
  "less than a 0.17%" and the author reads it as no clear winner
  [mac1-strat-worlds-deck-sim]{1312}; computed expected returns were "less reliable" than the
  relative quality of picks in the pool study [mac1-strat-clair-letscher]{1307}. One
  practitioner example; decision value unmeasured.
- *"No source gives the number of events needed to compare rules or methods."* Nearest
  evidence on resolution: a 95% sequence of (-0.00265, -0.00062) for a Brier difference over
  25,165 games, with no statement of when it first excluded zero
  [mac1-hyg-choe-ramdas]{1511}; actual size of 7.7% to 19.6% at a nominal 5% with 40 periods
  [mac1-hyg-coroneo-iacone]{1508}; true strength beat a flat prediction in 85% of simulated
  8-team events on a rank score [mac1-dval-trps]{1404}. In the other direction, two models
  under half a point apart in accuracy differed by tens of points of return in one season,
  the gap arising in its first half [mac1-dval-walsh-betting]{1401}. The absence stands.
- *"A last-window count misleads when the field responds."* Supporting and opposing
  instances are in contradictions 2 and 9 and the field-shift scenario; neither direction is
  settled for game data.

## Decision relevance

Non-recommending. For each choice: the evidence by level, what would have to hold for an
alternative to be warranted, what retaining the incumbent approach would need, how the
evidence stands against the commission's hypothesis, and the next evidence that would settle
it.

**Status of the conditions.** No source states a condition for this setting. Every "would
have to hold" and "would need" statement below is composed by this synthesis from the
evidence cited beside it {inferred: aggregate}; a citation there marks the evidence the
condition is built on, not a source asserting the condition. "Changes the pick" means the
recommended strategy differs; no threshold for a material difference is supplied by any
source.

### How the field is modelled

*Incumbent approach considered:* a recency-weighted count of published lists.

**Evidence by level** (selected rows; the table above is the complete list).
- Designed or advocated: scenario discovery [mac1-obs-kwakkel-scenario-discovery]{1017}
  {confidence: abstract and introduction only}; the
  memory-against-forgetting trade-off for windows and fading factors
  [mac1-field-gama-fading-windows]{1117}.
- Documented: counting with named limits, including top-finisher over-representation
  [mac1-obs-magicmeta-methodology]{1005}; weekly and monthly window practices and
  skill-weighted usage in open code [mac1-field-smogon-usage-stats-code]{1112}; Day 1 to Day
  2 tables [mac1-field-pto1-day2-conversion]{1106}[mac1-field-pto3-day2-breakdown]{1111}.
- Demonstrated: bounds on survey and public-health data
  [mac1-obs-horowitz-manski-bounds]{1002}[mac1-obs-manski-molinari-covid]{1013}; data-driven
  sets on synthetic cases [mac1-obs-bgk-datadriven-sets]{1009}; growth-advantage forecasts
  against a seven-day average in virus data [mac1-field-abousamra-variant-forecast]{1100};
  reweighting in one election [mac1-field-wang-xbox-mrp]{1113}; self-reported share-rule and
  pairing-simulation tests on one card game [mac1-field-pokemon-meta-analyzer-repo]{1120}.
- Independently measured, in other fields: selection corrections in simulation, where
  results depended on the assumed mechanism
  [mac1-obs-almalik-copas]{1001}[mac1-obs-carter-bias-methods]{1006}; truncation and
  survivorship estimators against known truth
  [mac1-obs-bryant-efron-petrosian]{1008}[mac1-obs-carhart-survivorship]{1007}; delay
  correction against later truth, partly independent [mac1-obs-wolffram-nowcast-hub]{1004}.
  On tournament data: none found for any approach, the count included.

**What would have to hold for an alternative to be warranted.**
- A selection model: publication depends on results through a mechanism expressible with few
  parameters; enough published units exist; and sensitivity across plausible mechanisms
  changes the pick or the stated uncertainty, since a one-mechanism answer was fragile
  [mac1-obs-almalik-copas]{1001}[mac1-obs-mcshane2016]{1000}.
- A truncation estimator: the publication threshold is known for every recorded unit; an
  understated threshold produced spurious dependence in a known-truth test
  [mac1-obs-bryant-efron-petrosian]{1008}.
- Bounds: the number of entrants without a published list is knowable or boundable, and the
  bound, with whatever narrowing assumptions can be defended, still separates the candidate
  picks; widths of about 0.46 to 0.64 were reported even with assumptions when the observed
  fraction was small [mac1-obs-manski-molinari-covid]{1013}.
- A set or scenarios: there is a way to size the set and a rule for choosing against it. The
  data-driven construction assumes one distribution with no filter on what is seen, and its authors "cannot prove" the guarantee for a set chosen by cross-validation [mac1-obs-bgk-datadriven-sets]{1009}.
- A delay model: records carry both event and availability dates and delays are stable over
  the window or a change is handled [mac1-obs-hohle-nowcast]{1003}. Weighting recent results
  more heavily raises the weight on the records most likely to be incomplete {inferred: from
  the downward bias of recent counts in [mac1-obs-wolffram-nowcast-hub]{1004}}.
- A dynamics model: it beats the window counts tested, at the horizon of interest, on
  tournament data rebuilt as of each origin, including origins near releases, where errors
  concentrated in the virus study [mac1-field-abousamra-variant-forecast]{1100}; and it
  handles categories with no history.
- A field by round and record: observed opposing strategies, grouped by round and record,
  are predicted better by a record-conditional share than by an event-wide share, beyond
  event-to-event spread. The self-reported tests of one repository point against a large effect at deck level (a
  schedule correction that "is a null result"; a cut comparison that "changes little" after
  adjusting for opponent mix, with three decks moving significantly), while its own method note
  says "late-round opponents skew toward whatever is doing well"
  [mac1-field-pokemon-meta-analyzer-repo]{1120}.
- Reweighting: publication depends on finish only through observable covariates; the poll
  literature states the condition and says methods for non-ignorable selection are lacking
  [mac1-field-arletti-online-polls]{1114}.
- Skill weighting: a rating exists for the players behind published lists and weighted
  shares predict later shares or results better than unweighted ones. The open code contains
  no such evaluation [mac1-field-smogon-usage-stats-code]{1112}, and a related skill measure
  failed its author's own reliability audit [mac1-field-pokemon-meta-analyzer-repo]{1120}.

**What retaining a recency-weighted published-list count would need.** Evidence that
published-subset shares and full-field shares lead to the same pick, or that the pick does
not change across plausible selection strengths and bound endpoints; evidence that the
window or decay in use is not beaten by values chosen on earlier data; and a stated limit
that names the filter, as the documented practice does
[mac1-obs-magicmeta-methodology]{1005}. No source read validates a recency-weighted count of
published lists as a forecast of the field met.

**How the evidence stands against the commissioned hypothesis.** The hypothesis has two
parts: that a published-list field is materially distorted when publication depends on results
or arrives late, and that a correction or bound is workable with public data. The assessment
below is composed here {inferred: aggregate of this section and cross-facet finding 3}.
- *Distortion.* No source measures a published-list count against a full field. The nearest
  measured analogue is the change in composition across a record cut: about 5 to 18 points of
  share at three events (cross-facet finding 3). One self-reported comparison bears on it indirectly: the gap between a deck's cut and Swiss
  win rates "changes little" when adjusted for the cut's opponent mix, with three decks moving
  significantly [mac1-field-pokemon-meta-analyzer-repo]{1120}. That measures how much the change
  of opponents moves win rates, not how far shares differ. Delay in publication is unmeasured for
  tournament results in the sources read.
- *Workability of the publication and delay corrections.* A selection model needs an assumed
  mechanism and was fragile to it [mac1-obs-almalik-copas]{1001}. Bounds need the count of
  entrants without a published list. Official reports of some events state entrant totals
  and the full first-day composition
  [mac1-field-pto3-day2-breakdown]{1111}[mac1-field-mc4-day2-breakdown]{1109}, while one site
  notes that some online events "publish the top finishers rather than the whole field"
  [mac1-obs-magicmeta-methodology]{1005}; so the count exists for some event types and not
  others. Where the published fraction is small the bound is wide: it spans 0.05 to 0.80, a width of
  0.75, in the illustration above; and in another field bounds were still 0.46 to 0.64 wide
  after assumptions were added [mac1-obs-manski-molinari-covid]{1013}. A delay correction needs availability dates, which
  no source read records for tournament results.
- *The other alternatives* (share dynamics, a field by round and record) need share series and labelled pairings, which some events publish; their open question is
  forecast skill.
- *Status.* Neither part is established or refuted by the sources read. The commission's
  alternative branch, that retention with a stated limit is supported if no workable
  correction exists, is not reached either: workability is unshown, not shown to be absent.
  This agrees with the commissioner's expectation that the choice needs a measurement on the
  data owner's own data.

**Next evidence that would settle it.** Experiments F1 to F6 below cover publication against
finish, opponents met, share forecasting and window choice, sensitivity of the pick, delay,
and skill or target weighting. No design is offered for sizing a set or scenario list; that
remains question 19.

### Which rule picks the strategy

*Incumbent approach considered:* two leaders, one on expected performance against the
estimated field and one on the best worst pairing.

**Evidence by level** (selected rows; the table above is the complete list).
- Designed or advocated: optimism of the top estimate is proved
  [mac1-choice-smith-winkler]{1200}; averaged-risk rules asymptotically optimal in the
  settings treated [mac1-choice-cms-plugin]{1203}; tail risk
  [mac1-choice-rockafellar-cvar-text]{1210}; abstention in the noise-free case
  [mac1-choice-elyaniv-wiener]{1211}; deferral [mac1-choice-hall-enpvsi]{1212}; a
  rank-attainment objective in contest theory, by analogy only
  [mac1-strat-seel-strack-wp]{1304}.
- Documented: probability of best and expected loss in A/B practice
  [mac1-choice-kamalbasha-bayes-ab]{1204}[mac1-choice-hayden-dirichlet-ab]{1205}; finish simulations for card events
  [mac1-strat-worlds-deck-sim]{1312}[mac1-strat-metabreaker-faq]{1313}; equilibrium analyses
  of two card-game tables
  [mac1-strat-hsreplay-gametheory]{1311}[mac1-strat-pokemon-nash-lean]{1310}.
- Demonstrated: a simulation of the optimism and of conditional corrections
  [mac1-choice-akm-winners]{1202}; shrinkage against the naive predictor in baseball
  [mac1-choice-brown-batting-text]{1218}; distribution displays in one incentivised experiment
  [mac1-choice-fernandes-uncertainty-displays]{1216}.
- Independently measured, in other fields: a standing-to-finish model against realised poker
  outcomes [mac1-strat-icm-validation]{1308} {inferred: placed at this level because the study
  tests an existing model against outcomes; the source record does not name the model's
  originator}. The batting field test stays at demonstrated because its record does not say
  which of the tested predictors its author proposed. The poker study measures the model's accuracy, not the quality of choices made with it. On choice quality for
  tournament-like data: none found for any rule. No source read evaluates a worst-pairing floor; the nearest are an equilibrium's defensive reading
  [mac1-strat-hsreplay-gametheory]{1311} and a stated win rate the most-played deck would
  need against unmodelled archetypes to reach 50% overall
  [mac1-strat-pokemon-nash-lean]{1310}.

**Does averaging over input uncertainty change the pick when utility is linear in win rate?**
What the sources state: one framework decides on the expected mean of the uncertain
parameters [mac1-choice-hall-enpvsi]{1212}; where risk is fully differentiable in the
estimated parameter, plug-in and averaged rules are asymptotically equivalent, and where it
is only directionally differentiable they can differ [mac1-choice-cms-plugin]{1203}; ranking
by raw estimates and by posterior means can differ when the ratio of estimate variance to
prior variance differs across options [mac1-choice-smith-winkler]{1200}. What follows is
composed here and is `extends`:
- For a statistic that is a weighted sum of win rates with fixed weights, the average over a
  posterior equals the statistic at the posterior means, so the two rules give one ranking.
  An average over a bootstrap distribution reproduces, in expectation, the statistic at the raw
  estimates. So
  a rule that plugs in posterior means already equals the posterior-averaged rule, and a rule
  that plugs in raw estimates equals the bootstrap-averaged one; the two pairs differ from each
  other only through shrinkage.
- If the weights are also uncertain, the same holds when weights and win rates are
  uncorrelated (independence is one such case); otherwise a covariance term enters, and it
  matters for the ranking if it differs across options. Shares and win rates estimated from the
  same result-filtered records need not be uncorrelated.
- For a minimum across pairings the two differ. Taken over raw unbiased estimates, the
  minimum tends to read below the true minimum, the mirror of the proved maximum case. Taken
  over posterior means, it sits at or above the posterior expectation of the minimum.
So three checks bear on a given rule: whether its inputs are posterior means; whether its weights are uncorrelated with its win rates; and whether any component is a minimum or maximum
across noisy items. The sources prove only the maximum case and the smooth case.

**What would have to hold for an alternative to be warranted.**
- A correction for optimism, or shrinkage across options: at the actual number of options and
  spread of sample sizes, the claimed value or the pick differs from the point-estimate
  leader. Published sizes are 0.85, 1.03 and 1.54 standard deviations at three, four and ten
  equal options, falling to 0.21 at a separation of 2.0 for three
  [mac1-choice-smith-winkler]{1200}[mac1-choice-smith-winkler-erratum]{1201}; or a
  claimed-against-realised record shows persistent negative surprise.
- A tail, regret or attainment objective: the competitor's objective is not expected
  performance. {inferred: these rules optimise a different quantity; they are not better
  estimates of expected performance.} For attainment, the payoff must depend on a rank or cut
  in a way mean win rate does not capture [mac1-strat-seel-strack-wp]{1304}; the event
  structure and field by stage must be known well enough that the two orderings differ by
  more than input-driven variation [mac1-strat-clair-letscher]{1307}; and simulated finish
  chances must match realised conversion out of sample, which no source read shows for a card
  game [mac1-strat-worlds-deck-sim]{1312}.
- Probability of best: reported with magnitude and intervals, since in the two-option normal
  case it follows the point estimate regardless of the variances
  [mac1-choice-rucker-pscore]{1206}.
- Abstention or deferral: the competitor accepts calls that decline or wait below an evidence
  threshold; the noisy-case theory was listed as open [mac1-choice-elyaniv-wiener]{1211}, and
  the deferral framework read concerns commissioned studies, not evidence that arrives on its
  own schedule [mac1-choice-hall-enpvsi]{1212}.
- Presenting trade-offs with no pick: readers of a multi-option display choose at least as
  well as with a single pick. The one experiment read has a single uncertain quantity and a
  known cost structure [mac1-choice-fernandes-uncertainty-displays]{1216}; no source measures
  a multi-option scorecard.
- A strategic-response method: the field moves before the event in the way the method predicts (untested for card
  tournaments); its output is stable at the available sample
  sizes (exact support recovered in 2.1% of resamples in one example
  [mac1-strat-pokemon-nash-lean]{1310}); and the treatment of the unmodelled remainder does
  not drive the answer. In one analysis a first run that omitted the remainder gave most weight to a deck that is
  "second-to-worst" against the omitted decks; with the remainder included that deck was still
  among the most underplayed [mac1-strat-hsreplay-gametheory]{1311}.

**What retaining the two-leader rule would need.** Few options relative to their separation
[mac1-choice-smith-winkler-erratum]{1201}; comparable precision across options, or inputs that are already posterior means under a prior
that fits the spread of true values, so the ranking is stable
[mac1-choice-smith-winkler]{1200}[mac1-choice-akm-winners]{1202}; claimed values shown with intervals
[mac1-choice-rucker-pscore]{1206}; if the competitor's payoff depends on a finish and not on mean win rate, the
expected-performance and finish orderings naming the same leader for the events of interest
(if the payoff is mean win rate, a differing finish ordering does not bear on the rule); the pair of leaders unchanged in most joint
resamples of cells and shares; and, for the worst-pairing statistic, a check of how far a
minimum over thin cells departs from its expectation over the inputs, with uncertainty
carried through the minimum. One card-game analysis did the analogous step for an
equilibrium by a separate resampling, while noting that its cell intervals "are not
propagated through" the optimisation itself [mac1-strat-pokemon-nash-lean]{1310}.

**How the evidence stands against the commissioned hypothesis and question.** The
commission's hypothesis is that ranking by point estimates is optimistic in a way some
alternative handles better for a one-event choice; it also asks about other objectives,
abstention, deferral, strategic response and presentation without a pick, and whether
averaging over input uncertainty differs under linear utility. The assessment below is
composed here {inferred: aggregate of this section}.
- *Optimism.* Proved in general and unsized for this setting. No source read compares the
  choice quality of the alternative rules on tournament-like data, so "handles better" is
  not established for any of them.
- *Other objectives.* Tail, regret and attainment rules optimise different quantities; the
  competitor's payoff decides whether they apply, and the one card-game comparison of mean
  and finish orderings is a single practitioner example.
- *Abstention, deferral and presentation without a pick.* Each rests on theory or on one
  experiment outside this setting.
- *Strategic response.* Documented descriptively on two card games. How a field responds
  before an event has one self-reported measurement on weekly shares of one card game, a small
  gain for a response rule over no-change [mac1-field-pokemon-meta-analyzer-repo]{1120}; whether
  any field moves in the way an equilibrium or bounded-depth method predicts is untested.
- *Linear utility.* Answered above for a weighted sum. For a worst-pairing statistic the
  direction is composed here and its size is open.
- *Status.* The hypothesis is neither established nor refuted. The commissioner expected the
  literature to frame the rules and the competitor's objective to decide among them. That
  holds for the tail, regret and attainment rules. For the rules that treat estimate error
  (a correction for optimism, shrinkage, probability of best, an abstention threshold) the
  conditions above turn on the number of options, the spread of sample sizes and a
  claimed-against-realised record, which are measurements at the data's own scale
  (experiments R1 and R3), not the objective. Choosing by posterior means carries no expected
  disappointment under a prior that fits [mac1-choice-smith-winkler]{1200}; contradiction 4
  qualifies that for fitted priors.

**Next evidence that would settle it.** Experiments R1 to R7 below cover optimism at the
data's scale, the worst-case statistic, a claimed-against-realised record, mean against
finish ordering, withholding and waiting, display, and an out-of-time test of
strategic-response labels.

### What the validation protocol scores

*Incumbent approach considered:* probability scoring at a handful of rolling origins under a
sealed development-then-confirmation protocol.

**Evidence by level** (selected rows; the table above is the complete list).
- Designed or advocated: anytime-valid inference [mac1-hyg-ramdas-savi]{1513};
  preregistration [mac1-hyg-gelman-loken]{1506}.
- Documented: vintage evaluation in one macroeconomic example
  [mac1-hyg-croushore-vintage]{1507}; imperfect adherence to preregistered plans
  [mac1-hyg-claesen-prereg]{1519}.
- Demonstrated: decision scoring by return in one season [mac1-dval-walsh-betting]{1401};
  off-policy estimators on benchmarks [mac1-dval-dudik-dr]{1402}; confounding-robust bounds
  against a randomised trial [mac1-dval-kz18-robust]{1403}; a tournament rank score in
  simulation and one event [mac1-dval-trps]{1404}; risk-coverage metrics on classification
  [mac1-dval-augrc-full]{1406}; overfitting measures on synthetic series
  [mac1-hyg-bailey-pbo]{1500}[mac1-hyg-bailey-dsr]{1501}; sequential forecaster comparison
  on 25,165 baseball games [mac1-hyg-choe-ramdas]{1511}; test size at small samples in
  simulation [mac1-hyg-coroneo-iacone]{1508}.
- Independently measured: leakage found by third-party re-analysis
  [mac1-hyg-kapoor-leakage]{1516}. Holdout reuse across real competitions was studied by authors
  who overlap with the mechanisms' proposers, so it sits at demonstrated
  [mac1-hyg-roelofs-meta]{1504}. No comparison of decision-level against probability-level validation on tournament data was
  found.

**What would have to hold for an addition to be warranted.**
- Decision-level or ranking-level scoring: the advised option's later results are observable
  at enough dates to separate rules; either choice propensities are estimable with support
  [mac1-dval-dudik-dr]{1402} or a defensible confounding limit exists
  [mac1-dval-kz18-robust]{1403}; and the decision score orders methods differently from the
  probability score on the picks at stake, as a calibration measure and decision loss were
  shown to diverge in theory [mac1-dval-huwu-cdl]{1408}. Rank classes and ties need explicit
  handling [mac1-dval-trps]{1404}[mac1-dval-vigna-weighted-tau]{1411}.
- Vintage reconstruction: inputs or classifications at a decision date differ from those
  used when the forecast is scored, and the score changes at the origins used. In the one
  example long-sample statistics hardly moved while isolated periods diverged
  [mac1-hyg-croushore-vintage]{1507}. {inferred: a handful of origins resembles isolated
  periods more than a long sample.}
- Overfitting accounting: many configurations were tried against the same evaluation data
  and the list can be reconstructed; hidden trials bias the estimate toward too little
  overfitting [mac1-hyg-bailey-pbo]{1500}.
- A small-sample-corrected or sequential paired comparison: methods are compared on few
  dependent outcomes or re-examined repeatedly
  [mac1-hyg-coroneo-iacone]{1508}[mac1-hyg-henzi-ziegel]{1510}, and the lower power still
  resolves differences of the size at stake, which is unmeasured at small samples.
- Negative controls and leakage checks: any input could carry information dated after the
  forecast [mac1-hyg-kapoor-leakage]{1516}.
- Risk-coverage reporting: the rule can withhold advice; whether withheld cases count as
  non-failures is a stated choice between two risk definitions [mac1-dval-augrc-full]{1406}.
- Synthetic recovery: the question is whether the computation is correct under the assumed
  generator, not whether the model holds [mac1-hyg-talts-sbc]{1514}.

**What retaining probability scoring at rolling origins under a sealed protocol would need.**
That the probability score orders methods as decision value would, which no fetched
tournament source shows; that confirmation data are touched once or each access is counted
[mac1-hyg-dwork-holdout]{1502}; that inputs and classifications at each origin are those
available then, or the gap is shown not to change scores
[mac1-hyg-croushore-vintage]{1507}; that any claim drawn from development scores reports the number of configurations
tried [mac1-hyg-bailey-dsr]{1501}; that deviations from the plan are recorded
[mac1-hyg-claesen-prereg]{1519}; and that the statement after scoring is descriptive of the
origins scored, not a claim of later skill, a distinction the sequential-comparison authors
draw [mac1-hyg-choe-ramdas]{1511}. Whether a proper score alone can support the word
"validated" at the available number of origins depends on its resolving power there, which
the sources do not give. {inferred: aggregate across the validation sources: they use "validated" in at least three
senses, namely agreement with data, guaranteed error control, and reproduction by a third
party.}

**How the evidence stands against the commissioned hypothesis.** The hypothesis is that the
alternatives detect failures probability scoring cannot. The assessment below is composed
here {inferred: aggregate of this section}.
- *Failures of a protocol's conduct, which a score cannot reveal.* Shown in other fields:
  information dated after the forecast, found by audit and re-analysis
  [mac1-hyg-kapoor-leakage]{1516}; inflated results from adaptive reuse of a holdout, in a
  synthetic experiment [mac1-hyg-dwork-holdout]{1502}, with little sign of it in real
  competitions [mac1-hyg-roelofs-meta]{1504}; false rejections from a paired test at small samples
  or under repeated looks [mac1-hyg-coroneo-iacone]{1508}[mac1-hyg-henzi-ziegel]{1510}.
  A selection winner that is noise is a different case: on random-walk series the in-sample best had about a 55%
  chance of ranking below the median out of sample [mac1-hyg-bailey-pbo]{1500}, so an
  out-of-sample score does reveal it.
- *What a sealed development-then-confirmation design already addresses.* If the seal holds
  and the confirmation data are opened once, reuse of the confirmation data and selection on
  it are excluded by construction. The design does not by itself address inputs dated after
  the forecast or the size and power of a comparison on few outcomes. The number of
  configurations tried before sealing bears on claims drawn from development scores and on
  how often a confirmation should be expected to succeed, not on whether a confirmation
  score opened once is valid {inferred: from the premise above and the out-of-sample result
  in [mac1-hyg-bailey-pbo]{1500}}. Preregistered plans were often departed from without
  disclosure [mac1-hyg-claesen-prereg]{1519}.
- *Decision-level evaluation.* In one betting season a model selected for calibration
  returned more than one selected for accuracy [mac1-dval-walsh-betting]{1401}. That is a
  probability-quality criterion tracking decision value better than accuracy did, not a
  failure of probability scoring. In theory a calibration error can carry no decision loss
  [mac1-dval-huwu-cdl]{1408}. No fetched source shows a proper score approving a method
  whose measured decisions were poor.
- *Status.* The hypothesis holds, in other fields, for the failures of conduct a seal does
  not address: inputs dated after the forecast (measured by others on real published work),
  and the size of a comparison on few outcomes (shown only on synthetic or simulated
  data). It does not hold for the number of configurations tried when the confirmation
  data are opened once, since the confirmation score then reveals a noise winner. It is not established for decision-level,
  ranking-level or risk-coverage evaluation revealing failures that proper scoring misses.
  On what a protocol should score, one tournament saw log loss and a rank-probability score
  order the two best predictions differently [mac1-dval-trps]{1404}, with no source saying
  which order better predicts decisions.
- *Against the commissioner's expectation.* Power was expected to need a measurement, and no
  source gives power at small samples. The protocol's shape was expected to be settled by
  the literature; it is described there, but the sources disagree on how much holdout reuse
  matters in practice (contradiction 6) and on what preregistration secures (contradiction
  17), and the anytime-valid methods give up power to keep validity under repeated looks.

**Next evidence that would settle it.** Experiments V1 to V6 below cover paired replay of
rules, power at the available sample, agreement of scoring levels, vintage and leakage,
trial count and holdout access, and withheld calls.

## Decisive experiments

Designs a data owner could run, consolidated from the six briefs. None predicts its result.

*Field model.*
- **F1. Publication against finish.** For events where every entrant's list is obtainable,
  compare strategy shares among all entrants and among the published subset, and the
  published fraction by finish; score a published-subset count, a selection-model estimate
  under several assumed strengths, inverse-probability weights and the no-assumption bound on
  held-out events.
- **F2. Opponent mix by round and record.** For events with round-by-round pairings and deck
  labels, tabulate the opposing strategy by round and by record entering the round; score an
  event-wide share, the previous window's count and a record-conditional share by log score
  of the opponent met, against event-bootstrap spread.
- **F3. Share forecast and window selection, rebuilt as of each origin.** Forecast next-event
  shares with window counts of several lengths, decayed counts at several rates, a
  growth-advantage model, a response rule and no-change; choose windows on earlier origins
  only; report median and mean error separately, split by origins near releases and bans.
- **F4. Decision sensitivity sweep.** Re-run the pick across assumed selection strengths and
  bound endpoints and record the share of the sweep in which it changes.
- **F5. Delay audit.** Rebuild as-of snapshots to measure how long records take to appear and
  whether that changes across periods; score a delay-corrected count against the uncorrected
  one at the horizons of interest.
- **F6. Skill and target weighting.** Where ratings or a known target field exist, compare
  weighted and unweighted shares against held-out top-finisher shares or the target field,
  with split-half reliability of the weights.

*Decision rule.*
- **R1. Selection-optimism simulation at the data's scale.** Fit a hierarchical model to the
  observed comparisons; simulate event cycles with the actual option count and sample-size
  spread; for each rule record the claimed-minus-true value of the pick, its regret, and how
  often it differs from the point-estimate leader; repeat under mis-specified priors.
- **R2. The same for a worst-case statistic.** Compare the reported minimum across pairings
  with the true minimum and with its expectation over input uncertainty.
- **R3. Claimed-against-realised ledger.** For past picks record claimed value, realised
  result and the number of options at the time; compare mean surprise with R1.
- **R4. Mean ordering against finish ordering, with joint resampling.** On archived events
  compute each strategy's mean win rate against the event field and its simulated conversion
  under the event's structure; resample cells and shares together; report how often the
  leaders differ and flip, and score both orderings against realised conversion.
- **R5. Withholding and waiting.** Run the rule at several abstention thresholds on past
  dates and plot error on the calls made against the fraction made; compute the gain in
  choice quality from deciding after one more round of results.
- **R6. Display test.** Give people the same decisions as a single pick and as a scorecard
  of distributions, and score their choices against known outcomes.
- **R7. Out-of-time test of strategic-response labels.** Label strategies over- or
  under-played against an equilibrium computed from each past window alone, and compare with
  the change in share and win rate over the following windows.

*Validation protocol.*
- **V1. Paired replay of rules at past dates.** Rebuild the field as of each date, have each
  rule and a named baseline pick, score the realised results of the picked option, and
  report an anytime-valid interval on the mean paired difference and the number of dates
  until it excludes zero.
- **V2. Power at the available sample.** Simulate pairs of methods with known score gaps
  using the actual number of origins, events and dependence structure; record rejection
  rates for a standard paired test, a small-sample-corrected test and a sequential test.
- **V3. Agreement of scoring levels.** Rank configurations by rolling-origin probability
  score and by V1's decision score; examine discordant cases.
- **V4. Vintage and leakage audit.** Re-score past forecasts from inputs and classifications
  as they stood and as they stand now; add a deliberately forward-looking forecast and a
  shuffled one to test whether the audit flags the first and how low a bar the second sets.
- **V5. Trial count and holdout access.** Count configurations tried and confirmation-set
  accesses followed by a change; attempt the matrix an overfitting estimate requires.
- **V6. Withheld calls.** For the thresholds in R5, report both the error among calls made
  and the rate of wrong calls that were not withheld, and check whether withheld dates
  cluster in thin pairings.

## Questions list

1. What fraction of entrants at the events of interest have a published list, and how does
   it vary with finish, platform and event size?
2. For which events can the full field, or round-by-round pairings with deck labels, be
   obtained?
3. Do results become available with a delay, and does the delay change across periods?
4. Which opponents is the field estimate meant to describe: all entrants, or those met by a
   competitor with a given record?
5. Which window or decay gives the lowest held-out loss for next-event shares, and does it
   differ before and after releases?
6. What payoff does the competitor face: mean match win rate, a cut line, a top finish or a
   title, and does it differ by event size?
7. How many candidate strategies and what spread of per-pairing sample sizes are typical,
   relative to the separation among leaders?
8. Does any part of the rule take a minimum or maximum over noisy items, and on shrunk or
   raw estimates? Are its weights estimated from the same records as its win rates?
9. How well does a prior fitted across pairings match the shape of the data?
10. Which treatment of the unmodelled remainder is acceptable (omit, prior, bound), and does
    it change the leader?
11. Is a tie within noise acceptable as no pick, and what would declining or waiting cost?
12. Is there a record of past picks with claimed and realised values?
13. How many past dates have a reconstructible field, and how many are needed for a paired
    difference between rules to resolve?
14. What dated snapshots of results, lists and classifications exist?
15. Can the history of configurations tried, and of confirmation-set accesses, be
    reconstructed?
16. What does "validated" mean for the advice: agreement over the origins scored, or a claim
    about later events?
17. Does a minimax-regret criterion reduce to one action when a single choice is made once?
    Not addressed in the passages read of [mac1-obs-manski-mmr]{1014}.
18. Are there sources on comparing two methods over very few outcomes by Bayesian comparison
    or pooling across related targets, or on a sequential decision with a fixed event date?
    None was found.
19. How should the number of scenarios or the size of a set be chosen when no rule is
    given?

## Where the approaches differ most

A composed summary of the widest differences among the rows compared {inferred: aggregate of
the three tables}.

- *Field.* From taking the published count as the field to declining a point estimate and
  reporting bounds. The difference turns on whether the unseen entrants are assumed to resemble the seen ones.
  Two further axes separate the field rows: a count of the recent past against a model of
  how shares move, and an event-wide field against the opponents met at a given record.
- *Rule.* From one pick by point estimate to withholding a pick or showing distributions;
  and from mean performance to the chance of a finish. The first difference turns on how
  estimate error is treated, the second on the competitor's objective.
- *Validation.* From scoring probabilities to scoring the action taken; and from trusting a
  sealed holdout to counting every access to it.

## Vocabulary across the facets

- The filter on what is seen: publication bias, missing results, survivorship, nonresponse,
  truncation, right-truncation, occurred-but-not-reported
  [mac1-obs-mcshane2016]{1000}[mac1-obs-carhart-survivorship]{1007}[mac1-obs-efron-petrosian]{1015}[mac1-obs-hohle-nowcast]{1003};
  in event reports, "conversion" and the "recorded metagame"
  [mac1-obs-magicmeta-methodology]{1005}.
- The set of possibilities: identified set, state space [mac1-obs-manski-mmr]{1014};
  uncertainty set [mac1-obs-bgk-datadriven-sets]{1009}; scenario
  [mac1-obs-kwakkel-scenario-discovery]{1017}.
- The do-nothing baseline: naive model (a seven-day average)
  [mac1-field-abousamra-variant-forecast]{1100}; inertia
  [mac1-field-pokemon-meta-analyzer-repo]{1120}; frozen baseline
  [mac1-obs-wolffram-nowcast-hub]{1004}. Related, not identical.
- "Weighted" means skill-weighted in one usage-statistics code base
  [mac1-field-smogon-usage-stats-code]{1112} and recency-weighted elsewhere.
- Optimism of the pick: optimizer's curse, winner's curse, post-decision surprise,
  post-selection inference [mac1-choice-smith-winkler]{1200}[mac1-choice-akm-winners]{1202}.
- Shortfall: expected loss, opportunity cost, simple regret [mac1-choice-eckman-pgs]{1208};
  regret as gain from deviating in equilibrium analysis
  [mac1-strat-wellman-egta-survey]{1301}.
- "Risk" is error rate in selective classification [mac1-dval-augrc-full]{1406}, a loss
  expectation in decision theory [mac1-choice-cms-plugin]{1203} and a tail quantity in
  finance [mac1-choice-rockafellar-cvar-text]{1210}.
- "Calibration" is forecast-outcome frequency matching [mac1-dval-walsh-betting]{1401}, a
  decision-weighted measure [mac1-dval-huwu-cdl]{1408} and uniform rank statistics in
  simulation-based checks [mac1-hyg-talts-sbc]{1514}.
- Multiplicity: trials [mac1-hyg-bailey-pbo]{1500}, queries [mac1-hyg-dwork-holdout]{1502},
  forking paths [mac1-hyg-gelman-loken]{1506}.
- "Coverage" is the fraction of calls made in selective prediction
  [mac1-dval-augrc-full]{1406} and interval coverage elsewhere.

## Categories flagged as possibly new

Each was flagged from a reading of part of an earlier landscape of approach families, so
these are candidates for a check against that whole landscape, not findings that it lacks
them.

- Recovering the denominator by enumerating what exists but is unpublished
  [mac1-obs-cochrane-missing-results]{1016} {confidence: search-summary}.
- A bounded-confound check with a stated plausibility judgement on tournament data
  [mac1-obs-ramos-pokemon-provenance]{1012}.
- Market-share forecasting comparisons of naive and econometric models
  [mac1-field-marketshare-naive-snippet]{1119} {confidence: snippet}.
- Indirect standardisation of finishing-layer counts; opponent-mix-adjusted slice
  comparison; release detection from share turnover; a prediction ledger
  [mac1-field-pokemon-meta-analyzer-repo]{1120}.
- Patch-severity indexing [mac1-field-zhang-patch-disruptions]{1116}.
- Probability of good selection within a tolerance [mac1-choice-eckman-pgs]{1208}; most
  probable best under input uncertainty [mac1-choice-kim-mpb]{1209}; hybrid conditional and
  projection inference [mac1-choice-akm-winners]{1202}.
- Crowd-avoiding expected return [mac1-strat-clair-letscher]{1307}; standing-to-finish models
  with a validation against outcomes [mac1-strat-icm-validation]{1308}; multi-stage
  simulation with an endogenous next-stage field [mac1-strat-worlds-deck-sim]{1312}; live
  conditional simulation [mac1-strat-metabreaker-faq]{1313}.
- Gating a change on a lower bound [mac1-dval-hcpe-safe]{1409}; decision-weighted
  calibration [mac1-dval-huwu-cdl]{1408}.
- Conditional predictive ability testing [mac1-hyg-giacomini-white]{1509}; a budget on
  holdout access [mac1-hyg-dwork-holdout]{1502}; disclosure-based audits
  [mac1-hyg-kapoor-leakage]{1516}; plasmode simulation [mac1-hyg-shaw-plasmode]{1515}.

## Limits

- The six briefs were written by one model family. The cross-facet findings and every
  decision-relevance condition are compositions of this synthesis.
- The game-data evidence on share dynamics and on opponents met by record rests largely on
  one maintainer's self-reported repository [mac1-field-pokemon-meta-analyzer-repo]{1120}.
  It is one side of contradictions 2, 3 and 9, a leg of cross-facet findings 2, 4 and 7, the
  game-data evidence in the field-shift scenario, and the evidence behind the field conditions
  on opponents met and on skill weighting.
- Sources read at abstract or search-result depth: the real-world benchmark of bias
  corrections [mac1-obs-kvarven-rrr]{1018}, which is the only real-world leg of
  contradiction 1; the three minimax studies in contradiction 13; the naive-diversification
  result [mac1-choice-demiguel-naive]{1217} in contradiction 14; a clinical handbook
  [mac1-obs-cochrane-missing-results]{1016} and the market-share forecasting literature
  [mac1-field-marketshare-naive-snippet]{1119}, cited only as possibly new categories. No
  decision-relevance condition rests on any of them.
- Scenario discovery was read at abstract and introduction only
  [mac1-obs-kwakkel-scenario-discovery]{1017}.
- Share-change figures between Day 1 and Day 2 are arithmetic on rounded published tables.
- No source was found on size-biased sampling, on optimal stopping with a fixed event date,
  or on comparing decision rules over a few events.

## Revisit if

- A source applies any compared approach to tournament strategy data and checks it against
  later outcomes, or measures a published-list count against a full field.
- A study reports forecast skill for strategy shares against window baselines, a validated
  model of opponents met by record, or simulated finish chances checked against realised
  finishes.
- A source reports the sample needed to compare decision rules over few events, or the width
  of sequential intervals at small samples.
- The abstract-depth sources are read in full, or the public repository's results are
  replicated or contradicted by another party.
- A data owner runs any of the experiments above.

## Revisions

- 2026-12-20, correction 1 (position preserved), after the adversarial read and the isolated
  evaluation of the first composition. Removed two quotations not recorded in their source
  records and re-pointed the linear-utility statement to the record that carries it.
  Corrected the authorship in the conversion contradiction. Reworded the resolving-power
  finding to what the record shows. Recast cross-facet finding 2 as an observation without
  an explanatory mechanism and corrected its examples. Restored a replicator result and five
  specialist contradictions that had been dropped, and separated single-source
  qualifications from contradictions between sources. Added the dependence-of-weights case
  and both directions of the minimum case to the linear-utility answer. Marked every
  decision-relevance condition as composed, added four missing conditions, aligned evidence
  levels with the tables, and added a statement against each commissioned hypothesis.
  Corrected the Limits statements on the self-reported repository and on abstract-depth
  sources. Reworded six over-extended citations.
- 2026-12-20 UTC (2026-12-19 local, the date the frontmatter carries), correction 2 (position
  preserved), after the second adversarial read and second isolated evaluation. Reworked the
  three statements against the commissioned hypotheses: the field statement now weighs the
  measured change across a record cut and the reported bound widths and scopes what is
  unavailable; the rule statement covers the full commissioned scope; the validation statement
  separates failures of conduct from decision-level evaluation, says what a sealed design
  already addresses, and no longer lists a betting result as a failure of probability
  scoring. Relabelled the trial-count pair as complementary requirements. Made one retention
  condition depend on the competitor's objective and added prior fit to another. Added six
  experiment designs so the next-evidence lines match what the designs cover. Marked two
  composed key findings. Restored four dropped source conditions. Replaced "independent" with
  "uncorrelated" in the linear-utility answer and clarified its bootstrap sentence. Moved a
  single-source pair out of the between-sources list. Added a short section on where the
  approaches differ most.
- 2026-12-20 UTC, correction 3 (position preserved), after the third adversarial read
  (approved, with minor items) and the third isolated evaluation (two material sentences).
  Limited the rule statement's agreement with the commissioner to the objective-driven rules
  and said the estimate-error rules turn on measurements. Reworded the bound figures as
  widths. Narrowed the validation status to the failures a seal does not address, with their
  evidence levels. Moved the single-source score-order pair out of the between-sources list
  (items there now run 1 to 17). Replaced the remaining "independent" with "uncorrelated".
  Restored a dropped clause on the repository's cut comparison and said what it measures.
  Narrowed the statement on field response. Marked the placement of the poker study and two
  statements about a sufficient condition as composed. Named the eighth reduced-depth record
  and marked the record read at introduction depth. Added a note mapping table cells to the
  four levels and two further axes to the field summary. Also changed in correction 2 and
  not listed there: the poker study moved to independently measured, the holdout-reuse study
  moved to demonstrated, finding 1's heading, a cross-reference, the selected-rows framing,
  a rank-correlation wording, and relationship tags in two contradictions.
- 2026-12-20 UTC, correction 4 (position preserved), after the fourth isolated evaluation (one
  material point). Removed the number of configurations tried from the failures a score
  cannot reveal and from the hypothesis's "holds" clause: with confirmation data opened once,
  the confirmation score reveals a noise winner. Scoped the trial-count retention condition
  to claims drawn from development scores. Completed the closing sentence of the
  between-sources list for items 5 and 10. Left as known minor items from that evaluation:
  no incumbent row or stated level for probability scoring in the validation table; the
  negative-control row cites only a leakage study; the field status passage does not name
  reweighting, sets or skill weighting; the risk-averaged row's level placement; the
  differing defaults for the poker and batting studies; the strategic-response bullet does
  not repeat the descriptive evidence tabled above it; item 15 remains in the
  between-sources list.
