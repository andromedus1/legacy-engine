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
status: draft
updated: 2026-12-20
change_mode: refresh
prior_version: .research/analysis/campaigns/metagame-strategy-advice-domain-map/parent-v1.md
refresh_verification:
  delta_reverified: "refresh 2 (verified 2026-12-20 after correction 5): entries U12, C17, P15, H11, dimension Z and the counts and Frame text they change. Refresh 1 (verified 2026-12-20): 34 entries added (U10-U11, C8-C16, P10-P14, H6-H9, D14-D16, D18-D20, V10-V17) and the joint-boundary variant added to H3, dimensions S to Y, and every count, key finding and section text that changed"
  grandfathered: "the 51 entries and their citations verified on 2026-12-19 (parent-v1.md), unchanged in this refresh"
temporal_contract: re-engage-on-trigger
summary: |
  A landscape of 89 job-by-family entries across six jobs, drawn from nine specialist briefs:
  five from the first pass and four from two refreshes for gaps named by independent
  completeness challenges. It catalogues families and their evidence levels and does not rank them. First-pass
  sources were read at abstract, extract or search-result depth; most refresh sources were read
  in part from their text. The map supports "this family exists and is described this way", not
  comparative performance.
key_findings:
  - "No source read reports an out-of-sample test of matchup-based strategy advice against later results; this is an absence in the sources read, not evidence that none exists."
  - "Where the sources compare simple and elaborate methods, results cut both ways and depend on data density and setting; the map supports no general direction."
  - "Of the 89 entries, 26 have a fetched application to competitive-game strategy data, which says a source applies the family there, not that it works there; the rest come from other fields, have no field named, are marked not established, or are argued without data, as each row states. The counts measure neither coverage nor maturity."
  - "Selection in the input is a property of the seed's data. Other fields have described approaches for result-dependent publication, bounds under missingness, overlapping incomplete sources, reporting delay and imperfect detection; no fetched source applies any of them to competitive-game or tournament data."
  - "No fetched source describes an approach for the distribution of opposing strategies a competitor meets by round and record; pairing-format simulations exist for players of differing strength only."
  - "More than one specialist brief flagged concerns outside the six jobs: whether published advice changes the field, and pilot skill as an estimand separate from strategy strength."
related:
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/in-domain-practice.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/sparse-estimation.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/choice-under-uncertainty.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/temporal-validity-validation.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/unit-of-analysis.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/gap-observation-field.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/gap-pilot-history-units.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/gap-choice-validation.md, relationship: depends-on}
  - {slug: .research/analysis/campaigns/metagame-strategy-advice-domain-map/specialists/gap-refresh2.md, relationship: depends-on}
---

# Domain map: advising a strategy choice from sparse public results in a changing metagame

This map catalogues approach families. It ranks nothing and recommends nothing. Family
identifiers are stable handles for later sampling. Fuller native descriptions, scenarios and
per-family evidence tables are in the nine specialist briefs under `specialists/`.

**Depth of reading.** First-pass sources (numbers 100 to 599) were read as an abstract, record
page, tool-processed extract or search-result text; full texts were not obtained (see
`acquisitions.md`). Most refresh sources (600 to 949) were read from their extracted text, usually
the abstract, introduction and selected sections; each attestation states what was read. The map supports the
existence and description of families. It does not support claims about which family performs
better for the seed's problem. Entries resting on search-result text alone carry
`{confidence: snippet}`; entries resting on an abstract or tool-processed extract in the refresh
carry `{confidence: search-summary}`. Deeper reading of the refresh sources is a difference in
reading, not in the standing of the entries.

## Frame

- **Scope.** Families a specialist found described in at least one fetched source, per job, plus
  entries carried from another field's source and marked `extends`. There
  was no formal stopping rule; each specialist stopped at its source budget. The entries are not
  units of equal size or importance.
- **Same-family rule.** A different principle for achieving the job makes a different family.
  Dimension values describe families; one family may span several values, and those are variants.
- **Generators.** Five specialist searches run on 2026-12-19, one keyed to in-domain practice
  across all jobs and four keyed to jobs through adjacent fields; then four specialist searches
  on 2026-12-20 keyed to candidate families that two independent cross-model completeness
  challenges named as absent. The refresh investigated named candidates; it did not search
  afresh for further families. All specialists ran on one model family, so their retrieval is not
  independent in a statistical sense.
- **Entries, not principles.** The count of 89 is job-by-family entries. Some principles recur
  across jobs: P4 and H4 (ratings that evolve), C2 and P7 (adjusting for skill), C7 and P9
  (practitioner judgement). Entries U7 and P8 are the "do not do this job" option for their job,
  kept because sources describe them as deliberate choices. Further recurrences across
  jobs: C9, P6 and V11 (bounding what the data cannot identify); C5 and H7 (reweighting to a
  target distribution); C17 with D4 and D5 (a set of possible realisations, represented in job 2
  and chosen against in job 5); H11 and P2 (a prior informed by other data); C8 bears on job 3 as
  well as job 2. Within job 3, P5 and P12 both give the
  pair table low-dimensional structure; P5 keeps a transitive part and adds a cyclic term, P12
  assumes low rank, with or without a ratings part.
- **Partly found entries.** Ten refresh entries (U10, U12, C13, C17, P11, P15, H6, D20, V13, V14) are marked
  "partly found": the candidate as posed was not described in a fetched source, and the entry
  records the nearest described approach.
- **Near neighbours.** H9 weights whole models of which history applies by their predictive
  record, while H5 weights one historical dataset by its agreement with current data, and H11
  changes what is borrowed (spread) where H5 changes how much. C16 decides whether transfer is
  possible from declared differences, while C5 reweights on measured covariates. C17 represents
  a future quantity as a set, while C9 bounds a present quantity under missingness. U12 groups by
  what a decision needs, U10 by behaviour against opponents. P15 relates performance to
  environment features, P11 to the pilot, and P8 uses no pair estimates. Across jobs, D16
  withholds the advice itself, while P14 hides a single cell estimate.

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

Composed from the nine briefs' dimension tables and revised so values cut across families.
{inferred: aggregate}

| # | Dimension | Values |
|---|---|---|
| A | Who defines units | people; labelled examples; the data; reconciliation of several labellers; no one (no units) |
| B | Unit membership | hard single label; probabilistic single label; mixed; hierarchical |
| C | Basis of unit identity | component identity; function or role; co-occurrence context; behaviour against opponents; descent; decision relevance; fixed by the selection itself |
| D | Evidence origin | tournament records; opt-in telemetry; platform-operator data; expert opinion; own testing; agent simulation |
| E | Parameters for strength | one per pair; one per unit; one per unit plus an interaction term; one per unit plus a unit-by-environment term; low-rank structure; none |
| F | Borrowing across units | none; toward a pooled mean; toward a model prediction; across groups or regions |
| G | Selection in the input (who meets whom, who plays what, what is published) | ignored; stratified or weighted by skill; reweighted to a target population; bounded as a set |
| H | Field horizon | current snapshot; trend extrapolated; strategic response anticipated; scenario set |
| I | Source of history boundary | declared event; detected from data; none |
| J | Form of history boundary | hard cut; soft weight; evolving parameter; agreement-dependent weight |
| K | Scope of history boundary | global; per unit; per region of the data; hierarchical |
| L | Objective | average outcome; tail or worst case; rank or threshold attainment; probability of being best; stability against deviation; long-run support; none stated |
| M | Estimate error at the point of choice | ignored; shrunk or corrected for selection; averaged over its distribution; set or ambiguity region; sampled adaptively; shown to the person |
| N | Output form | single pick; ranked list or tiers; mixture; non-dominated set; narrative |
| O | Object validated | probabilities; ranking; chosen action; nothing |
| P | Temporal discipline of validation | none; synthetic data; within-sample; later data with a free plan; later data with a plan fixed in advance; continuous |
| Q | Uncertainty reporting | none; sample count; interval; identified set; scenarios |
| R | Decision-maker served | competitor; rule-maker; either |
| S | Target population | published entries; all entrants; opponents met by round and record; a different event population; a target pilot population |
| T | Observation mechanism assumed | complete; result-dependent publication; reporting lag; imperfect detection; overlapping incomplete sources; self-selected contribution |
| U | Strength estimand | unit as played; unit net of pilot; unit for a target pilot population; unit under agent play |
| W | Unit of historical transfer | whole environment; unit; region or mechanism; stored regime; weighted hypotheses |
| X | Information timing in validation | data as later revised; data as available at decision time |
| Y | Decision commitment | must pick; shortlist; abstain; defer |
| Z | What is taken from history | specific estimates; spread only |

Dimensions S to Z come from the refresh briefs' dimension lists (the letter V is unused, to
avoid confusion with the validation identifiers). {inferred: aggregate} On T, U, W and Z the
non-default values describe refresh entries only; first-pass entries were not re-read for them
and take the default (complete observation; unit as played; whole environment or unit; specific
estimates) unless their row says otherwise. Several dimensions carry values no row yet uses. No fetched source compares per-unit against global boundaries head to head;
a variant of H3 infers boundaries jointly across related series.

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
| U10 | **Behaviour-equivalence grouping (partly found).** Treat units with similar payoff-relevant behaviour as one; the fetched source clusters agents in many-player games, not strategies [msa-gappilot-ficici-twins]{714}. Grouping strategies by their response profile against opponents was not found. | A data; C behaviour | demonstrated; for agents | no |
| U11 | **Lineage reconstruction.** Define identity and relatedness by descent between versions, inferred from shared traits. Disputed for artifacts: one source argues borrowing and convergence distort the trees [msa-gappilot-gabora-cultural-lineage]{715}; one reports simulations on language-like data where tree topologies stay robust at realistic borrowing levels [msa-gappilot-greenhill-horizontal]{716}, and one addresses the same question for comparative methods [msa-gappilot-currie-horizontal]{717} {confidence: search-summary}. No fetched application to decks, software or texts. | A data; C descent | documented; disputed | no (cultural evolution) |
| U12 | **Decision-relative partitioning (partly found).** Posed: split units only where the split would change a decision or forecast. Nearest described approach: in sequential decision problems, states with similar optimal values are merged and the resulting decision loss is bounded; the exact criteria need the optimal values first, which the authors note can defeat the purpose, and the bound loses meaning at loose tolerances [msa-gap2-abel-approx-abstraction]{907}. A forecasting study builds middle levels of a hierarchy by clustering series, but its grouping follows series similarity, not decision relevance, which is U3's principle {inferred: same-family rule}; its permutation test indicated the accuracy gain came from having a hierarchy, not from grouping similar series [msa-gap2-zhang-hierarchy-clustering]{908}. Choosing granularity by value of information was not found. | A data; C decision relevance | demonstrated; for the nearest approach | no |

### Job 2: field composition

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| C1 | **Latest-window share tabulation.** Count appearances in the current window [msa-practice-sixprizes-matchup-model]{112}[msa-practice-vs-drr-faq]{101}. | H snapshot; G ignored | documented | yes |
| C2 | **Skill-weighted usage.** Weight each entry by the probability its player exceeds a rating threshold [msa-practice-smogon-weighted-stats]{103}. | G weighted by skill | documented | yes |
| C3 | **Growth-advantage share dynamics with pooling.** Each category has a relative growth rate; a sparse region borrows the same category's rate from other regions [msa-estimation-hier-variant-nowcast]{203}. | H trend; F across groups | demonstrated | no (genomics) |
| C4 | **Compositional time-series models.** Each period's composition is Dirichlet-distributed with an autoregressive mean [msa-estimation-bdarma]{209}. | H trend | demonstrated | no (one rental market) |
| C5 | **Reweighting to a target population.** Adjust a self-selected sample to known population totals [msa-estimation-mrp-xbox]{214}[msa-estimation-nonprob-elliott-valliant]{215}. {confidence: snippet} | G reweighted | demonstrated | no (polls) |
| C7 | **Practitioner field prediction.** Competitors predict what others will bring, including what others will predict [msa-practice-magicgg-big-data]{109}. | H strategic response; D expert opinion | anecdotal | yes |
| C8 | **Selection models for result-dependent publication.** Model the chance a result becomes available as a function of its size or significance, then adjust the estimate; the authors of one evaluation of these methods advocate sensitivity analysis over a single adjusted figure [msa-gapobs-mcshane2016]{600}, and one method is reported not robust to other publication mechanisms [msa-gapobs-almalik-copas]{601}. | T result-dependent publication; S all entrants | independently measured; in simulation, mixed | no (meta-analysis) |
| C9 | **Bounds under declared missingness.** Without assumptions about the missing part, report the interval of values the observed data allow, and add assumptions only explicitly [msa-gapobs-horowitz-manski]{602}. | G bounded; Q identified set | documented; the empirical examples were not read | no (surveys) |
| C10 | **Multiple-source capture-recapture.** Use the overlap among several incomplete lists to estimate how many units appear on none [msa-gapobs-binette-mse]{603}; the identifying assumption is untestable from the data, and one variant replaces it with bounds [msa-gapobs-sun-crc-partial]{604}. | T overlapping incomplete sources | independently measured; contested | no (ecology, epidemiology) |
| C11 | **Reporting-delay nowcasting.** Estimate the delay between occurrence and availability from complete history, then predict the incomplete recent counts; a time-homogeneous delay gave only small improvements when delays changed [msa-gapobs-hohle-nowcast]{605}. | T reporting lag; H snapshot | demonstrated | no (outbreak surveillance) |
| C12 | **Occupancy with imperfect detection.** Repeated detection records separate whether a unit is present from whether it is noticed [msa-gapobs-mackenzie-occupancy]{606}. {confidence: search-summary} | T imperfect detection | demonstrated | no (wildlife monitoring) |
| C13 | **Pairing-format simulation (partly found).** Simulate a format's pairing rule on assumed strengths; the fetched studies do so to measure ranking accuracy [msa-gapobs-szikla-swiss]{607} and the gain from an early loss [msa-gapobs-cseh-gambit]{608}, and note that in Swiss pairing a weaker record generally leads to weaker opponents [msa-gapobs-cseh-gambit]{608}. Reading off who meets whom is `extends`. A described approach for the opposing strategies met by round and record was not found. | S opponents met by round and record | demonstrated; by simulation of players | no (simulated players, not strategies) |
| C14 | **Switching-transition models.** Estimate a matrix of switching probabilities among options, here from aggregate share series under the assumption that each share vector is a stationary distribution; the matrix is not uniquely determined from shares alone [msa-gapobs-chiba-markov]{610}. | H trend | demonstrated | no (brand shares) |
| C15 | **Imitation and choice-from-history models.** Adoption responds to what others chose [msa-gapobs-langrene-bass]{611}; in one card game a choice rule based on the previous period's frequencies and win rates explained about a fifth of the observed field in most periods, less after large changes, on a self-selected sample [msa-gapobs-zuparic-hearthstone]{609}. | H strategic response; T self-selected contribution | documented | yes |
| C16 | **Transportability across populations.** State which mechanisms differ between the data's population and the target; graph criteria then decide whether a target quantity can be computed and how [msa-gapobs-pearl-transport]{612}. Applying it to forecast an event's field from another source is `extends`; practitioners discuss the question informally [msa-gapobs-magicgg-data]{613} {confidence: search-summary}. | S a different event population | documented; formal results | no |
| C17 | **A set or scenario list in place of one forecast (partly found).** Posed: keep several alternative future fields without one forecast. Nearest described approaches: represent the uncertain quantity as a set of possible realisations built from data as the confidence region of a test [msa-gap2-bgk-datadriven-ro]{902}[msa-gap2-ningyou-review]{903}; or as a short list of what-if scenarios without probabilities, where one guide warns that quantitative scenarios can suggest false exactness and that scenarios tend to mirror current expectations [msa-gap2-pbl-scenario-pitfalls]{904} {confidence: search-summary}. Choosing against such a set is the rule of D4 and D5. How narrative scenarios are constructed was not obtained. | H scenario set; Q scenarios | demonstrated; for the nearest approach, in portfolio and queueing experiments | no |

Identifiers C6, D17 and H10 are retired and not reused (see Revisions). No fetched source uses an
equilibrium as a forecast of the coming field; that idea is the value "strategic response
anticipated" of dimension H, carried by C7, C15, D6 and D8.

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
| P10 | **Joint unit-and-pilot effects.** Regress outcomes on indicators for every contributing unit at once so each effect is adjusted for who else was involved [msa-gappilot-kharrat-soccer-pm]{701}[msa-gappilot-abowd-mixed-effects]{703}. Separation relies on units observed with several counterparts ("movers"); the fixed-effects form suffers a limited-mobility bias [msa-gappilot-abowd-mixed-effects]{703}. A player-plus-strategy model on game data was not found. | U unit net of pilot | demonstrated | no (football, labour economics) |
| P11 | **Pilot-dependent effects (partly found).** Let a unit's effect differ with the pilot's experience or strength: player-champion experience as a predictor in one game [msa-gappilot-do-lol-champion-experience]{704}; order effects that vary with player strength in chess [msa-gappilot-glickman-strength-ties]{702}. A distribution of matchup effects across pilots, standardised to a target population, was not found as a described approach. | U unit as played, conditional on pilot experience | demonstrated; for the nearest approach | yes (for the nearest approach) |
| P12 | **Low-rank completion of the pairwise table.** Assume the table has few degrees of freedom so observed cells determine missing ones [msa-gappilot-ji-march-madness-mc]{710}[msa-gappilot-massion-tennis-lowrank]{711}. Nearest-neighbour and kernel variants were not found. | E low-rank structure; F toward a model prediction | demonstrated | no (basketball, tennis) |
| P13 | **Simulation or self-play.** Replace observed human results with win rates from simulated games between agents; one source uses a greedy heuristic agent [msa-gappilot-chen-qdeckrec]{712} and the other calls its agent sub-optimal but sufficient, in work aimed at a designer balancing the game [msa-gappilot-silva-hearthstone-meta]{713}. No fetched source checks simulated tables against human results. | U unit under agent play; D agent simulation | demonstrated | yes |
| P14 | **Minimum-sample suppression of cells.** Hide an estimate whose denominator or relative standard error falls below a rule. One guideline suppresses for confidentiality only [msa-gapchoice-oregon-small-numbers]{812}; reliability thresholds come from a compilation of survey rules [msa-gapchoice-chhs-suppression]{813} {confidence: search-summary}. No fetched source measures whether suppression improves decisions. | Q sample count | documented; agency practice | no (official statistics) |
| P15 | **Option-by-environment performance profiles (partly found).** Posed: how each strategy performs as a function of event characteristics, without modelling each rival. Nearest described approach: test each option across many environments, split performance into option, environment and interaction effects, and read each option's response; the same display can also compare any pair of options across environments [msa-gap2-pouraboughadareh-gei]{905}. The contrast with pairwise modelling is `extends`, and whether "environment" would mean event conditions or the opposing field is `{ambiguous: not settled by the sources}`. The one sport source models performance against weather at event level, not per unit [msa-gap2-mantzios-weather]{906} {confidence: search-summary}. | E one per unit plus a unit-by-environment term | documented; for the nearest approach | no (crop variety trials) |

### Job 4: admissible history

| ID | Family and principle | Values | Evidence | Game data |
|---|---|---|---|---|
| H1 | **Declared-boundary segmentation.** Work patch to patch, or filter to the current set [msa-practice-riot-balance-framework]{106}[msa-practice-seemeta-tft]{113}. | I declared; J hard cut | documented; practice | yes |
| H2 | **Windows and decay.** Fixed, sliding or weighted windows; averaging across window lengths [msa-temporal-window-dilemma]{406}[msa-temporal-pesaran-window]{405}. Drift adaptation by forgetting is a variant. An older usage system weighted three months of usage with unequal weights (5/6, 1/8, 1/24) [msa-practice-smogon-weighted-stats]{103}. | I none; J soft weight or hard cut | documented; comparisons reported at search-summary depth | yes |
| H3 | **Detected boundaries.** Drift detection on streams [msa-temporal-lu-drift-review]{400} and change-point detection on series [msa-temporal-adams-mackay-bocpd]{402}[msa-temporal-vandenburg-cpd]{401}. The temporal brief keeps these as two families; they share the principle of inferring the boundary from data. A further variant infers change locations jointly across related series, so evidence about one informs another [msa-gappilot-fan-mackey-basic]{709}. | I detected; K per unit or hierarchical | independently measured | no |
| H4 | **Evolving-parameter models.** Strength follows a transition process whose variance may itself jump [msa-temporal-glickman-dynamic-pc]{403}. | I none; J evolving | demonstrated | not established in sources read (American football, chess) |
| H5 | **Agreement-weighted borrowing.** Discount pre-change evidence by how well it agrees with new data [msa-temporal-hobbs-commensurate]{404}. | J agreement-dependent | demonstrated | no (clinical trials) |
| H6 | **Region- or mechanism-scoped transfer (partly found).** Discard history only where the change touched the data-generating process and keep what a shared mechanism preserves. Fetched analogues define the affected region by data density [msa-gappilot-liu-regional-drift]{706} or transfer a causal mechanism [msa-gappilot-lu-importance-weighting]{707}; scoping by which named components changed is `extends`, and was not found as a described approach. | W region or mechanism; K per region of the data | demonstrated; for the analogues | no |
| H7 | **Reweighting history under covariate shift.** Keep all history and reweight it so past inputs resemble the target period's, valid when the outcome given the inputs is unchanged; weights can be unstable [msa-gappilot-lu-importance-weighting]{707}. | I none; J soft weight | documented | no |
| H8 | **Recurring-regime retrieval.** Store a model or summary per past regime and reuse it when the current stream resembles it [msa-gappilot-gunasekara-recurrent-drift]{705}. | W stored regime; I detected | documented | no |
| H9 | **Weighting competing history hypotheses.** Hold several models of which history applies and weight them by predictive performance, with weights that vary over time [msa-gappilot-ravazzolo-forecast-combination]{708}. | W weighted hypotheses | demonstrated | no (financial forecasting) |
| H11 | **Borrowing spread, not level.** Use past analyses to set the prior for how much effects vary, while the new analysis's own effect gets a vague prior [msa-gap2-roever-heterogeneity]{900} or a zero-centred prior whose width is fitted from history [msa-gap2-bartos-empirical-priors]{901}. The past analyses must be relevant to the new one, and the first source says its example is not a general recommendation [msa-gap2-roever-heterogeneity]{900}. The sources borrow across earlier studies, not across periods before and after a rule change; placing this under admissible history is `extends`. | Z spread only | demonstrated | no (meta-analysis) |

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
| D14 | **Risk averaged over the uncertainty in the inputs.** Choose the action with the smallest risk averaged over the posterior or bootstrap distribution of the estimates, instead of plugging in one estimate; the fetched source combines this with a minimax step over partially identified parameters [msa-gapchoice-cms-partial-id]{805}. | M averaged over its distribution | documented | no (treatment choice) |
| D15 | **Probability of being best.** Summarise each option's rank distribution and pick or report the option most likely to be best [msa-gapchoice-mbuagbaw-sucra]{800}. One source says rankings mislead unless read with certainty assessments; the other finds no major advantage over intervals [msa-gapchoice-rucker-pscore]{801}. | L probability of being best | documented; with critique | no (network meta-analysis) |
| D16 | **Abstention by reject option.** Give advice only where confidence is sufficient, trading coverage for lower risk on the advice given [msa-gapchoice-elyaniv-reject]{802}. | Y abstain | demonstrated | no (classification) |
| D18 | **Value-of-information deferral.** Compare deciding now with waiting for more evidence, valuing the evidence by how much it reduces the risk of a wrong decision, net of time and cost [msa-gapchoice-hall-enpvsi]{804}. The source concerns commissioned evidence; waiting for evidence that arrives anyway is `extends`. | Y defer | documented | no (health economics) |
| D19 | **Satisficing.** Take the first option that clears an aspiration threshold [msa-gapchoice-sandorf-satisficing]{815}. {confidence: search-summary} | L rank or threshold attainment | demonstrated | no (consumer choice) |
| D20 | **Individualised rules (partly found).** Learn a rule that recommends different options to different individuals [msa-gapchoice-qianmurphy-itr]{816} {confidence: search-summary}. A rule adjusted for a competitor's own familiarity with a strategy was not found. | S a target pilot population | demonstrated; for the nearest approach | no (medicine) |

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
| V10 | **Forward validation of rankings.** Score a predicted ordering fixed in advance against the realised one, with a metric explicit about near misses and high ranks [msa-gapchoice-trps-tournament]{808}[msa-gapchoice-battleroyale-rank-metrics]{809}. | O ranking | demonstrated | no (sports tournaments; player ratings in a game) |
| V11 | **Bounded policy value.** When the value of advice cannot be pinned down because past choices were confounded, report the interval consistent with the data and an assumed limit on confounding [msa-gapchoice-kallus-zhou-cr]{817}. {confidence: search-summary} | O chosen action; Q identified set | demonstrated | no |
| V12 | **Risk-coverage evaluation.** Report how often advice is given together with the error rate when it is; the source criticises the field's usual summary of that trade-off and proposes another [msa-gapchoice-augrc-eval]{803}. | O chosen action; Y abstain | demonstrated | no (classification) |
| V13 | **Error decomposition (partly found).** Use a structural model to say which shocks explain a miss or a revision [msa-gapchoice-boe-structural-forecast]{811}. Substituting realised inputs into a frozen forecast was not found as a named method. | O probabilities | demonstrated; for the nearest approach | no (macroeconomic forecasting) |
| V14 | **Negative controls (partly found).** Include a comparison that cannot be affected by the factor of interest but shares its biases; an apparent effect signals an artefact. The fetched use is detecting confounding in observational studies [msa-gapchoice-lipsitch-negctrl]{814} {confidence: search-summary}; use against leakage in a predictive evaluation is `extends`. | P within-sample or later data | advocated | no (epidemiology) |
| V15 | **Vintage evaluation.** Rebuild each past forecast from the data available at that date. In one example long-sample error statistics were insensitive to vintage while isolated periods diverged [msa-gapchoice-croushore-vintage]{810}. | X data as available at decision time | documented; mixed | no (macroeconomics) |
| V16 | **Synthetic ground truth.** Generate data from known parameters and check the method recovers them; this checks the computation under the assumed model, not the model itself [msa-gapchoice-sbc-talts]{806}. | P synthetic data | demonstrated | no (statistical computing) |
| V17 | **Monitoring valid under repeated looks.** Evidence measures that stay valid at any stopping time, so continuous checking does not inflate error [msa-gapchoice-savi-ramdas]{807}. | P continuous | documented | no |

## Scenarios that separate the families

- **Thin pair.** P1 shows a one-player row at 100% or 0% [msa-practice-limitless-matchups]{114}; P2 and P3 pull it toward a pooled value [msa-estimation-ridge-paired]{202}; P6 states which orderings remain possible [msa-estimation-mnar-ranking]{211}.
- **Cyclic matchups.** Scalar strengths give a pure cycle equal ratings [msa-estimation-reevaluating-evaluation]{201}; P5 adds a cyclic term with more parameters and no regret guarantee [msa-estimation-elo-sparsity]{204}.
- **New unit appears.** C3 lets a sparse region borrow a category's growth from other regions; a category new everywhere gets no borrowing [msa-estimation-hier-variant-nowcast]{203}. U2 needs retraining as formats change [msa-units-tierney-bayes]{500}. Property-based representations score unseen components [msa-units-bertram-card-repr]{508}.
- **Rule change.** H1 cuts at the declared event [msa-practice-riot-balance-framework]{106}. H5 keeps old evidence in proportion to its agreement with new [msa-temporal-hobbs-commensurate]{404}. For H3, one benchmark found no detector beat a no-change baseline at default settings [msa-temporal-vandenburg-cpd]{401}.
- **The top estimate is optimistic.** D1 takes estimates at face value; D2 says the chosen option's realised value tends to fall short of its estimate [msa-choice-smith-winkler]{303}; D4 needs a declared set of states instead of a prior [msa-choice-sadler-minimax-regret]{308}; D6 returns a mixture, not a pick [msa-choice-hsreplay-gametheory]{300}.
- **Many configurations were tried.** V7 estimates the chance the selected one is overfit [msa-temporal-bailey-pbo]{412} {confidence: snippet}; V3 warns that reusing a holdout overfits [msa-temporal-dwork-reusable-holdout]{413}; one paper attributes to McCracken that such tests have limited finite-sample power [msa-temporal-zhu-timmermann]{415} {confidence: search-summary}.
- **Only successful entries are published (adverse).** C8 models the filter and one evaluation advises showing sensitivity to its assumed strength [msa-gapobs-mcshane2016]{600}; C9 reports only what the data allow without assumptions [msa-gapobs-horowitz-manski]{602}; C10 needs several overlapping sources and an assumption the data cannot test [msa-gapobs-binette-mse]{603}.
- **Recent results are incomplete.** C1 counts what has appeared so far; C11 predicts the eventual count from past delays and degrades when delays change [msa-gapobs-hohle-nowcast]{605}.
- **The evidence is thin.** D16 withholds advice below a confidence threshold [msa-gapchoice-elyaniv-reject]{802}; P14 hides the thin cell [msa-gapchoice-chhs-suppression]{813} {confidence: search-summary}; D18 weighs waiting [msa-gapchoice-hall-enpvsi]{804}; V12 then reports how often advice was given and how it fared [msa-gapchoice-augrc-eval]{803}.
- **A strong pilot inflates a strategy.** P7 splits results by skill audience [msa-practice-riot-balance-framework]{106}; P10 adjusts each effect for who was involved, and in its labour-market form separation relies on people observed with several counterparts [msa-gappilot-abowd-mixed-effects]{703}; needing pilots observed on several strategies is the transfer {inferred: analogy}.
- **An old environment returns.** H8 reuses a stored regime [msa-gappilot-gunasekara-recurrent-drift]{705}; H5 would borrow from the old data in proportion to its agreement with current data [msa-temporal-hobbs-commensurate]{404} {inferred: application}; H2 has down-weighted or dropped it by age {inferred: application}.
- **Field reacts (adverse).** A deck that looked strong before an event performed among the worst afterwards [msa-practice-magicgg-big-data]{109}; one equilibrium analysis's author expects the equilibrium to change over time [msa-practice-hsreplay-game-theory]{104}.
- **Unit hides two builds (adverse).** An aggregate rate can hide opposite rates within it [msa-units-dota-roles]{513}[msa-units-sep-simpson]{510}.
- **Check before acting, competitor side.** Professionals verify apparent flukes and test matchups with teammates before trusting a number [msa-practice-magicgg-big-data]{109}. No fetched account shows a competitor revising advice after it failed on later results.
- **Correction, rule-maker side.** A developer framework was revised after its elite group missed problem units and added a predicted-versus-actual check [msa-practice-riot-framework-update]{107}.

## Evidence by level

The family tables carry each entry's level. Two cautions for readers {inferred: aggregate}:

- "Independently measured" means examined by authors other than the proposers. It does not mean
  measured on competitive-game data. The cases are sequential ratings and non-transitive models
  [msa-estimation-elo-intransitivity]{200}[msa-estimation-elo-sparsity]{204}, change-point detectors
  [msa-temporal-vandenburg-cpd]{401}, consensus labelling [msa-units-motif]{504}, publication
  selection models [msa-gapobs-mcshane2016]{600} and capture-recapture [msa-gapobs-binette-mse]{603}. One outside
  critique compares drift-aware with batch learning [msa-temporal-window-dilemma]{406}. The temporal brief also reports outside critiques of
  paired tests [msa-temporal-zhu-timmermann]{415} and disputed comparability in forecasting
  tournaments [msa-temporal-tetlock-mellers-judging]{418}.
- Twenty-six of the 89 entries have a fetched application to competitive-game strategy data: U1 to U7, C1,
  C2, C7, C15, P1, P5, P7, P8, P9, P11, P13, H1, H2, D1, D6, D12, D13, V8 and V9 are marked "yes"
  above; of these D12 and V8 serve a rule-maker. "Yes" means a fetched source applies the family to such data, not
  that it was shown to work there. The remaining entries come from other fields, name no field,
  are marked not established, or are argued without data, as each row states.

Several sources appear under more than one handle and must not be counted twice: 104 and 300; 107 and
408 (handle 408 is named for the framework but records the update article); 206, 302 and 609; 109
and 613.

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
- *Can a model correct for what was not published?* Selection methods performed unevenly in simulation under realistic settings [msa-gapobs-mcshane2016]{600}, and one is not robust to other publication mechanisms [msa-gapobs-almalik-copas]{601}; the bounds approach avoids the assumption and reports only an interval [msa-gapobs-horowitz-manski]{602}.
- *Does overlap among sources reveal the unseen?* Only under an identifying assumption the data cannot test [msa-gapobs-binette-mse]{603}.
- *Is probability of being best a sound criterion?* One source accepts rankings read alongside certainty assessments [msa-gapchoice-mbuagbaw-sucra]{800}; the other proposes a ranking score while finding no major advantage over intervals [msa-gapchoice-rucker-pscore]{801}. Neither supports it used alone {inferred: aggregate}.
- *Does rebuilding past information sets matter?* Not over long samples in one example, though isolated periods diverged; the same source cites studies with large effects and suspects its own result may not generalise [msa-gapchoice-croushore-vintage]{810}.
- *Does grouping similar items improve forecasts?* In one study the gain from a clustered hierarchy came from having a hierarchy, not from which items were grouped [msa-gap2-zhang-hierarchy-clustering]{908}.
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
| Capture-recapture | Overlap among lists identifies the unseen, under an assumption the data cannot test [msa-gapobs-binette-mse]{603} | The assumed dependence cannot be guaranteed in convenience samples; use bounds [msa-gapobs-sun-crc-partial]{604} | qualifies |
| Adjusting for unseen results | Model the selection and adjust [msa-gapobs-mcshane2016]{600}[msa-gapobs-almalik-copas]{601} | Report bounds without the assumption [msa-gapobs-horowitz-manski]{602} | `{contested: how much untestable assumption is acceptable}` |
| Reporting an adjustment | Sensitivity analysis over assumed severity [msa-gapobs-mcshane2016]{600} | A single adjusted estimate with a test [msa-gapobs-almalik-copas]{601} | tension |
| Order effects | Vary with player strength [msa-gappilot-glickman-strength-ties]{702} | Additive and constant in plus-minus and crossed-effects models [msa-gappilot-kharrat-soccer-pm]{701}[msa-gappilot-abowd-mixed-effects]{703} | `{incommensurable: different outcomes}` |
| Scoring a completed table | Accuracy favours clipping probabilities to zero or one [msa-gappilot-massion-tennis-lowrank]{711} | Log loss penalises confident misses [msa-gappilot-ji-march-madness-mc]{710} | `{incommensurable: different scoring rules}` |
| Lineage trees | Borrowing and convergence distort them for artifacts [msa-gappilot-gabora-cultural-lineage]{715} | Robust at realistic borrowing levels in simulated language-like data [msa-gappilot-greenhill-horizontal]{716} | `{contested: whether tree-like descent holds for artifacts}` |
| Rank-probability summaries | Usable when read with certainty assessments [msa-gapchoice-mbuagbaw-sucra]{800} | No major advantage over intervals [msa-gapchoice-rucker-pscore]{801} | `{contested: whether they add information}` |
| Vintage sensitivity | Insensitive over long samples in one example; other studies cited with large effects [msa-gapchoice-croushore-vintage]{810} | (both reported by one source) | `{ambiguous: depends on model and revisions}` |
| Ranking metrics | Winner-only evaluation criticised [msa-gapchoice-trps-tournament]{808} | Pairwise-agreement metric rejected in favour of a position-weighted one [msa-gapchoice-battleroyale-rank-metrics]{809} | `{incommensurable: different tasks}` |
| Fixed versus mixed effects | Fixed-effects separation suffers limited-mobility bias; mixed-effects methods are said not to [msa-gappilot-abowd-mixed-effects]{703} | (both reported by one source) | `{ambiguous: trade-off not read}` |
| Clustered hierarchies | Clustering series gave accuracy gains over a two-level hierarchy [msa-gap2-zhang-hierarchy-clustering]{908} | The gain came from hierarchy structure, and the natural hierarchy stayed competitive [msa-gap2-zhang-hierarchy-clustering]{908} | qualifies; both reported by one source |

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
- No fetched source applies C8 to C12 or C16 to competitive-game or tournament data.
  {inferred: absence in sources read}
- No fetched description of the opposing strategies a competitor meets by round and record, or of
  how an entry field converts into a later-round field.
- Not found as described approaches: a player-plus-strategy effects model on game data; grouping
  strategies by response profile; scoping history by which named components changed; substituting
  realised inputs into a frozen forecast; a choice rule adjusted for the competitor's familiarity.
- No fetched source checks simulated matchup tables against human results, or examines ranking
  metrics when the ranked items are strategies whose population shifts.
- Pair prediction from component features has no entry of its own in job 3; U7 is the nearest.
- Not found: how narrative scenarios are constructed, scenario stress-testing practice, or an
  independent evaluation of either; per-unit response profiles in sport or games; granularity
  chosen by value of information or by outcome-guided clustering. None of U12, C17, P15 or H11
  has a fetched application to games. The two H11 sources are preprints. How the
  option-by-environment methods treat uncertainty was not read.
- Sub-mechanisms named by the challenge but not fetched: nearest-neighbour or kernel filling of
  cells; sequential-experiment forms of probability-of-being-best; optimal stopping; online
  aggregation of experts.
- No fetched source on per-unit against global boundaries, or declared against detected
  boundaries head to head.
- No fetched source on how many outcomes are needed to distinguish two choice rules.
- No fetched account of a competitor-side method being revised after its advice failed on later results.
- No formal design found for separating pilot skill from strategy strength.
- Methodology pages for several widely used aggregator sites were not obtained.
- Full texts were not obtained; only the first fetch tool was tried. See `acquisitions.md`.

## Vocabulary

Composed across the nine briefs' vocabulary sections. {inferred: aggregate}

| Concept | Terms by community |
|---|---|
| Unit | archetype, deck type, comp, character, hero; cluster, topic, family, species |
| Share of field | meta share, usage, presence, contest rate; prevalence, composition, variant frequency |
| Pair strength | matchup, matchup spread, matrix; paired comparison, payoff table, cell proportion |
| Borrowing | shrinkage, partial pooling, regularisation, ridge, borrowing strength, synthetic estimate |
| Who meets whom | matchmaking, comparison graph, tournament graph, selection |
| Cycles | rock-paper-scissors, intransitivity, cyclic component, counter |
| History validity | patch, snapshot, era; drift, break, regime, historical borrowing, discounting |
| Choosing | best deck, tier; best response, equilibrium mix, robust choice, best arm |
| Optimism of the top pick | winner's curse, optimizer's curse, post-decision surprise |
| Later-results testing | backtest, rolling origin, holdout, preregistration, out-of-sample; real-time or vintage data |
| Results that never appear | publication bias, selection model; nonresponse, missingness; right-truncation |
| Counting the unseen | capture-recapture, multiple systems estimation; occupancy, detection probability; nowcast |
| Stating what cannot be known | partial identification, identified set, bounds; sensitivity analysis |
| Moving between populations | transportability, external validity, covariate shift, domain shift, importance weighting |
| Separating the pilot | plus-minus, crossed effects, person and firm effects, movers, limited-mobility bias |
| Filling unseen pairs | matrix completion, low rank; neutral fill; simulation, self-play |
| A regime that returns | recurrent concept drift, concept repository |
| Declining to advise | reject option, selective prediction, abstention, coverage and risk; small-number suppression |
| Waiting | value of information, expected value of sample information |
| Many futures, no forecast | scenario analysis, what-if; uncertainty set, robust optimisation, scenario optimisation |
| Option by environment | genotype-by-environment interaction, stability analysis |
| How finely to split | state abstraction, hierarchy construction |
| Prior for the spread | heterogeneity prior, empirical prior, predictive prior |
| Likely the best | probability of being best, rank probability, SUCRA, P-score |
| Checking the checker | negative control, placebo; simulation-based calibration; anytime-valid inference |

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
- **2026-12-20, refresh 1** for coverage gaps named by an independent cross-model completeness
  challenge. Added entries U10, U11, C8 to C16, P10 to P13, H6 to H10, D14 to D20 and V10 to V17
  from three refresh briefs, dimensions S to Y and new values on C, E, L and M; updated counts,
  key findings, scenarios, contradictions and open questions. The 51 earlier entries are
  unchanged. The prior version is kept as `parent-v1.md`.
- **2026-12-20, correction 3** after the adversarial read and isolated evaluation of refresh 1.
  Folded H10 into H3 as a variant and moved D17 to job 3 as P14 (85 entries); labelled D20 and
  V14 as partly found; corrected a scenario that misapplied H5; restored inference markers;
  added four contradictions from the refresh briefs and corrected three; extended the
  vocabulary and the disconfirming analysis; added dimension values for agent simulation,
  synthetic data and per-region scope; stated the scope of dimensions T, U and W; recorded
  duplicate handles; named the change mode as refresh.
- **2026-12-20, correction 4** after the refresh re-check: five low wording items (one unsourced
  vocabulary term removed; the two rank-probability sources no longer placed on one side; the
  vintage item given both directions; two Frame and scenario phrasings softened).
- **2026-12-20, refresh 2** for four candidate principles a second completeness challenge found
  absent: added U12, C17, P15 and H11 from one refresh brief (89 entries), with new values on C
  and H. Three of the four are partly found.
- **2026-12-20, correction 5** after the adversarial read and isolated evaluation of refresh 2.
  Rewrote the four new rows so each states the candidate as posed and marks evidence as being for
  the nearest approach; narrowed C17 to representation and pointed its choice rule to D4 and D5;
  marked H11's placement under history as a transfer and added dimension Z; defined P15's
  parameterisation and marked its ambiguity; restored dropped caveats and one contradiction;
  removed two vocabulary terms not in any attestation; moved authoring history out of the body;
  marked the evidence cells of P11, D20 and V13 as being for the nearest approach and qualified
  P11's game-data cell; removed C16 from the reweighting recurrence; corrected which entries
  carry the strategic-response value; added one disconfirming item and extended the open
  questions.
  Earlier history of retired identifiers: C6 (an "endogenous field" family in the first draft)
  was retired in correction 1; D17 became P14 and H10 became a variant of H3 in correction 3.
