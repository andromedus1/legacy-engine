---
description: "Domain map of approach families for advising a strategy choice from sparse public head-to-head results in a changing metagame. Read when drawing a comparison sample or checking which outside approaches exist for unit definition, field estimation, pairwise strength, admissible history, choice rules and validation."
type: landscape
kind: research
content_type: campaign-parent
slug: metagame-strategy-advice-domain-map
research_method: /scout
provenance: agent-synthesis
verification_status: attested
confidence: speculative
status: superseded
updated: 2026-12-19
temporal_contract: re-engage-on-trigger
summary: |
  A landscape of 51 job-by-family entries across six jobs, drawn from five specialist briefs
  covering competitive-game practice, sparse estimation, choice under uncertainty, temporal
  validity and validation, and unit definition. It catalogues families and their evidence levels
  and does not rank them. Every source was read at abstract, extract or search-result depth, so
  the map supports "this family exists and is described this way", not comparative performance.
key_findings:
  - "No source read reports an out-of-sample test of matchup-based strategy advice against later results; this is an absence in the sources read, not evidence that none exists."
  - "Where the sources compare simple and elaborate methods, results cut both ways and depend on data density and setting; the map supports no general direction."
  - "Of the 51 entries, 23 have a fetched application to competitive-game strategy data, which says a source applies the family there, not that it works there; the rest come from other fields as marked in each row, or are argued without data."
  - "Selection in the input (who meets whom, which results are published) is a property of the seed's data; one family addresses non-random pairing as set-valued inference and one reweights self-selected samples on covariates, while no family in the sources read addresses publication that depends on the result itself."
  - "More than one specialist brief flagged concerns outside the six jobs: whether published advice changes the field, and pilot skill as an estimand separate from strategy strength."
related:
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/in-domain-practice.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/sparse-estimation.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/choice-under-uncertainty.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/temporal-validity-validation.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/unit-of-analysis.md, relationship: depends-on}
---

# Domain map: advising a strategy choice from sparse public results in a changing metagame

This map catalogues approach families. It ranks nothing and recommends nothing. Family
identifiers are stable handles for later sampling. Fuller native descriptions, scenarios and
per-family evidence tables are in the five specialist briefs under `specialists/`.

**Depth of reading.** Every source was read as an abstract, record page, tool-processed extract
or search-result text; full texts were not obtained (see `acquisitions.md`). The map supports the
existence and description of families. It does not support claims about which family performs
better for the seed's problem. Entries resting on search-result text alone carry
`{confidence: snippet}`.

## Frame

- **Scope.** Families a specialist found described in at least one fetched source, per job, plus
  entries carried from another field's source and marked `extends`. There
  was no formal stopping rule; each specialist stopped at its source budget. The entries are not
  units of equal size or importance.
- **Same-family rule.** A different principle for achieving the job makes a different family.
  Dimension values describe families; one family may span several values, and those are variants.
- **Generators.** Five specialist searches run on 2026-12-19, one keyed to in-domain practice
  across all jobs and four keyed to jobs through adjacent fields. All ran on one model family, so
  their retrieval is not independent in a statistical sense.
- **Entries, not principles.** The count of 51 is job-by-family entries. Some principles recur
  across jobs: P4 and H4 (ratings that evolve), C2 and P7 (adjusting for skill), C7 and P9
  (practitioner judgement). Entries U7 and P8 are the "do not do this job" option for their job,
  kept because sources describe them as deliberate choices.

## Jobs and outcomes

Uncited terms are composed across the briefs' vocabulary sections. {inferred: aggregate}

| Job | Outcome sought | Terms in use |
|---|---|---|
| 1 Unit of analysis | A label per entry that later statistics can be computed over | archetype, deck type, comp; tier member [msa-practice-seemeta-tft]{113}; character [msa-practice-ewgf-about]{115} |
| 2 Field composition | Shares of each unit now and at the event | usage [msa-practice-smogon-weighted-stats]{103}; presence [msa-practice-riot-balance-framework]{106}; variant frequency [msa-estimation-hier-variant-nowcast]{203} |
| 3 Pairwise strength | A win probability per pair with honest uncertainty | matchup records [msa-practice-limitless-matchups]{114}; small-area cell estimate [msa-estimation-sae-pfeffermann]{207} |
| 4 Admissible history | A rule for which past results still count | patch [msa-practice-riot-balance-framework]{106}; drift [msa-temporal-lu-drift-review]{400}; historical borrowing [msa-temporal-hobbs-commensurate]{404} |
| 5 Choice | One strategy to bring, or a short list with trade-offs | counter-picks [msa-practice-magicgg-big-data]{109}; equilibrium usage [msa-practice-hsreplay-game-theory]{104} |
| 6 Validation | Evidence that the advice holds on later results | rolling origin [msa-temporal-fpp3-tscv]{410}; preregistration [msa-temporal-nosek-prereg]{414}; policy evaluation [msa-temporal-dudik-doubly-robust]{416} |

## Decision dimensions

Composed from the five briefs' dimension tables and revised so values cut across families.
{inferred: aggregate}

| # | Dimension | Values |
|---|---|---|
| A | Who defines units | people; labelled examples; the data; reconciliation of several labellers; no one (no units) |
| B | Unit membership | hard single label; probabilistic single label; mixed; hierarchical |
| C | Basis of unit identity | component identity; function or role; co-occurrence context; fixed by the selection itself |
| D | Evidence origin | tournament records; opt-in telemetry; platform-operator data; expert opinion; own testing |
| E | Parameters for strength | one per pair; one per unit; one per unit plus an interaction term; none |
| F | Borrowing across units | none; toward a pooled mean; toward a model prediction; across groups or regions |
| G | Selection in the input (who meets whom, who plays what, what is published) | ignored; stratified or weighted by skill; reweighted to a target population; bounded as a set |
| H | Field horizon | current snapshot; trend extrapolated; strategic response anticipated |
| I | Source of history boundary | declared event; detected from data; none |
| J | Form of history boundary | hard cut; soft weight; evolving parameter; agreement-dependent weight |
| K | Scope of history boundary | global; per unit; hierarchical |
| L | Objective | average outcome; tail or worst case; rank or threshold attainment; stability against deviation; long-run support; none stated |
| M | Estimate error at the point of choice | ignored; shrunk or corrected for selection; set or ambiguity region; sampled adaptively; shown to the person |
| N | Output form | single pick; ranked list or tiers; mixture; non-dominated set; narrative |
| O | Object validated | probabilities; ranking; chosen action; nothing |
| P | Temporal discipline of validation | none; within-sample; later data with a free plan; later data with a plan fixed in advance; continuous |
| Q | Uncertainty reporting | none; sample count; interval; identified set; scenarios |
| R | Decision-maker served | competitor; rule-maker; either |

Dimension K has no family of its own; the temporal brief found no source on per-unit against
global boundaries. Dimension G's "what is published" facet has no family in the sources read when publication depends on the result. {inferred: absence in sources read}

## Approach families

Columns: **Values** gives the dimension values that most distinguish the entry. **Evidence** starts with the
highest level found (anecdotal, advocated, documented, demonstrated by proposers, independently
measured), followed by any qualifier.
**Game data** says whether a fetched source applies it to competitive-game strategy data.

### Job 1: unit of analysis

Where the unit is fixed by the selection itself, as with a character, this job needs no method
[msa-practice-ewgf-about]{115}.

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| U1 | **Expert signature taxonomy.** People name groups by recognised core components. Several statistical studies validate against it [msa-units-pfr974-lda]{501}[msa-units-dockhorn-fuzzy-multiset]{502}; one avoids expert categories because experts disagree [msa-units-dota-roles]{513}. Its maintenance workflow is undocumented in the sources read. | A people; B hard | advocated; used as a validation reference, workflow unknown | yes |
| U2 | **Supervised classification.** Labelled examples give per-class component frequencies; a new artifact takes the most probable class [msa-units-tierney-bayes]{500}. | A labelled examples; B probabilistic | demonstrated | yes |
| U3 | **Unsupervised hard clustering.** A distance between component multisets, then groups, reviewed by an expert [msa-units-mora-hearthstone]{503}[msa-units-dockhorn-fuzzy-multiset]{502}. | A data; B hard | demonstrated | yes |
| U4 | **Topic models.** Each latent group is a distribution over components, and a component can belong to several groups [msa-units-pfr974-lda]{501}[msa-units-dena-lda]{515}. Reading each artifact as a blend of groups is the model's standard use, `extends`. | A data; B mixed | demonstrated | yes |
| U5 | **Embeddings and similarity.** Component vectors from co-occurrence or properties, then grouped or searched [msa-units-card2vec]{507}[msa-units-bertram-card-repr]{508}. The sources address card and deck-building tasks; use for strategy grouping is `extends`. | A data; C co-occurrence | demonstrated | yes |
| U6 | **Role or function grouping.** Group by what components do [msa-units-valorant-clustering]{512}[msa-units-dota-roles]{513}. | C function | demonstrated; in part | yes |
| U7 | **No grouping.** Model outcomes from the component vector directly [msa-units-aaia18-hearthstone]{514}. {confidence: snippet} | A no one | demonstrated (challenge entries on AI-bot play) | yes |
| U8 | **Consensus labelling.** Reconcile labels from several disagreeing sources by vote or an annotator model, with an open label set [msa-units-avclass]{506}[msa-units-claravy]{505}[msa-units-motif]{504}. | A reconciliation | independently measured | no (software security) |
| U9 | **Concept separated from criteria.** Define what a unit is first; treat similarity, results and expert labels as separate evidence [msa-units-dequeiroz-species]{511}. Transfer to player-built artifacts is by analogy, `extends`. {confidence: snippet} | A people | advocated | no (biology) |

### Job 2: field composition

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| C1 | **Latest-window share tabulation.** Count appearances in the current window [msa-practice-sixprizes-matchup-model]{112}[msa-practice-vs-drr-faq]{101}. | H snapshot; G ignored | documented | yes |
| C2 | **Skill-weighted usage.** Weight each entry by the probability its player exceeds a rating threshold [msa-practice-smogon-weighted-stats]{103}. | G weighted by skill | documented | yes |
| C3 | **Growth-advantage share dynamics with pooling.** Each category has a relative growth rate; a sparse region borrows the same category's rate from other regions [msa-estimation-hier-variant-nowcast]{203}. | H trend; F across groups | demonstrated | no (genomics) |
| C4 | **Compositional time-series models.** Each period's composition is Dirichlet-distributed with an autoregressive mean [msa-estimation-bdarma]{209}. | H trend | demonstrated | no (one rental market) |
| C5 | **Reweighting to a target population.** Adjust a self-selected sample to known population totals [msa-estimation-mrp-xbox]{214}[msa-estimation-nonprob-elliott-valliant]{215}. {confidence: snippet} | G reweighted | demonstrated | no (polls) |
| C7 | **Practitioner field prediction.** Competitors predict what others will bring, including what others will predict [msa-practice-magicgg-big-data]{109}. | H strategic response; D expert opinion | anecdotal | yes |

Identifier C6 is retired. An earlier draft listed an "endogenous field" family; no fetched source
uses an equilibrium as a forecast of the coming field, so it is now the value "strategic response
anticipated" of dimension H, reached through D6 to D8 and C7.

### Job 3: pairwise strength

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| P1 | **Raw per-cell records.** Win-loss per pair as observed, with a neutral fill or a blank for unseen pairs [msa-practice-limitless-matchups]{114}[msa-practice-sixprizes-matchup-model]{112}. | E per pair; F none | documented | yes |
| P2 | **Per-cell partial pooling.** Shrink each cell toward a pooled or model-predicted value in proportion to its sampling noise [msa-estimation-sae-pfeffermann]{207}[msa-estimation-brown-batting]{208}. | E per pair; F pooled or model | demonstrated | no (surveys, baseball) |
| P3 | **Latent-strength paired comparison.** One strength per unit; pair probability from the difference; regularised when sparse [msa-estimation-ridge-paired]{202}[msa-estimation-eb-pairwise]{205}. | E per unit | demonstrated | no (football, surveys) |
| P4 | **Sequential ratings.** Update a rating after each result, with or without a deviation term [msa-estimation-glicko-wiki]{210}[msa-estimation-elo-sparsity]{204}. | E per unit; J evolving | independently measured | not established in sources read (chess, sport) |
| P5 | **Non-transitive structure models.** Split strength into a transitive and a cyclic part, or learn a counter table [msa-estimation-reevaluating-evaluation]{201}[msa-estimation-counter-compositions]{213}. | E per unit plus interaction | independently measured | yes |
| P6 | **Partial identification.** Report the set of rankings the observed comparison graph supports when pairing is not random [msa-estimation-mnar-ranking]{211}. | G bounded; Q identified set | documented; one application reported but not attested | no |
| P7 | **Skill stratification or reweighting.** Split by skill audience [msa-practice-riot-balance-framework]{106}, or hold the field fixed and vary the skill stratum [msa-estimation-hs-skill-dr278]{212}. The second is an informal forum analysis whose author calls its premise an assumption. | G stratified | documented; informal | yes |
| P8 | **No pair layer.** Use usage, placement or presence instead of pair estimates [msa-practice-smogon-weighted-stats]{103}[msa-practice-seemeta-tft]{113}. | E none | documented | yes |
| P9 | **Practitioner judgement with own testing.** Data narrow the field; teams test key pairs themselves [msa-practice-magicgg-big-data]{109}. | D own testing | anecdotal | yes |

### Job 4: admissible history

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| H1 | **Declared-boundary segmentation.** Work patch to patch, or filter to the current set [msa-practice-riot-balance-framework]{106}[msa-practice-seemeta-tft]{113}. | I declared; J hard cut | documented; practice | yes |
| H2 | **Windows and decay.** Fixed, sliding or weighted windows; averaging across window lengths [msa-temporal-window-dilemma]{406}[msa-temporal-pesaran-window]{405}. Drift adaptation by forgetting is a variant. An older usage system weighted three months of usage with unequal weights (5/6, 1/8, 1/24) [msa-practice-smogon-weighted-stats]{103}. | I none; J soft weight or hard cut | documented; comparisons reported at search-summary depth | yes |
| H3 | **Detected boundaries.** Drift detection on streams [msa-temporal-lu-drift-review]{400} and change-point detection on series [msa-temporal-adams-mackay-bocpd]{402}[msa-temporal-vandenburg-cpd]{401}. The temporal brief keeps these as two families; they share the principle of inferring the boundary from data. | I detected | independently measured | no |
| H4 | **Evolving-parameter models.** Strength follows a transition process whose variance may itself jump [msa-temporal-glickman-dynamic-pc]{403}. | I none; J evolving | demonstrated | not established in sources read (American football, chess) |
| H5 | **Agreement-weighted borrowing.** Discount pre-change evidence by how well it agrees with new data [msa-temporal-hobbs-commensurate]{404}. | J agreement-dependent | demonstrated | no (clinical trials) |

### Job 5: choice

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| D1 | **Expected outcome against the estimated field.** Rank by estimated value [msa-choice-smith-winkler]{303}[msa-practice-sixprizes-matchup-model]{112}. | L average; M ignored | documented | yes |
| D2 | **Selection-bias-aware choice.** Correct for the top estimate being optimistic [msa-choice-smith-winkler]{303}[msa-choice-andrews-winners]{304}. | M corrected | demonstrated | no (economic programme selection) |
| D3 | **Ranking and selection with active sampling.** Decide what to observe next to certify the best options [msa-choice-kaufmann-bai]{305}. With results given and fixed, that lever may be unavailable {inferred: from the framework's sampling assumption}. | M sampled adaptively | documented; theory | no |
| D4 | **Worst-case and regret rules.** Optimise over a declared set of states, without a prior [msa-choice-sadler-minimax-regret]{308}[msa-choice-sniedovich-infogap]{307}. | L worst case; M set | documented | no |
| D5 | **Distributional robustness and risk measures.** Optimise a tail or worst-case-over-distributions outcome [msa-choice-rahimian-dro]{306}[msa-choice-rockafellar-cvar]{309}. | L tail; M ambiguity region | documented | no |
| D6 | **Equilibrium and empirical game analysis.** Find the mix no one gains by leaving; compare it with actual shares [msa-choice-hsreplay-gametheory]{300}[msa-choice-wellman-egta-survey]{312}[msa-practice-pokemon-nash-arxiv]{105}. | H strategic response; L stability; N mixture | demonstrated | yes |
| D7 | **Dynamical and response-graph rankings.** Rank by long-run support under evolutionary dynamics [msa-choice-omidshafiei-alpharank]{310}. | L long-run support; N ranked list | demonstrated | no (AI-agent benchmarks) |
| D8 | **Bounded-depth reasoning.** Best respond to a distribution of rivals' reasoning depth [msa-choice-chong-cognitive-hierarchy]{314}. | H strategic response | demonstrated | no (laboratory games) |
| D9 | **Tournament-structure objectives.** Optimise the chance of a rank, not the mean. A contest-theory model applies by analogy [msa-choice-seel-strack]{316}, `extends`; a course blog argues it for a multi-day card event with assumed numbers [msa-choice-cornell-nash-blog]{301}. | L rank attainment | advocated | argued, not on data |
| D10 | **Portfolio hedging.** Diversify across events or a line-up. It has no source of its own; the principle is carried from a portfolio risk paper [msa-choice-rockafellar-cvar]{309}, `extends`. | L tail; N mixture | advocated; in finance | no |
| D11 | **Trade-off presentation to a person.** Show where each option fails and let the person decide [msa-choice-rand-rdm]{315}. | M shown; N non-dominated set or narrative | demonstrated | no (public planning) |
| D12 | **Threshold bands and composite tiers.** Flag or tier units against cut-offs over several metrics [msa-practice-riot-balance-framework]{106}[msa-practice-seemeta-tft]{113}. The banded framework serves a rule-maker, not a competitor. | N tiers; R rule-maker or either | documented | yes |
| D13 | **Aggregated expert opinion.** Average experts' tier lists [msa-practice-ringer-smash-tiers]{108}. | D expert opinion; N tiers | documented | yes |

### Job 6: validation

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| V1 | **Proper scoring and calibration.** Score probabilities with rules that reward honest forecasts [msa-temporal-gneiting-scoring]{409}[msa-temporal-tetlock-mellers-judging]{418}. | O probabilities | demonstrated | no |
| V2 | **Rolling-origin and blocked cross-validation.** Each test uses only earlier data [msa-temporal-fpp3-tscv]{410}[msa-temporal-bergmeir-cv]{411}. | P later data, free plan | demonstrated | no |
| V3 | **Preregistered and sealed protocols.** Fix the plan before outcomes; guard holdout reuse [msa-temporal-nosek-prereg]{414}[msa-temporal-dwork-reusable-holdout]{413}. | P plan fixed in advance | documented; benefit evidence called correlational by advocates | no |
| V4 | **Paired forecast comparison tests.** Test equal predictive accuracy of two methods [msa-temporal-zhu-timmermann]{415}. | O probabilities | documented; critiques exist | no |
| V5 | **Decision-value and policy evaluation.** Score the action taken, not the probability [msa-temporal-walsh-joshi-calibration]{417}[msa-temporal-dudik-doubly-robust]{416}. | O chosen action | demonstrated | no (sports betting, logged policies) |
| V6 | **Forecasting tournaments.** Many forecasters on a common resolved question set [msa-temporal-tetlock-mellers-judging]{418}. | P continuous | demonstrated; comparability disputed | no |
| V7 | **Overfitting accounting.** Estimate how likely a selected configuration is overfit given how many were tried [msa-temporal-bailey-pbo]{412}. {confidence: snippet} | P within-sample | documented; in part | no (finance) |
| V8 | **Predicted-versus-actual monitoring.** After each release, check predictions against what followed [msa-practice-riot-framework-update]{107}. The instance concerns balance changes by a rule-maker. | P continuous; R rule-maker | documented; practice | yes |
| V9 | **Within-sample resampling stability.** Resample the data and see whether the answer holds [msa-practice-pokemon-nash-arxiv]{105}[msa-units-hennig-clusterboot]{509}. | P within-sample | demonstrated | yes |

## Scenarios that separate the families

- **Thin pair.** P1 shows a one-player row at 100% or 0% [msa-practice-limitless-matchups]{114}; P2 and P3 pull it toward a pooled value [msa-estimation-ridge-paired]{202}; P6 states which orderings remain possible [msa-estimation-mnar-ranking]{211}.
- **Cyclic matchups.** Scalar strengths give a pure cycle equal ratings [msa-estimation-reevaluating-evaluation]{201}; P5 adds a cyclic term with more parameters and no regret guarantee [msa-estimation-elo-sparsity]{204}.
- **New unit appears.** C3 lets a sparse region borrow a category's growth from other regions; a category new everywhere gets no borrowing [msa-estimation-hier-variant-nowcast]{203}. U2 needs retraining as formats change [msa-units-tierney-bayes]{500}. Property-based representations score unseen components [msa-units-bertram-card-repr]{508}.
- **Rule change.** H1 cuts at the declared event [msa-practice-riot-balance-framework]{106}. H5 keeps old evidence in proportion to its agreement with new [msa-temporal-hobbs-commensurate]{404}. For H3, one benchmark found no detector beat a no-change baseline at default settings [msa-temporal-vandenburg-cpd]{401}.
- **The top estimate is optimistic.** D1 takes estimates at face value; D2 says the chosen option's realised value tends to fall short of its estimate [msa-choice-smith-winkler]{303}; D4 needs a declared set of states instead of a prior [msa-choice-sadler-minimax-regret]{308}; D6 returns a mixture, not a pick [msa-choice-hsreplay-gametheory]{300}.
- **Many configurations were tried.** V7 estimates the chance the selected one is overfit [msa-temporal-bailey-pbo]{412} {confidence: snippet}; V3 warns that reusing a holdout overfits [msa-temporal-dwork-reusable-holdout]{413}; one paper attributes to McCracken that such tests have limited finite-sample power [msa-temporal-zhu-timmermann]{415} {confidence: search-summary}.
- **Field reacts (adverse).** A deck that looked strong before an event performed among the worst afterwards [msa-practice-magicgg-big-data]{109}; one equilibrium analysis's author expects the equilibrium to change over time [msa-practice-hsreplay-game-theory]{104}.
- **Unit hides two builds (adverse).** An aggregate rate can hide opposite rates within it [msa-units-dota-roles]{513}[msa-units-sep-simpson]{510}.
- **Check before acting, competitor side.** Professionals verify apparent flukes and test matchups with teammates before trusting a number [msa-practice-magicgg-big-data]{109}. No fetched account shows a competitor revising advice after it failed on later results.
- **Correction, rule-maker side.** A developer framework was revised after its elite group missed problem units and added a predicted-versus-actual check [msa-practice-riot-framework-update]{107}.

## Evidence by level

The family tables carry each entry's level. Two cautions for readers {inferred: aggregate}:

- "Independently measured" means examined by authors other than the proposers. It does not mean
  measured on competitive-game data. The cases are sequential ratings and non-transitive models
  [msa-estimation-elo-intransitivity]{200}[msa-estimation-elo-sparsity]{204}, change-point detectors
  [msa-temporal-vandenburg-cpd]{401} and consensus labelling [msa-units-motif]{504}. One outside
  critique compares drift-aware with batch learning [msa-temporal-window-dilemma]{406}. The temporal brief also reports outside critiques of
  paired tests [msa-temporal-zhu-timmermann]{415} and disputed comparability in forecasting
  tournaments [msa-temporal-tetlock-mellers-judging]{418}.
- Twenty-three entries have a fetched application to competitive-game strategy data: U1 to U7, C1,
  C2, C7, P1, P5, P7, P8, P9, H1, H2, D1, D6, D12, D13, V8 and V9 are marked "yes" above; of these
  D12 and V8 serve a rule-maker. "Yes" means a fetched source applies the family to such data, not
  that it was shown to work there. The remaining entries come from other fields, as marked, or
  are argued without data.

Three sources each appear under two handles and must not be counted twice: 104 and 300; 107 and
408 (handle 408 is named for the framework but records the update article); 206 and 302.

## Disconfirming analysis

Each question lists what the sources show, in both directions where both were found.

- *Do richer pair models beat simple ones?* On sparse real data sequential ratings often beat
  non-transitive and per-pair models, and in dense regimes richer models can win; some dense sets
  in that study were built by duplicating games [msa-estimation-elo-sparsity]{204}. A counter table
  gave large gains in some games and almost none in another [msa-estimation-counter-compositions]{213}.
- *Does pooling or shrinkage help?* A naive unshrunk predictor was worst throughout one field
  test, while a newer empirical-Bayes procedure did worse than more familiar methods on
  homogeneous subsets [msa-estimation-brown-batting]{208}. Pooled estimates beat single-region ones
  where single-region error was high [msa-estimation-hier-variant-nowcast]{203}. Borrowing
  historical data under conflict harmed error control [msa-temporal-hobbs-commensurate]{404}.
- *Does boundary detection beat doing nothing?* In one benchmark no detector was significantly
  better than assuming no change at default settings [msa-temporal-vandenburg-cpd]{401}.
- *Is ranking by estimated value adequate?* The chosen option's realised value tends to fall short
  of its estimate [msa-choice-smith-winkler]{303}[msa-choice-andrews-winners]{304}. The sources read
  give no condition under which the effect is negligible.
- *Is equilibrium advice sound for a real field?* One card-game instance concedes pooling over all
  skill levels and sensitivity to a catch-all bucket [msa-practice-hsreplay-game-theory]{104}; a
  second reports resampling stability, read at abstract depth [msa-practice-pokemon-nash-arxiv]{105};
  the empirical-game survey lists selection and non-convergence problems [msa-choice-wellman-egta-survey]{312}.
- *Has anyone tested matchup-based advice on later results?* None found in the sources read; the
  nearest are a rule-maker's post-patch check [msa-practice-riot-framework-update]{107} and
  within-sample resampling [msa-practice-pokemon-nash-arxiv]{105}.

## Contradictions

Positions stand side by side; none is resolved here.

| Topic | Position | Position | Relationship |
|---|---|---|---|
| Sequential ratings under cycles | No predictive power on a pure cycle [msa-estimation-reevaluating-evaluation]{201} | Predicts well on sparse real data despite cycles [msa-estimation-elo-sparsity]{204}; a unique rating exists but depends on pairing frequency [msa-estimation-elo-intransitivity]{200} | qualifies; `{contested: definition of failure}` |
| Rich versus simple pair models | Simple wins when sparse [msa-estimation-elo-sparsity]{204} | Counter table gains with many matches [msa-estimation-counter-compositions]{213} | `{incommensurable: sparsity regime}` |
| Windowing | Averaging windows helps, in econometric regression forecasts [msa-temporal-pesaran-window]{405} | Windowing can manufacture drift and batch often wins, in stream classification [msa-temporal-window-dilemma]{406} | tension, partly incommensurable |
| Holdout testing | Ordinary cross-validation flaws immaterial in one study [msa-temporal-bergmeir-cv]{411} | Unreliable under repeated search [msa-temporal-bailey-pbo]{412} | tension; different selection settings |
| Scoring | Calibration-based selection paid off [msa-temporal-walsh-joshi-calibration]{417} | Score comparisons depend on context [msa-temporal-tetlock-mellers-judging]{418} | qualifies |
| Equilibrium | The mix to approximate [msa-choice-hsreplay-gametheory]{300} | A static concept that may not be reached [msa-choice-omidshafiei-alpharank]{310}[msa-choice-chong-cognitive-hierarchy]{314} | `{contested: field-level}` |
| Minimax regret | Regret repairs maximin's disregard for information; a counter-view says it shares the flaw; a third argues regret is more resilient [msa-choice-sadler-minimax-regret]{308} | (all reported by one source) | `{contested: field-level}` |
| Info-gap robustness | It is a maximin model [msa-choice-sniedovich-infogap]{307} | proponents' reply not fetched | `{contested: field-level}`; one side fetched |
| Skill | Pool all players [msa-practice-hsreplay-game-theory]{104} | Weight by rating [msa-practice-smogon-weighted-stats]{103} or split by audience [msa-practice-riot-balance-framework]{106} | `{incommensurable: different target populations}` |
| Win rate as the signal | The core signal [msa-practice-vs-drr-faq]{101}[msa-practice-sixprizes-matchup-model]{112} | Excluded at elite level for small samples [msa-practice-riot-balance-framework]{106}[msa-practice-riot-framework-update]{107} | tension |
| Unseen pairs | Fill with 50% [msa-practice-sixprizes-matchup-model]{112} | No fill rule described [msa-practice-limitless-matchups]{114} | tension |
| Membership | One label per artifact [msa-units-tierney-bayes]{500} | Groups as overlapping component distributions [msa-units-pfr974-lda]{501} | `{incommensurable: different unit definitions}` |
| Expert categories as reference | Data-driven roles largely match community roles [msa-units-valorant-clustering]{512} | Experts disagree on roles [msa-units-dota-roles]{513} | `{contested: validity of the reference}` |
| Which partition is right | Depends on causal structure; other analyses call the paradox a reasoning error [msa-units-sep-simpson]{510} | (both reported by one source) | `{contested: causal versus non-causal analysis}` |
| Results versus opinion lists | Results-based lists follow popularity; opinion lists are theoretical [msa-practice-ringer-smash-tiers]{108} | (both reported by one source) | `{contested: which reflects strength}` |

## Concerns outside the six jobs

Flagged in more than one specialist brief {inferred: convergence}; the briefs share a model
family, so this is not independent confirmation:

- **Whether published advice changes the field.** A forum poster asserts tier lists become a
  historical record because copying feeds back into the statistics
  [msa-practice-blizzard-hsreplay-accuracy]{111} `{contested: forum assertion, no test}`. The
  choice and temporal briefs flag the same concern without a source.
- **Pilot skill and pilot-strategy fit** as an estimand separate from strategy strength
  [msa-practice-magicgg-big-data]{109}[msa-estimation-hs-skill-dr278]{212}.

Flagged in one brief: active data acquisition, which is D3's lever [msa-choice-kaufmann-bai]{305};
translating a mixture into the single choice a competitor makes; how uncertainty is presented to
the person [msa-choice-rand-rdm]{315}; information sharing and secrecy
[msa-practice-magicgg-big-data]{109}; the rule-maker as a different decision-maker; unrecorded
outcomes such as disconnects [msa-practice-ewgf-about]{115}; drift in how outcomes are measured;
continuity of a unit as it changes; unit by the player's intent against the observed list; who
keeps the taxonomy; classifying how each result came to be published; the cost of acting on stale
history against the cost of discarding it; selection into who plays a strategy, raised in the
temporal brief without an attested source.

## Open questions and evidence absences

- No fetched comparison of families on one sparse competitive-game dataset with later results.
- No family in the sources read addresses publication that depends on the result itself, such as
  only top finishers being published; C5 reweights on covariates, which is a different selection
  mechanism, and has no fetched application to a game field. {inferred: absence in sources read}
- No fetched source on per-unit against global boundaries, or declared against detected
  boundaries head to head.
- No fetched source on how many outcomes are needed to distinguish two choice rules.
- No fetched account of a competitor-side method being revised after its advice failed on later results.
- No formal design found for separating pilot skill from strategy strength.
- Methodology pages for several widely used aggregator sites were not obtained.
- Full texts were not obtained; only the first fetch tool was tried. See `acquisitions.md`.

## Vocabulary

Composed across the five briefs' vocabulary sections. {inferred: aggregate}

| Concept | Terms by community |
|---|---|
| Unit | archetype, deck type, comp, character, hero; cluster, topic, family, species |
| Share of field | meta share, usage, presence, contest rate; prevalence, composition, variant frequency |
| Pair strength | matchup, spread, matrix; paired comparison, payoff table, cell proportion |
| Borrowing | shrinkage, partial pooling, regularisation, ridge, borrowing strength, synthetic estimate |
| Who meets whom | matchmaking, comparison graph, tournament graph, selection |
| Cycles | rock-paper-scissors, intransitivity, cyclic component, counter |
| History validity | patch, snapshot, era; drift, break, regime, historical borrowing, discounting |
| Choosing | best deck, tier; best response, equilibrium mix, robust choice, best arm |
| Optimism of the top pick | winner's curse, optimizer's curse, post-decision surprise |
| Later-results testing | backtest, rolling origin, holdout, preregistration, out-of-sample |

## Revisit if

- A documented later-results test of matchup-based advice is found.
- Full texts listed in `acquisitions.md` are read and change a family's description.
- A blind challenge or held-out check names a family absent from this map.
- A public analytics method not listed here gains wide use.

## Revisions

- **2026-12-19, correction 1** after the adversarial read (`verification-checklist.md`) and the
  isolated evaluation (`campaign-evaluation.md`). Corrected a reversed reading of the batting
  field test; restated the same-family rule; replaced dimensions that restated family lists and
  added dimension R; added values, evidence level and game-data columns to every family table;
  retired C6 (51 entries); recomputed the game-application list; moved selection in the input
  from outside-job concerns to dimension G; restored contradictions, caveats, epistemic markers
  and outside-job concerns dropped from the briefs; re-pointed H1 and the vocabulary citations;
  removed the directional key finding on simple baselines; added choice, validation and
  competitor-side scenarios; noted duplicate handles.
- **2026-12-19, correction 2** after both re-checks. Marked H2 as applied to game data (23
  entries); aligned evidence cells to one scale; corrected P6, U7, D6, D7, P4 and H4 cells; widened
  the scope sentence for entries marked `extends`; separated result-dependent publication from
  covariate selection; added markers and attributions the re-checks requested.
