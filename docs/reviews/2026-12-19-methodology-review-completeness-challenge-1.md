---
description: Read when checking how complete the methodology review's domain map and draft sample were judged to be — the first blind completeness challenge, run cross-model before any depth research.
type: review
kind: research
summary: >
  Staged blind completeness challenge for methodology review
  methodology-review-deck-rankings-taxonomy-eras. A fresh Codex session on gpt-6.3-astra listed
  approach families blind (stage 1), compared them with the domain map and draft sample
  (stage 2), then judged empty dimension cells and held-out families (stage 3). Verbatim
  challenger output; adjudication lives in the review's loop record.
updated: 2026-12-19
key_findings:
  - "The challenger recorded 70 entries blind: 27 without a counterpart on the map, 19 on the map but unsampled, 24 sampled."
  - "Absences concentrate on the observation process behind published results, the field a competitor actually encounters, pilot effects, history mechanisms that survive a change, abstention and deferral, and evaluation that separates error sources."
  - "One of four held-out project families, ranking by probability of being best, was absent from the map; the challenger's blind list contained it."
  - "The challenger judged the exclusion of approaches without a pairwise layer circular, and the stated reasons for excluding dynamical rankings and bounded-depth reasoning unsound."
  - "Counts are observed counts under one challenger and one frame; they support no estimate of the total number of families."
---

# Completeness challenge 1 (verbatim challenger output)

Challenger: Codex CLI 0.179.0, model `gpt-6.3-astra`, effort high, through peeragent 0.35.0, one
session resumed across the three stages. Stage 1 ran in an empty directory outside the repository
with only the job, constraints, decisions, frame and cue. Residual cues: the frame's dimension
values; the challenger's own stored memory, not inspected; it reported using public literature
search and no repository files. The stage 2 input held the draft sample, its exclusions with
reasons, a short description of the current method and the domain map as verified on 2026-12-19.
The stage 3 input held the empty-cell list, four held-out project families and eight unsourced
candidates from the research evaluator.


---

## Stage 1 output

### Completeness challenge — stage 1, blind

#### Starting point — defending a failed recommendation

Suppose the competitor followed the advice and performed badly. These are the explanations I would want to distinguish before defending the recommendation.

| Failure explanation | What might have caught it |
|---|---|
| We grouped materially different strategies together. | Alternative unit definitions, membership uncertainty, within-group heterogeneity checks. |
| We mistook successful published entries for the entire field. | Explicit observation models, selection bounds, separate population definitions. |
| We forecast yesterday's field while competitors adapted. | Strategic response models, adoption dynamics, alternative field scenarios. |
| We attributed strong players' results to their strategies. | Player effects, within-player comparisons, skill standardization. |
| A handful of favorable matches produced an apparent winner. | Partial pooling, selection correction, uncertainty propagation. |
| We assumed strength was transitive despite counter-strategy cycles. | Interaction models, cycle-sensitive evaluation. |
| We discarded relevant history or retained obsolete evidence. | Mechanism-specific transfer, change detection, historical compatibility tests. |
| We optimized average wins when the competitor needed qualification. | Explicit tournament objectives and progression models. |
| The recommendation depended on an unknowable assumption. | Sensitivity analysis, partial identification, abstention. |
| The backtest benefited from information unavailable at decision time. | Publication-time reconstruction and prospective evaluation. |
| We evaluated predictions without evaluating decisions. | Action-level evaluation against explicit alternatives. |
| The competitor simply experienced an unfavorable realization. | Predictive distributions and repeated-event assessment. |

The last possibility matters. A bad realized outcome does not by itself establish a bad decision.

#### Scope and notation

The families below are **candidate mechanisms**, without ranking or endorsement.

- Dimension letters refer to the supplied frame. Only distinguishing dimensions are shown.
- **D = tournament records** and **R = competitor** apply throughout unless specified.
- **†** denotes an additional dimension value proposed for the frame.
- **GK** denotes a construction from general statistical or decision-theoretic knowledge. It is a proposal for this problem, without a claim of demonstrated tournament effectiveness.
- Linked sources establish the underlying mechanism in their original domain. Its transfer to this problem remains a proposal.
- Conditional families explicitly depend on information that might be absent from public records.

### Pass 1

#### Job 1 — Group entries into strategies · D5

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 1.1 | Human-defined strategy taxonomy | Specify recognizable components, exclusions and functional roles that determine each entry's category. GK | A people · B hard/hierarchical · C component/role |
| 1.2 | Classification from labelled examples | Learn the mapping from published compositions to previously assigned strategy labels. GK | A labelled examples · B probabilistic single · C component/context |
| 1.3 | Composition-based clustering | Discover groups by similarity between entries' component inventories without supplying category names beforehand. GK | A data · B hard/hierarchical · C component |
| 1.4 | Latent strategy mixtures | Represent an entry as a combination of recurring component packages, allowing hybrids to contribute to several strategies. [Blei et al.](https://www.jmlr.org/papers/v3/blei03a.html) | A data · B mixed · C co-occurrence |
| 1.5 | Reconciliation of competing annotations | Infer underlying categories from overlapping, fallible published classifications and estimated annotator disagreement. [Dawid and Skene](https://rss.onlinelibrary.wiley.com/doi/abs/10.2307/2346806) | A reconciliation · B probabilistic single · Q interval |
| 1.6 | Exact-selection analysis | Treat each distinct submitted composition as its own strategy and leave generalization to subsequent statistical models. GK | A no one · B hard · C fixed by selection |
| 1.7 | Continuous composition analysis | Eliminate discrete strategy categories and estimate outcomes directly over representations of submitted compositions. GK | A no one · B continuous† · C component/context |

#### Job 2 — Estimate the current and upcoming field · D2

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 2.1 | Published-entry prevalence | Estimate composition directly from observed entry frequencies, explicitly defining the population as published entries. GK | G ignored · H snapshot · Q sample count/interval |
| 2.2 | Target-population standardization | Reweight observed events or entrants to resemble a specified target mix of regions, skill levels or tournament types supported by public data. GK | G reweighted · H snapshot · F across groups |
| 2.3 | Dynamic prevalence forecasting | Treat strategy shares as a changing composition and extrapolate their estimated temporal dynamics. GK | H trend · J evolving parameter · K hierarchical |
| 2.4 | Strategic response forecasting | Predict adoption from the incentives competitors face when responding to the expected field and observed matchup advantages. GK | H strategic response · Q scenarios |
| 2.5 | Publication-selection modelling | Jointly model underlying strategy prevalence and the process through which entries become observable, conditional on defensible publication assumptions. GK | G observation model† · H snapshot · Q interval/scenarios |
| 2.6 | Partially identified field | Derive all field compositions consistent with observations and declared limits on missingness or differential publication. [Manski](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-061109-080359) | G bounded set · H snapshot · Q identified set |
| 2.7 | Tournament encounter distribution | Estimate opponent exposure conditional on round, record and pairing structure, allowing the encountered field to differ from the entry distribution. GK | G stratified/reweighted · H snapshot · target encounter population† |

#### Job 3 — Estimate pairwise strength · D1

The prior or structural restriction is explicit here because identical-looking matchup estimates can embody substantially different evidence assumptions.

| ID | Family | Principle and prior | Distinguishing dimensions |
|---|---|---|---|
| 3.1 | Independent matchup estimation | Estimate each pairing solely from its own observations, leaving unsupported pairings unresolved and using no cross-pair prior. GK | E per pair · F none · Q count/interval |
| 3.2 | Fixed-reference Bayesian estimation | Give each pairing an independently declared prior, such as symmetric prior mass around an even matchup, before incorporating its results. GK | E per pair · F none · Q interval |
| 3.3 | Empirical credibility pooling | Estimate how much credibility each pairing receives relative to a shared population distribution learned from other pairings. [Actuarial credibility theory](https://openacttexts.github.io/LDAVer2/ChapCredibility.html) | E per pair · F pooled mean · Q interval |
| 3.4 | Transitive latent strength | Infer one strength parameter per strategy and derive matchup probabilities from strength differences, imposing a common ordering. [Chen and Joachims](https://www.cs.cornell.edu/people/tj/publications/chen_joachims_16a.pdf) | E per unit · F model prediction |
| 3.5 | Baseline strength with matchup exceptions | Learn general strength alongside pair-specific deviations whose prior shrinks toward the baseline prediction. GK | E unit plus interaction · F model prediction |
| 3.6 | Latent counter-strategy geometry | Represent strategies through interacting latent attributes capable of generating systematic non-transitive matchup cycles. [Chen and Joachims](https://www.cs.cornell.edu/people/tj/publications/chen_joachims_16a.pdf) | E unit plus interaction · F model prediction · latent geometry† |
| 3.7 | Composition-conditioned strength | Predict outcomes from the components or functional attributes of both entries, placing regularization on shared component effects. GK | E component parameters† · F model prediction · C component/role |
| 3.8 | Player-adjusted strategy effects | Estimate player and strategy contributions jointly, using repeated identifiable participants and appropriate regularization to separate their information where possible. GK | E player plus strategy† · G skill stratified · F across groups |
| 3.9 | Local analogue estimation | Estimate sparse matchups from empirically similar observed matchups without imposing one global strength equation. GK | E none · F across similarity neighborhoods† · Q interval |

#### Job 4 — Determine admissible history · D6

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 4.1 | Declared-regime reset | Discard observations preceding a publicly identifiable change in the governing environment. GK | I declared · J hard cut · K global |
| 4.2 | Mechanism-specific invalidation | Remove historical evidence only where changed components, legality or interactions invalidate the original comparison. GK | I declared · J hard cut · K per unit/pair† |
| 4.3 | Continuous evidence depreciation | Reduce the influence of historical observations according to elapsed time without asserting a particular break date. GK | I none · J soft weight · K global/per unit |
| 4.4 | Evolving latent strength | Allow underlying strength or prevalence parameters to move over time while carrying forward uncertainty about their previous state. GK | I none · J evolving parameter · K hierarchical |
| 4.5 | Empirical change-point detection | Infer discontinuities from the observed sequence and condition the relevance of older evidence on the inferred regime. [Adams and MacKay](https://lips.cs.princeton.edu/bibliography/adams2007changepoint/) | I detected · J hard/soft · K global/per unit |
| 4.6 | Compatibility-based historical borrowing | Borrow from previous environments according to the estimated agreement between historical and current evidence. [Hobbs et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4007051/) | I declared/detected · J agreement-dependent · K hierarchical |
| 4.7 | Conditional historical exchangeability | Retain all history under an explicit assumption that conditioning on relevant observed features makes the environment changes immaterial. GK | I none · J unrestricted retention† · K hierarchical |

#### Job 5 — Convert estimates into a choice · D3

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 5.1 | Expected matchup performance | Select the strategy with the highest field-weighted expected result under the supplied point estimates. GK | L average · M ignored · N single/ranked |
| 5.2 | Posterior expected utility | Integrate the competitor's utility over the joint uncertainty in field composition, strength and realized results before choosing. GK | L average/threshold · M integrated distribution† · N single/ranked |
| 5.3 | Qualification or placement probability | Model tournament progression and maximize the probability of reaching a specified finish or qualification threshold. GK | L rank/threshold · M integrated distribution† · N single/ranked |
| 5.4 | Downside-sensitive choice | Evaluate strategies by performance in the unfavorable portion of their predictive outcome distributions. GK | L tail · M integrated distribution† · N single/ranked |
| 5.5 | Robust worst-case choice | Maximize the minimum attainable performance over an explicit set of defensible fields and matchup matrices. GK | L worst case · M ambiguity region · N single/mixture |
| 5.6 | Minimax regret | Minimize the largest opportunity loss relative to the best strategy that could have been chosen in each admissible environment. [Manski](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-061109-080359) | L worst-case regret† · M ambiguity region · N single/mixture |
| 5.7 | Equilibrium or unexploitable selection | Find a distribution over strategies that limits the advantage available to opponents responding strategically. [Dudík et al.](https://arxiv.org/abs/1502.06362) | L stability against deviation · N mixture · H strategic |
| 5.8 | Evolutionary persistence ranking | Rank strategies by their long-run presence under a specified process of competitive replacement and adaptation. [Omidshafiei et al.](https://arxiv.org/abs/1903.01373) | L long-run support · N ranked · H strategic |
| 5.9 | Non-dominated decision set | Retain strategies that cannot be eliminated across the declared objectives or admissible environments and expose the remaining trade-offs. GK | L multiple objectives† · M set/shown · N non-dominated set |
| 5.10 | Evidence-gated abstention | Issue a definitive pick only when its estimated advantage clears a declared evidential or practical threshold. GK | L threshold · M corrected/set · N abstention†/narrative |

A mixture here can describe randomizing the selection **before registration**. It does not assume the player can change strategies during an event.

#### Job 6 — Validate advice against later results · D4

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 6.1 | Forward probability scoring | Reconstruct forecasts at successive historical cutoffs and score later observed outcomes using a proper probability scoring rule. [Rolling origins](https://otexts.com/fpp3/tscv.html) · [Proper scoring rules](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) | O probabilities · P later fixed plan · Q interval |
| 6.2 | Calibration and coverage assessment | Compare forecast probabilities or predictive ranges with subsequent empirical frequencies across repeated eligible cases. GK | O probabilities · P later fixed plan/continuous · Q interval |
| 6.3 | Forward ranking validation | Compare predicted orderings with subsequently observable relative performance under a consistent comparison population. GK | O ranking · P later fixed plan |
| 6.4 | Historical decision replay | Reconstruct the recommendation available before each event and compare its later supported performance with predetermined alternative rules. GK | O chosen action · P later fixed plan · Q interval/scenarios |
| 6.5 | Observational policy evaluation | Estimate the value of a recommendation policy from logged choices and outcomes using selection probabilities, outcome models or both, subject to overlap and confounding assumptions. [Dudík et al.](https://arxiv.org/abs/1103.4601) | O chosen action · G reweighted · P later fixed plan |
| 6.6 | Prospective frozen forecasts | Commit predictions, decisions, eligible events and scoring procedures before future results become available. GK | O probabilities/ranking/action · P later fixed plan |
| 6.7 | Sequential performance monitoring | Continuously accumulate evidence about forecast or decision performance using an inference procedure designed for repeated inspection. [Howard et al.](https://arxiv.org/abs/1810.08240) | O probabilities/action · P continuous · Q interval |
| 6.8 | Regime-transfer validation | Evaluate performance separately on later releases, bans and other environmental changes to test whether historical transfer assumptions survive them. GK | O probabilities/ranking/action · P later fixed plan · I declared/detected |

### Pass 2 — Additional families

The second pass changes the underlying mechanism by reconsidering what was observed, what constitutes a strategy, what historical information survives, and what evidence a later event can provide.

#### Job 1 — Additional definitions of strategy identity

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 1.8 | Matchup-behavior equivalence | Group entries whose estimated responses to opponents are sufficiently similar, even when their components differ, using historical training data alone. GK | A data · B hard/probabilistic · C competitive response† |
| 1.9 | Strategy lineage reconstruction | Define identity through inferred descent between successive published builds, allowing branches, substitutions and mergers across releases. GK | A data/people · B hierarchical · C historical descent† |

The first asks whether entries behave alike. The second asks whether they are successive versions of the same strategy.

#### Job 2 — Additional field-estimation mechanisms

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 2.8 | Multiple-source capture–recapture | Estimate unseen entries from overlap between independently collected public result sources, conditional on record linkage and capture-dependence assumptions. [Multiple-source epidemiological registries](https://pubmed.ncbi.nlm.nih.gov/10025483/) | G observation model† · H snapshot · Q interval/scenarios |
| 2.9 | Publication-delay nowcasting | Infer the eventual published composition of recent events from historical delays between tournament occurrence and publication. [McGough et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1007735) | H snapshot · G delayed observation† · Q interval |
| 2.10 | Detection-adjusted strategy occupancy | Estimate whether strategies are present across event populations using repeated observation opportunities and a separate probability of detection. [MacKenzie et al.](https://www.usgs.gov/publications/estimating-site-occupancy-colonization-and-local-extinction-when-a-species-detected) | G observation model† · H snapshot/trend · target presence† |
| 2.11 | Player-level adoption transitions | Forecast aggregate shares from observed switching, retention and return patterns among recurring identifiable competitors. GK | H trend · G stratified · F across groups · player transitions† |
| 2.12 | Success-driven imitation | Model adoption as a response to the visibility and recent success of published strategies, including persistence and diffusion. GK | H strategic response · behavioral diffusion† · Q scenarios |

These address different missing information. Delay models concern eventual publication, capture–recapture concerns unseen units, and occupancy concerns presence. Occupancy alone does not establish entrant shares.

#### Job 3 — Additional strength-estimation mechanisms

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 3.10 | Within-player crossover comparison | Use competitors who switch strategies as their own comparison controls, estimating differences from comparable observed opposition and environments. GK | E strategy contrast† · G skill stratified · F none/across groups |
| 3.11 | Partially identified matchup strength | Bound matchup performance over plausible allocations of unobserved results, player-selection effects or missing opponents without fixing a unique probability model. [Partial identification](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-061109-080359) | E per pair · G bounded set · Q identified set |
| 3.12 | Distribution over player-specific matchup effects | Model each pairing as a distribution of heterogeneous effects across pilots or skill groups, then standardize to the intended competitor population. GK | E player–strategy interaction† · F across groups · G stratified |

These distinguish average strategy associations, within-player comparisons and heterogeneous performance. Public participant identity and switching behavior determine whether the latter two are supportable.

#### Job 4 — Additional ways of admitting history

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 4.8 | Recurring-regime retrieval | Retrieve older environments resembling the current one, allowing distant observations to regain relevance after intervening incompatible periods. GK | I detected · J similarity-dependent† · K global/per unit |
| 4.9 | Modular evidence inheritance | Retain historical information about unchanged components or interactions while rebuilding estimates for combinations affected by a release. GK | I declared · J selective transfer† · K component/interaction† |
| 4.10 | Historical model competition | Maintain competing hypotheses about which history applies and combine their predictions according to accumulated out-of-time evidence. GK | I declared/detected/none · J predictive model weighting† · K hierarchical |

The distinction is between retrieving a similar environment, transferring a surviving mechanism, and maintaining uncertainty over the historical model itself.

#### Job 5 — Additional choice mechanisms

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 5.11 | Selection-adjusted winner comparison | Estimate or bound the optimism introduced by searching many candidate strategies before declaring the apparent leader. GK | L average · M corrected for selection · N single/tiers |
| 5.12 | Satisficing under multiple constraints | Identify strategies meeting explicit minimum requirements across several relevant matchups, field scenarios or performance objectives. GK | L threshold · M set/shown · N feasible set† |
| 5.13 | Probability of being optimal | Choose or rank strategies by the proportion of plausible environments in which each would be the best available action. GK | L probability of optimality† · M integrated distribution† · N single/ranked |
| 5.14 | Value-of-information deferral | Compare committing now with waiting for another scheduled public result when the registration deadline permits a later decision. GK | L expected utility · M adaptive · N defer† |

The final family assumes only passive arrival of further public evidence. It does not introduce private testing or experimental play.

#### Job 6 — Additional validation mechanisms

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 6.9 | Publication-vintage reconstruction | Rebuild each historical decision using only the records and revisions actually available at its cutoff, then measure the effect of later backfill. [Surveillance evaluation guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC13637922/) | O probabilities/action · P later fixed plan · availability time† |
| 6.10 | Bounded decision evaluation | Evaluate the range of possible recommendation advantages consistent with later observations and unresolved counterfactual outcomes. [Manski](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-061109-080359) | O chosen action · G bounded set · P later fixed plan · Q identified set |
| 6.11 | Selective recommendation evaluation | Measure both the fraction of events receiving advice and the subsequent error or loss among those receiving it. GK | O chosen action · P later fixed plan · coverage of advice† |
| 6.12 | Mechanism-specific forecast decomposition | Re-evaluate the frozen recommendation after substituting separately observed later field information, matchup information or classifications to attribute the failure where supported. GK | O action/components† · P later fixed plan · Q scenarios |
| 6.13 | Negative-control falsification | Predefine comparisons that should contain no predictive advantage and investigate whether apparent gains reveal leakage or selection artifacts in later evaluation. GK | O validity of evaluation† · P later fixed plan |

### Adjacent-field search

These are the transfers that emerged from searching neighboring fields while keeping the decision problem fixed.

| Adjacent field | Corresponding problem | Mechanism transferred | Families |
|---|---|---|---|
| [Actuarial pricing](https://openacttexts.github.io/LDAVer2/ChapCredibility.html) | Pricing a risk with little individual experience | Credibility-weighted borrowing from a population | 3.3 |
| [Epidemiological surveillance](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1007735) | Estimating current incidence before reporting completes | Delay-aware nowcasting | 2.9, 6.9 |
| [Wildlife population monitoring](https://www.usgs.gov/publications/estimating-site-occupancy-colonization-and-local-extinction-when-a-species-detected) | Distinguishing absence from failed detection | Separate occurrence and observation processes | 2.10 |
| [Disease registries](https://pubmed.ncbi.nlm.nih.gov/10025483/) | Estimating cases missed by every available source | Multiple-source capture–recapture | 2.8 |
| [Clinical trial design](https://pmc.ncbi.nlm.nih.gov/articles/PMC4007051/) | Deciding whether historically observed controls remain comparable | Compatibility-dependent borrowing | 4.6 |
| [Recommender systems](https://arxiv.org/abs/1103.4601) | Evaluating decisions when only selected actions have recorded rewards | Off-policy evaluation | 6.5 |
| [Treatment policy under ambiguity](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-061109-080359) | Choosing when observational evidence cannot identify a unique optimum | Partial identification and regret criteria | 2.6, 3.11, 5.6, 6.10 |
| [Multi-agent evaluation](https://arxiv.org/abs/1903.01373) | Comparing agents in games with cyclic dominance | Evolutionary stationary support | 5.8 |
| [Sequential inference](https://arxiv.org/abs/1810.08240) | Evaluating performance while repeatedly inspecting accumulating evidence | Time-uniform uncertainty statements | 6.7 |

### Missing dimensions in the supplied frame

Several distinctions survive even when two families receive identical values on A–R.

| Proposed dimension | Values | Why it matters |
|---|---|---|
| **S — Target population** | Published entries, all entrants, expected opponents, qualifying opponents, comparable pilots | These represent different quantities even when computed from identical records. |
| **T — Observation mechanism** | Complete conditional sample, delayed publication, outcome-dependent publication, imperfect detection, overlapping sources | Each mechanism supplies different information about what remains unobserved. |
| **U — Strength estimand** | Observed association, standardized performance, within-player contrast, player-specific performance | A strong observed strategy and a beneficial strategy switch are distinct claims. |
| **V — Structural assumptions** | Exchangeability, transitivity, sparse exceptions, latent geometry, component composition | These determine how unsupported matchups acquire estimates. |
| **W — Historical transfer unit** | Entire environment, strategy, pairing, component, interaction | A release can invalidate different levels independently. |
| **X — Information timing** | Event occurrence, publication, revision, decision deadline | Temporal validation requires knowing when evidence became usable. |
| **Y — Decision commitment** | Mandatory pick, shortlist, abstention, deferral, randomized commitment | These change which decisions are feasible. |
| **Z — Operational and audit burden** | Required identifiers, source overlap, manual maintenance, fitting cost, reproducibility of intermediate evidence | A mechanism's feasibility for one maintainer depends on more than its statistical form. |

### Evidence and feasibility boundaries

The following limitations apply across both passes.

- **Unknown entrants.** Published results cannot uniquely identify field composition without observation assumptions or additional public information.
- **Unknown counterfactuals.** Later results rarely reveal what the same competitor would have achieved with every alternative strategy.
- **Unobserved skill.** Player adjustment and crossover designs depend on reliable identities, repeated observations and contextual comparability.
- **Unavailable historical snapshots.** A retrospective event date alone cannot establish which results were publicly available before registration.
- **Sparse or disconnected comparisons.** Predictions for unsupported pairings depend on structural assumptions and priors. Their provenance is part of the estimate.
- **Changing environments.** Forecast evaluation on one stable period cannot establish transfer across future rule changes.
- **Auditability.** Any local implementation could preserve source identifiers, publication and retrieval dates, input hashes, classification versions, exclusion reasons, model specifications, priors, calibration periods and frozen decisions alongside the report.

#### Coverage

| Job | Pass 1 | Pass 2 | Total |
|---|---:|---:|---:|
| Strategy identity | 7 | 2 | 9 |
| Field estimation | 7 | 5 | 12 |
| Pairwise strength | 9 | 3 | 12 |
| Historical admissibility | 7 | 3 | 10 |
| Decision rule | 10 | 4 | 14 |
| Validation | 8 | 5 | 13 |
| **Total** | **48** | **22** | **70** |

These are candidate families for completeness review. Some are complementary mechanisms that can coexist within one approach.

**Handback:** No repository files searched or edited. Public literature searches completed. No implementation or tests were requested for this blind stage. The direct `peeragent inbox` invocation failed its repository trust check, so launcher messages could not be verified.
---

## Stage 2 output

### Stage 2 — Blind-list comparison

I retained all 70 recorded entries from stage 1. The comparison uses the **principle of the approach** as the matching criterion. Sharing a dimension value alone does not establish a match.

#### 1. Classification summary

| Job | (i) Absent | (ii) Mapped, unsampled | (iii) Sampled | Recorded |
|---|---:|---:|---:|---:|
| Strategy identity | 2 | 3 | 4 | 9 |
| Field estimation | 8 | 0 | 4 | 12 |
| Pairwise strength | 4 | 2 | 6 | 12 |
| Admissible history | 4 | 3 | 3 | 10 |
| Decision rule | 4 | 6 | 4 | 14 |
| Validation | 5 | 5 | 3 | 13 |
| **Total** | **27** | **19** | **24** | **70** |

These are counts of recorded entries after assigning each to a principle-level match. They are not counts of independent principles. Several recorded entries collapse together, as detailed below.

**Classification conventions**

- Sampled includes the draft's expressly named simpler baselines.
- The current method remains separate from the proposed sample. **Current** identifies coverage supplied by that method.
- **Gap** identifies a dimension value missing from the proposed sample, including proposed extensions to the frame.
- **Partial** identifies a principle-level match whose documented implementation or target is narrower than the recorded entry.
- A concern mentioned in the map without an approach for addressing it does not constitute a mapped family.

#### 2. Complete crosswalk

### Job 1 — Strategy identity · D5

| Recorded family | Class | Map | Assessment |
|---|---|---|---|
| 1.1 Human-defined strategy taxonomy | iii | U1, U6 | Expert signatures and functional categories are both sampled. |
| 1.2 Classification from labelled examples | ii | U2 | **Gap:** A labelled examples, B probabilistic single membership. |
| 1.3 Composition-based clustering | ii | U3 | **Current**, subject to its subgroup and cluster gates. No clear additional A–R value, although the standalone use of discovered groups remains untested. |
| 1.4 Latent strategy mixtures | iii | U4 | Direct match. |
| 1.5 Reconciliation of competing annotations | iii | U8 | Direct match. |
| 1.6 Exact-selection analysis | ii | Job 1 opening provision, no identifier | **Gap:** C fixed by selection. This retains distinct selections as discrete statistical units. |
| 1.7 Continuous composition analysis | iii | U7 | Direct component-vector modelling. |
| 1.8 Matchup-behavior equivalence | i | — | Groups entries by competitive response profiles. U9 permits results as evidence but supplies no such grouping mechanism. |
| 1.9 Strategy lineage reconstruction | i | — | Defines identity through historical descent and branching. Continuity appears only as an open concern. |

**Distinction worth preserving:** Exact-selection analysis retains a separate discrete identity per build. U7 can eliminate discrete identities altogether. Those approaches produce different evidence structures for subsequent estimation.

### Job 2 — Field estimation · D2

| Recorded family | Class | Map | Assessment |
|---|---|---|---|
| 2.1 Published-entry prevalence | iii | C1 | Direct match through the simpler baseline. |
| 2.2 Target-population standardization | iii | C5 | Direct match, conditional on available target information. |
| 2.3 Dynamic prevalence forecasting | iii | C3, C4 | C3 samples the general extrapolation principle. C4 remains an unsampled formulation with different assumptions about temporal dependence. |
| 2.4 Strategic response forecasting | iii | C7 | Partial. Anticipating competitors' responses is sampled through practitioner inference. Formal adoption-response modelling remains unspecified. |
| 2.5 Publication-selection modelling | i | — | Directly models how outcomes influence publication probability. The map explicitly records this absence. |
| 2.6 Partially identified field | i | — | Bounds missing entrant shares under alternative publication mechanisms. P6 addresses a different target. |
| 2.7 Tournament encounter distribution | i | — | Models record-dependent opponent exposure and pairing processes. D9 supplies a downstream objective. |
| 2.8 Multiple-source capture–recapture | i | — | Infers unseen entries from public-source overlap. |
| 2.9 Publication-delay nowcasting | i | — | Estimates eventual publication using reporting-delay distributions. |
| 2.10 Detection-adjusted strategy occupancy | i | — | Separates strategy presence from detection probability. Presence alone does not recover entrant shares. |
| 2.11 Player-level adoption transitions | i | — | Forecasts shares from individual switching and retention behavior. |
| 2.12 Success-driven imitation | i | — | Forecasts adoption from visibility and copying of successful strategies. Feedback is mentioned as a concern only. |

The **largest cluster of omissions** concerns the observation process. The map covers counting published entries, adjusting their weights and forecasting changes in their shares. It has considerably less coverage of the mechanisms determining which entries became visible in the first place.

The eight absent entries do not imply eight equally independent or feasible field estimators. Several belong to the broader observation-process family, with different identification mechanisms and different data requirements.

### Job 3 — Pairwise strength · D1

| Recorded family | Class | Map | Assessment |
|---|---|---|---|
| 3.1 Independent matchup estimation | iii | P1 | Direct match. |
| 3.2 Fixed-reference Bayesian estimation | ii | P2 | Partial. Same shrinkage principle, with an externally fixed prior center instead of an estimated pooling target. **Gap:** prior provenance is outside the frame. |
| 3.3 Empirical credibility pooling | ii | P2 | **Current** at family level. **Gap:** F pooled mean remains a distinct unsampled target if the comparator uses only model-predicted priors. |
| 3.4 Transitive latent strength | iii | P3, P4 | Direct match. |
| 3.5 Baseline strength with matchup exceptions | iii | P5, P2 | P5 covers the interaction structure. P2 covers shrinkage toward a baseline prediction. |
| 3.6 Latent counter-strategy geometry | iii | P5 | Direct match at the non-transitive structural level. |
| 3.7 Composition-conditioned strength | iii | U7 | Cross-job match. U7 explicitly predicts outcomes from component vectors, although no dedicated P identifier exists. |
| 3.8 Player-adjusted strategy effects | i | — | Jointly estimates pilot and strategy contributions. P7 stratifies or reweights without specifying this separation. |
| 3.9 Local analogue estimation | i | — | Transfers outcomes through neighborhoods of similar matchups. U5 supplies a possible representation without specifying this estimator. |
| 3.10 Within-player crossover comparison | i | — | Identifies comparisons using strategy changes within recurring participants. |
| 3.11 Partially identified matchup strength | iii | P6 | Partial. The mapped example identifies possible rankings. The recorded family includes bounds on matchup probabilities under missingness and selection. |
| 3.12 Distribution over player-specific matchup effects | i | — | Models heterogeneous pilot–strategy interactions and their distribution. P7 does not establish individual fit. |

**Important qualification:** Calling P7 “skill separation” in the sample overstates what the mapped P7 describes. Skill stratification, joint player-effect estimation, within-player identification and heterogeneous pilot fit answer different questions.

### Job 4 — Admissible history · D6

| Recorded family | Class | Map | Assessment |
|---|---|---|---|
| 4.1 Declared-regime reset | ii | H1 | **Current.** I declared is absent from the alternative sample itself. |
| 4.2 Mechanism-specific invalidation | ii | H1 | **Current**, partially. **Gap:** K per-pair or component-specific invalidation extends beyond the mapped treatment of scope. |
| 4.3 Continuous evidence depreciation | iii | H2 | Direct match. |
| 4.4 Evolving latent strength | iii | H4 | Direct match. |
| 4.5 Empirical change-point detection | ii | H3 | **Current.** I detected is absent from the alternative sample itself. |
| 4.6 Compatibility-based historical borrowing | iii | H5 | Direct match. |
| 4.7 Conditional historical exchangeability | i | — | Retains history under explicitly modelled invariance assumptions. I none also occurs elsewhere, but unrestricted conditional retention has no mapped treatment. |
| 4.8 Recurring-regime retrieval | i | — | Distant evidence can regain relevance when a historical environment recurs. |
| 4.9 Modular evidence inheritance | i | — | Transfers information about surviving components and interactions into changed combinations. |
| 4.10 Historical model competition | i | — | Weights competing historical-validity models using accumulated predictive evidence. |

H2's averaging over windows partially overlaps 4.10. The distinction is whether the method averages predetermined history lengths or learns how much to trust competing explanations of historical relevance.

Likewise, 4.2 and 4.9 are adjacent. Selective invalidation determines which comparisons survive. Modular inheritance reconstructs evidence for changed or previously unseen comparisons from surviving mechanisms.

### Job 5 — Choice · D3

| Recorded family | Class | Map | Assessment |
|---|---|---|---|
| 5.1 Expected matchup performance | ii | D1 | **Current.** L average and M ignored are covered by the comparator. |
| 5.2 Posterior expected utility | i | — | Integrates joint uncertainty and utility at decision time. **New M value:** integrated predictive or posterior distribution. |
| 5.3 Qualification or placement probability | iii | D9 | Direct match. |
| 5.4 Downside-sensitive choice | iii | D5 | Direct match for the tail-risk portion. |
| 5.5 Robust worst-case choice | ii | D4 | **Current**, for the worst opposing pairing. Broader ambiguity over field shares and strengths remains unspecified. |
| 5.6 Minimax regret | ii | D4 | **Gap:** regret relative to each state's best alternative differs from the comparator's absolute worst-pair objective. |
| 5.7 Equilibrium or unexploitable selection | iii | D6 | Direct match. |
| 5.8 Evolutionary persistence ranking | ii | D7 | **Gap:** L long-run support. Neither D6 nor C7 supplies this objective. |
| 5.9 Non-dominated decision set | ii | D11 | **Current.** M shown and N non-dominated set are covered by the comparator. |
| 5.10 Evidence-gated abstention | i | — | Makes withholding a recommendation an explicit action. |
| 5.11 Selection-adjusted winner comparison | iii | D2 | Direct match. |
| 5.12 Satisficing under multiple constraints | ii | D12 | Partial. **Gap:** competitor-specific feasibility sets and minimum acceptable performance across constraints. |
| 5.13 Probability of being optimal | i | — | Maximizes the probability of choosing the best available strategy across uncertain environments. |
| 5.14 Value-of-information deferral | i | — | Values waiting for scheduled public evidence before commitment. D3 controls acquisition, which is a different lever. |

Two qualifications matter here.

First, posterior expected utility can collapse to D1 under particular linear-utility and expectation assumptions. Its additional principle becomes visible when utility is nonlinear, field and matchup uncertainty interact, or uncertainty affects the action.

Second, the probability of obtaining a tournament rank in D9 differs from the probability that a strategy is the optimal action in an uncertain environment in 5.13.

### Job 6 — Validation · D4

| Recorded family | Class | Map | Assessment |
|---|---|---|---|
| 6.1 Forward probability scoring | ii | V1, V2, V3 | **Current.** Proper scoring, forward evaluation and a fixed protocol are covered. |
| 6.2 Calibration and coverage assessment | ii | V1 | **Current** at family level. Explicit interval-coverage validation remains unspecified. |
| 6.3 Forward ranking validation | i | — | **Gap:** O ranking exists in the frame without a corresponding evaluation family. |
| 6.4 Historical decision replay | iii | V5 | Direct match at the action-value level. |
| 6.5 Observational policy evaluation | iii | V5 | Direct match through logged-policy evaluation. |
| 6.6 Prospective frozen forecasts | ii | V3 | **Current** at the commitment-principle level. Genuinely prospective forecasts remain a distinct temporal implementation. |
| 6.7 Sequential performance monitoring | iii | V8 | Partial. Continuous checking is sampled. Repeated-inspection-valid inference is an additional requirement absent from V8's description. |
| 6.8 Regime-transfer validation | ii | V2 | Partial, **Current** at blocked-validation level. **Gap:** explicit testing of transfer across environmental regimes. |
| 6.9 Publication-vintage reconstruction | ii | V2, V3 | Partial. **Gap:** reconstructing publication availability and revisions requires an additional information-time dimension. |
| 6.10 Bounded decision evaluation | i | — | Bounds decision value when later observations cannot identify counterfactual results. |
| 6.11 Selective recommendation evaluation | i | — | Evaluates both recommendation frequency and conditional loss when advice is issued. |
| 6.12 Mechanism-specific forecast decomposition | i | — | Attributes failures by substituting later supported information into frozen decision components. |
| 6.13 Negative-control falsification | i | — | Tests whether the evaluation generates apparent advantages where none should be observable. |

The publication-vintage match is deliberately generous to V2 and V3. A temporally ordered dataset can still contain records published or revised after the simulated cutoff. The supplied current-method description does not establish that its six rolling origins reconstruct those historical information sets.

#### 3. Families that collapse or overlap

### Within my recorded list

These entries should not be counted as wholly independent families when measuring coverage breadth.

| Recorded entries | Consolidation |
|---|---|
| 3.2, 3.3 | Cell shrinkage with different prior provenance and pooling assumptions. |
| 3.5, 3.6 | Non-transitive interaction structure, with different restrictions on the interaction matrix. |
| 4.1, 4.2 | Declared-event invalidation with different scope and dependency rules. |
| 6.1, 6.2 | Probability forecast evaluation with complementary scoring and calibration diagnostics. |
| 6.4, 6.5 | Action-value evaluation with different identification assumptions. |
| 6.8, 6.9 | Extensions of temporal validation, varying the transfer target and information available at each origin. |

Some principles recur across jobs without making the jobs interchangeable. Examples include partial identification in 2.6, 3.11 and 6.10, and individual-level longitudinal information in 2.11 and 3.10.

### Within the drafted sample

| Sampled entries | Assessment |
|---|---|
| **P3 and P4** | Scalar latent strength is shared. Sequential updating changes the temporal mechanism. Counting them as independent structural alternatives overstates D1 breadth. |
| **P4 and H4** | The same evolving-rating principle can satisfy both entries. They cover different decisions but should not count as independent discoveries. |
| **C1 and H2** | Latest-window counting with a hard cutoff is an instance of the window-based history mechanism applied to field estimation. |
| **C5 and P7** | Both can implement standardization or reweighting. The target population and statistical object differ. |
| **C7 and P9** | Both involve practitioner judgement. P9 adds private testing in its documented form, which is a separate evidence source. |
| **D4 and D5** | Worst-case optimization over a distributional ambiguity set belongs to the same robust optimization principle as D4. Tail-functional optimization remains distinguishable. |
| **D2 and V7** | Both address optimism induced by selection. D2 concerns the chosen action and V7 concerns the selected evaluation configuration. |
| **U1 and U6** | Both can be implemented by human-authored rules. Their identity criteria remain substantively different, so they need not collapse. |
| **U9 and other unit families** | U9 is a framework for specifying identity and evidence. It can accompany several grouping methods without independently generating labels. |
| **V4, V5, V7 and V8** | These operate on different layers of evaluation. They can coexist within one protocol. Four sampled entries do not imply four mutually substitutable validation designs. |

#### 4. Exclusions whose reasoning depends on the incumbent design

| Excluded family | Assessment of stated reason |
|---|---|
| **P8 — No pair layer** | **Directly incumbent-dependent.** Requiring a worst-pairing estimate preserves one current report output. The overarching job permits a strategy recommendation evaluated through other evidence. |
| **U2 — Supervised classification** | **Incumbent-dependent if hard labels are assumed downstream.** Probabilistic single membership can propagate uncertainty into the later statistics. Calling it a hard-label alternative discards the distinguishing value before comparison. |
| **U5 — Embeddings** | **Incumbent-dependent if the identity basis must remain component signatures.** Co-occurrence representations can redefine similarity, support retrieval or enable continuous estimation. |
| **D12 — Threshold tiers** | **Partially incumbent-dependent.** The documented example serves a rule-maker, but a competitor can also impose minimum acceptable performance across several conditions. The map itself permits R either. |
| **C2 — Skill-weighted usage** | **Conditional data limitation.** The absence of supplied ratings does not alone establish that public match histories cannot support historical skill estimates or observable strata. Persistent identities, coverage and leakage controls determine feasibility. |
| **C4 — Compositional time series** | **Implementation-dependent.** A particular autoregressive formulation may require a sufficiently regular series. The exclusion does not establish that every compositional temporal mechanism requires dense observations. |
| **D7 — Dynamical rankings** | **Coverage rationale does not hold.** Strategic response is a shared H value. Long-run support is a distinct L value that the sampled equilibrium and practitioner prediction families do not cover. |
| **D8 — Bounded-depth reasoning** | **Coverage rationale does not hold.** Finite reasoning depth, equilibrium stability and practitioner judgement make different assumptions about opponents' responses. |
| **D3 — Active sampling** | The stated passive-data constraint supports excluding controlled outcome acquisition. It leaves passive waiting and adaptive use of scheduled public evidence open. |
| **D10 — Portfolio hedging** | A genuine single-event constraint excludes diversification across several events or a line-up. Randomizing a single pre-registration choice remains possible and is already relevant to D6. |
| **D13 — Opinion averaging** | The public-results-only constraint supports excluding independent expert opinions as evidence. Absence of a statistical estimator alone would be circular if applied as a requirement for all decision baselines. |
| **V6 — Forecasting tournaments** | The need for many forecasters is a defensible limitation for the documented form. A common resolved-question protocol for several local methods survives as a narrower transfer. |

There is also a **sample-scope inconsistency** concerning C7 and P9. The mapped C7 uses expert opinion, and P9 uses teams' own testing. The job specifies public tournament results only. Their recorded practitioner mechanisms can be examined conceptually, but implementing them with additional evidence would exceed the stated input boundary.

#### 5. Dimension coverage audit

The draft's known gaps are incomplete.

| Dimension | Uncovered or incompletely covered value | Explanation |
|---|---|---|
| A | Labelled examples | U2 is excluded. Consensus learning does not necessarily supply a supervised classifier. |
| B | Probabilistic single membership | Explicitly acknowledged. U8 can supply probabilistic consensus if implemented that way. |
| C | Co-occurrence context | Explicitly acknowledged. U4 may use co-occurrence information internally without testing U5's identity principle. |
| C | Fixed by selection itself | Exact-selection analysis is an unnumbered case in the map. |
| D | Opt-in telemetry and operator data | Explicitly acknowledged and outside the stated evidence boundary. |
| E | None | P8 is excluded. U7 removes the grouping layer while potentially retaining pairwise outcome prediction. |
| F | Pooled mean | Current model-predicted cell priors do not establish comparative coverage of shared-mean shrinkage. |
| G | Result-dependent publication | No mapped family directly models it. This facet needs a value distinguishing the observation process from ordinary reweighting. |
| I | Declared and detected boundaries | Both depend on current-method coverage. |
| K | Global, per-unit and hierarchical scope comparisons | No explicit scope comparison is sampled. |
| L | Long-run support | D7 is excluded. |
| L | Regret | Folded into D4 even though the current best-worst-pair objective does not implement it. |
| M | Adaptive sampling | Excluded under the passive evidence boundary. |
| M | Integrated estimate uncertainty | Missing from the original frame. |
| N | Abstention, deferral and feasible sets | Missing from the original frame as explicit actions. |
| O | Ranking | Present in the frame without a dedicated validation family. |
| P | Information availability at decision time | Forward ordering and plan commitment do not encode the publication-vintage distinction. |

The following stage 1 extensions remain relevant to the comparison.

- **S — Target population.** Published entrants, all entrants and encountered opponents require separate definitions.
- **T — Observation mechanism.** Publication delay, outcome selection, differential detection and source overlap cannot all be expressed through existing G values.
- **U — Strength estimand.** Skill-conditioned association, player adjustment, within-player effects and individual strategy fit are distinguishable.
- **V — Structural assumptions.** Different forms of transitivity, interaction structure and component transfer determine how unsupported pairings receive information.
- **W — Historical transfer unit.** Survival of whole strategies, pairings, components and interactions can differ.
- **X — Information timing.** Event occurrence, first publication, revision and decision deadlines need separate representation.
- **Y — Decision commitment.** Mandatory choice, abstention and waiting present different action spaces.
- **Z — Operational and audit burden.** Several candidates require persistent participant identities, source overlap, publication snapshots or extensive manual maintenance.

#### 6. Overall challenge finding

The comparison produces **27 recorded entries without a direct mapped approach**, subject to the consolidation and partial-match qualifications above. Their existence in the blind list establishes candidate omissions for investigation. It does not establish empirical effectiveness or source-backed eligibility for automatic inclusion in the domain map.

The omissions concentrate around six questions the existing map leaves incompletely represented.

1. How did a tournament result become observable?
2. Which opponents is the competitor actually likely to encounter?
3. How can strategy performance be distinguished from pilot identity and pilot fit?
4. What historical mechanisms can survive a change even when the original units do not?
5. When is withholding or delaying a recommendation itself a legitimate decision?
6. How can evaluation distinguish a forecast error, a decision error, an observation error and an unfavorable realization?

The clearest circular exclusion is **P8**. The clearest mismatch between the stated coverage rationale and the frame is **D7**. The clearest overstatement of an existing mapped mechanism is **P7 as skill separation**.

**Handback:** Comparison completed against the supplied material. All 70 recorded entries accounted for. Stage 1 unchanged. No delegation, peeragent calls, file edits or additional research performed.
---

## Stage 3 output

### Completeness challenge — Stage 3 judgement

**Advisory verdict: revise the sample and refresh the map before commissioning the full comparison.** The draft covers several substantial alternatives, but it leaves unresolved gaps in publication selection, decision-making under uncertainty, pilot effects and action-level validation. Some exclusions also preserve assumptions made by the incumbent method.

This judgement distinguishes recorded approaches, merged principles, dimension coverage and held-out recovery. None of the counts below estimates the total number of possible families.

#### 1. Stage 2 classification

I retain the stage 2 classifications. The held-out material provides an independent check and does not retrospectively change what I generated blind.

**Key:** (i) absent from map, (ii) mapped but unsampled, (iii) sampled, including explicit simpler baselines. The incumbent is counted separately from the proposed sample.

| Job | (i) Absent | (ii) Mapped, unsampled | (iii) Sampled | Total |
|---|---:|---:|---:|---:|
| Strategy identity | 2 | 3 | 4 | 9 |
| Field estimation | 8 | 0 | 4 | 12 |
| Pairwise strength | 4 | 2 | 6 | 12 |
| Admissible history | 4 | 3 | 3 | 10 |
| Decision rule | 4 | 6 | 4 | 14 |
| Validation | 5 | 5 | 3 | 13 |
| **Total recorded entries** | **27** | **19** | **24** | **70** |

### Complete identifier crosswalk

| Job | (i) Absent | (ii) Mapped, unsampled | (iii) Sampled |
|---|---|---|---|
| Units | 1.8, 1.9 | 1.2→U2, 1.3→U3, 1.6→unnumbered fixed-selection case | 1.1→U1/U6, 1.4→U4, 1.5→U8, 1.7→U7 |
| Field | 2.5–2.12 | — | 2.1→C1, 2.2→C5, 2.3→C3/C4, 2.4→C7 |
| Strength | 3.8–3.10, 3.12 | 3.2–3.3→P2 | 3.1→P1, 3.4→P3/P4, 3.5→P5/P2, 3.6→P5, 3.7→U7, 3.11→P6 |
| History | 4.7–4.10 | 4.1–4.2→H1, 4.5→H3 | 4.3→H2, 4.4→H4, 4.6→H5 |
| Choice | 5.2, 5.10, 5.13, 5.14 | 5.1→D1, 5.5–5.6→D4, 5.8→D7, 5.9→D11, 5.12→D12 | 5.3→D9, 5.4→D5, 5.7→D6, 5.11→D2 |
| Validation | 6.3, 6.10–6.13 | 6.1→V1/V2/V3, 6.2→V1, 6.6→V3, 6.8–6.9→V2/V3 | 6.4–6.5→V5, 6.7→V8 |

The crosswalk gives generous credit to partial matches. In particular, U7 supplies a cross-job match for 3.7, P6 identifies rankings more directly than matchup probabilities, and V2 does not establish historical publication-vintage reconstruction.

### Merge and split decisions

I would consolidate the following recorded entries for principle-level accounting.

| Recorded entries | Consolidated principle | Distinctions retained |
|---|---|---|
| 3.2, 3.3 | Cell shrinkage | Fixed versus empirically learned prior |
| 3.5, 3.6 | Non-transitive interaction models | Unrestricted exceptions versus structured interaction geometry |
| 4.1, 4.2 | Declared-event invalidation | Global versus dependency-specific scope |
| 6.1, 6.2 | Probability forecast evaluation | Scoring, calibration and coverage diagnostics |
| 6.4, 6.5 | Decision-value evaluation | Replay versus observational identification |
| 6.8, 6.9 | Temporal evaluation extensions | Regime transfer versus information availability |

Applying only these six explicit consolidations gives **64 grouped entries**, comprising 27 absent, 15 mapped but unsampled and 22 sampled. This is an accounting convention. Grouping the observation-process approaches more broadly would produce a different count.

I would preserve the following splits.

- **3.8, 3.10 and 3.12 versus P7.** Joint pilot effects, within-player comparisons and heterogeneous pilot fit entail different identification assumptions from skill stratification.
- **5.5 versus 5.6.** Absolute worst-case performance and regret relative to the best alternative can select different actions.
- **5.2 versus 5.13.** Expected utility and probability of being best use different loss functions.
- **2.5, 2.8 and 2.9.** Outcome-dependent publication, multiple-source non-detection and delayed publication concern different observation mechanisms.
- **4.8 versus H5.** A distant regime can recur even when intervening evidence disagrees with it.
- **6.10 versus ordinary V5.** Bounds on unidentified counterfactual decision value require a distinct treatment of incomplete evidence.

#### 2. Empty-cell judgements

These judgements concern viable combinations and sample coverage. I do **not** use them to manufacture additional map omissions.

| Empty or thin cell | Judgement | Implication |
|---|---|---|
| **K — Per-unit or hierarchical boundaries** | **Real and substantive.** Independent per-unit boundaries are a scope variant. Joint models that borrow information about simultaneous changes introduce an additional dependency structure. [Fan and Mackey](https://arxiv.org/abs/1508.01280) | Cross global, per-unit and shared hierarchical boundaries when evaluating H1/H3/H4. |
| **G — Result-dependent publication** | **Real identification problem with established adjacent-field mechanisms.** Selection models can condition publication probability on results. [Publication-bias selection models](https://doi.org/10.1002/jrsm.1594) | Exercise an explicit selection model or sensitivity bounds. Available tournament records may support bounds only. |
| **B probabilistic single membership and C co-occurrence context** | **Both real.** A posterior over mutually exclusive labels differs from mixed membership. A representation learned from component context can change which entries are considered similar. | U2 and U5 warrant separate coverage decisions. Verify whether U4 already exercises any intended context property. |
| **D — Opt-in telemetry and operator data** | **Real evidence channels, unavailable here.** Their absence follows from the task boundary. | Record as inaccessible. Do not require an implementation. |
| **E unit plus interaction × F model-predicted borrowing** | **Real integrated model.** A transitive baseline can support regularized interaction residuals. A Bayesian Bradley–Terry extension explicitly shrinks cyclic components. [Intransitive Bradley–Terry model](https://arxiv.org/abs/2601.07158) | Evaluate the P3/P5/P2 combination explicitly. Independent sampling of its ingredients does not establish joint coverage. |
| **H trend × G target reweighting** | **Real combination.** Model time-varying shares within strata, then aggregate using target population weights. Temporal poststratification supplies an adjacent-field analogue. [Time-series small-area estimation](https://imehlhaff.net/assets/pdf/MRP.pdf) | Cross C3/C4 with C5 where credible target weights exist. |
| **I detected × J agreement-dependent** | **Coherent combined design.** Infer a possible boundary, then determine borrowing using agreement across it. | Compare H3 followed by H5 with either component alone. Account for reuse of the same evidence in detection and discounting. |
| **L threshold attainment × M selection correction** | **Coherent combined design.** Searching many strategies for the highest estimated qualification probability can introduce selection optimism. | Exercise D9 with D2. A separate family identifier is unnecessary. |
| **O chosen action × P later data with fixed plan** | **Real and directly relevant protocol.** Freeze the advice rule, baselines, eligibility criteria and action-value evaluation before resolving later events. | Join V5 with V3 and forward temporal evaluation. Specify how incomplete counterfactual outcomes are handled. |
| **M adaptive sampling × D own testing** | **Real mechanism outside the allowed evidence boundary.** Adaptive pairwise experimentation has established methods. [Dueling-bandit identification](https://proceedings.mlr.press/v161/haddenhorst21a.html) | D3 and P9 can combine in practitioner settings. Exclude controlled testing from this public-results comparison. |

The distinction between **a viable combination and a separate family** matters. Most of these cells can be exercised through factorial comparisons of existing principles.

The detected-boundary and selection-corrected qualification combinations are constructive judgements. I have not established a specific published implementation of either combination on tournament data.

#### 3. Held-out check

I use three recovery levels.

- **Yes** means the underlying principle was present.
- **Partial** means a related mechanism was present, with a material missing element.
- **Miss** means the relevant mechanism was absent.

### Earlier project families

| # | Held-out family | My stage 1 list | Domain map |
|---|---|---|---|
| 1 | Frequentist interval cells with sample-size display tiers | **Partial.** 3.1 includes empirical cells, counts and intervals. It lacks a reporting gate and specified score interval. | **Partial.** P1 supplies empirical cells. The interval and conditional display policy are missing. |
| 2 | Probability of being best under shared field and matchup draws | **Yes.** 5.13. | **Miss.** D1, D2 and D9 use different decision criteria. |
| 3 | Distance, dimension reduction and density clustering | **Yes.** 1.3. | **Yes.** U3. Representation and clustering choices are variants. |
| 4 | Penalised offline and Bayesian online change detection per unit | **Yes.** 4.5. | **Yes.** H3. The per-unit scope is thinly specified. |

**Observed recovery on the four project families**

| Recovery | Stage 1 | Map |
|---|---:|---:|
| Direct | 3 | 2 |
| Partial | 1 | 1 |
| Miss | 0 | 1 |

The first held-out case reveals an important omission in uncertainty presentation. Suppressing an insufficiently supported cell is different from withholding the overall recommendation in 5.10. I would keep it as a reporting-policy variant associated with P1.

The second case reveals a substantive missing decision principle on the map.

### Reader-suggested candidates

These eight candidates were supplied as unsourced probes. Their recovery does not establish their underlying evidence level.

| # | Candidate | My stage 1 list | Domain map |
|---|---|---|---|
| 5 | Simulation or self-play matchup estimation | **Miss.** No generative gameplay mechanism. | **Miss.** AI-play prediction in U7 does not establish simulation as an evidence generator. |
| 6 | Component-feature pair prediction | **Yes.** 3.7. | **Yes, cross-job.** U7 explicitly models outcomes from component vectors. |
| 7 | History validity based on changed-component exposure | **Yes.** 4.2 and 4.9. | **Partial.** H1 supplies declared cuts. Component dependency is unspecified. |
| 8 | Result-dependent publication correction | **Yes.** 2.5, with bounds in 2.6. | **Miss.** Explicitly recorded as an absence. |
| 9 | Forecasting an event field from online play | **Miss.** No explicit cross-platform field transfer. | **Miss.** Online usage as evidence does not establish transfer to an upcoming tournament population. |
| 10 | Expected utility integrated over estimate uncertainty | **Yes.** 5.2. | **Miss.** D1 uses point estimates. D5 and D4 apply other risk or ambiguity criteria. |
| 11 | Choice adjusted for pilot familiarity | **Partial.** 3.12 models pilot-specific effects but lacks a familiarity-sensitive choice rule. | **Miss.** Pilot fit is identified as a concern without an operational choice family. |
| 12 | Validation against synthetic ground truth | **Miss.** No synthetic data-generating validation experiment. | **Miss.** V9 resamples observations without supplying known underlying truth. |

**Observed recovery on the eight reader candidates**

| Recovery | Stage 1 | Map |
|---|---:|---:|
| Direct | 4 | 1 |
| Partial | 1 | 1 |
| Miss | 3 | 6 |

### Combined held-out accounting

| Recovery | Stage 1 | Map |
|---|---:|---:|
| Direct | 7 | 3 |
| Partial | 2 | 2 |
| Miss | 3 | 7 |
| **Held-out items** | **12** | **12** |

My complete misses were **5, 9 and 12**. My partial recoveries were **1 and 11**.

The map's complete misses were **2, 5, 8, 9, 10, 11 and 12**. Its partial recoveries were **1 and 7**.

Of the seven map misses, three were independently present in my blind list, namely **2, 8 and 10**. Item 11 was partially present. The held-out check therefore contributes three further fully missed mechanisms and one refinement beyond the blind generation.

#### 4. Families absent from the map

This register comes exclusively from stage 1 and the held-out check.

### Blind-list omissions

| Job | Recorded omissions | Missing principle or coverage |
|---|---|---|
| Units | 1.8, 1.9 | Competitive-response equivalence and historical lineage |
| Field | 2.5, 2.6 | Publication selection and partially identified entrant composition |
| Field | 2.7 | Record-dependent tournament encounter distribution |
| Field | 2.8–2.10 | Capture–recapture, publication-delay nowcasting, imperfect detection |
| Field | 2.11, 2.12 | Individual adoption transitions and success-driven imitation |
| Strength | 3.8, 3.10, 3.12 | Joint player effects, within-player comparisons, pilot-specific matchup effects |
| Strength | 3.9 | Local analogue estimation |
| History | 4.7, 4.8 | Conditional exchangeability and recurring-regime retrieval |
| History | 4.9, 4.10 | Modular evidence inheritance and historical model competition |
| Choice | 5.2, 5.13 | Integrated expected utility and probability of optimality |
| Choice | 5.10, 5.14 | Abstention and passive information-value deferral |
| Validation | 6.3 | Forward ranking validation |
| Validation | 6.10, 6.11 | Bounded action-value and selective recommendation evaluation |
| Validation | 6.12, 6.13 | Failure decomposition and negative-control falsification |

### Additional held-out omissions and refinements

| Held-out item | Treatment |
|---|---|
| 1. Interval cells with display tiers | Extend P1 with explicit interval and reporting-policy variants. |
| 5. Simulation or self-play | Distinct evidence-generation mechanism. Mark as outside the public-results-only comparison unless a compatible public source is established. |
| 7. Changed-component exposure | Extend H1's dependency and scope descriptions. |
| 9. Online-to-event forecasting | Distinct cross-population transfer problem. Mark availability separately from methodological existence. |
| 11. Familiarity-adjusted choice | Add a competitor-specific decision criterion, distinguished from estimating average player effects. |
| 12. Synthetic validation | Add controlled recovery of known parameters and actions as a supplementary validation mechanism. |

Synthetic validation can establish whether a method recovers quantities under specified generated conditions. Evidence that advice holds on later real tournaments still requires real forward evaluation.

#### 5. Questionable exclusions and sample overlaps

### Exclusions requiring reconsideration

| Family | Judgement |
|---|---|
| **P8 — No pair layer** | **Circular exclusion.** Requiring the incumbent's worst-pairing report output excludes a different way of performing the overall job. |
| **U2 — Supervised classification** | The hard-label rationale assumes away probabilistic membership before comparison. |
| **U5 — Embeddings** | Component context can change the identity criterion and availability of similarity-based evidence. |
| **D7 — Dynamical rankings** | C7 and D6 do not exercise L long-run support. |
| **D8 — Bounded reasoning** | Equilibrium, practitioner anticipation and finite-depth reasoning make different assumptions about competitors. |
| **D12 — Threshold tiers** | The documented example serves a rule-maker. Competitor-specific minimum acceptable performance is a plausible transfer that merits separate adjudication. |
| **C2 — Skill-weighted usage** | Establish whether stable player identities and sufficiently long historical records exist before treating unavailable supplied ratings as decisive. |
| **C4 — Compositional forecasting** | The regular-series objection applies to particular formulations. Its generality needs substantiation. |
| **D13 — Opinion averaging** | Public-results-only evidence is a defensible exclusion. Requiring all decision rules to contain an estimator would be circular. |

### Defensible exclusions or qualifications

- **D3:** Controlled acquisition of new outcomes violates the passive-evidence setting. Waiting for already scheduled public evidence remains a different option.
- **D10:** Diversification across events or line-ups exceeds the single-event job. Randomized selection before registration remains relevant to D6.
- **V6:** The documented multi-forecaster arrangement may exceed the project's resources.
- **Telemetry and operator data:** Explicitly unavailable.
- **P9 and C7:** Their documented implementations require further qualification because private testing and expert predictions are outside the stated evidence source.

### Sample overlap requiring accounting discipline

| Entries | Treatment |
|---|---|
| P3 / P4 | Shared scalar strength structure, distinct temporal updating. |
| P4 / H4 | One evolving-rating principle used across two jobs. |
| C1 / H2 | Windowed tabulation combines an estimator with a history rule. |
| C5 / P7 | Related standardization mechanisms applied to different targets. |
| C7 / P9 | Practitioner judgement recurring across jobs, with different evidence requirements. |
| D4 / D5 | Worst-case distributional optimization overlaps robust choice. Tail-functional objectives remain distinguishable. |
| D2 / V7 | Related selection optimism mechanisms at different levels of the pipeline. |
| U9 / other unit methods | An identity-specification framework can accompany a grouping algorithm. |
| V4 / V5 / V7 / V8 | Complementary parts of a validation design. Their coexistence does not establish four competing end-to-end protocols. |

#### 6. Observed coverage

### Blind generation by pass

| Pass | Absent from map | Mapped, unsampled | Sampled | Recorded additions |
|---|---:|---:|---:|---:|
| Pass 1 | 9 | 17 | 22 | 48 |
| Pass 2 | 18 | 2 | 2 | 22 |
| **Combined** | **27** | **19** | **24** | **70** |

The second pass added **18 recorded approaches absent from the map**. It recovered two more sampled entries and two more mapped, unsampled entries.

After the six explicit consolidations, the corresponding additions are 43 grouped entries in pass 1 and 21 in pass 2.

### Sample overlap

The draft names **29 sample and baseline identifiers** across its six decisions.

My stage 1 crosswalk touches **23** of those identifiers, with the partial and cross-job qualifications already given.

| Job | Draft identifiers | Matched draft identifiers |
|---|---:|---:|
| Units | 6 | 5 |
| Field | 4 | 4 |
| Strength | 6 | 5 |
| History | 3 | 3 |
| Choice | 5 | 4 |
| Validation | 5 | 2 |
| **Total** | **29** | **23** |

The six draft identifiers without a direct blind-list family match were **U9, P7, P9, V4, V7 and V9**. Adjacent approaches were present for some of them. For example, my player-effect proposals address the concern behind P7 without supplying its exact skill-stratification mechanism as a separate family.

### Additions that open dimensions or occupy thin cells

| Pass | Recorded additions | Coverage contribution |
|---|---|---|
| 1 | 1.2, 1.6 | Probabilistic single labels and fixed-selection units |
| 1 | 2.5, 2.6 | Outcome-dependent publication and bounded field selection |
| 1 | 2.7 | Encounter population as a distinct estimation target |
| 1 | 3.2, 3.3 | Prior provenance and pooled-mean borrowing |
| 1 | 3.5 | E interaction × F model-predicted borrowing |
| 1 | 3.8 | Player-adjusted strength estimand |
| 1 | 4.2, 4.7 | Dependency-specific boundaries and conditional retention |
| 1 | 5.2, 5.10 | Integrated estimate uncertainty and abstention |
| 1 | 5.8 | Long-run support, mapped but excluded |
| 1 | 6.3 | Ranking as the evaluated object |
| 1 | 6.4, 6.6 together | Chosen-action evaluation with a fixed prospective plan |
| 2 | 1.8, 1.9 | Response-based identity and historical descent |
| 2 | 2.8–2.10 | Multiple-source observation, publication delay and detection processes |
| 2 | 2.11, 2.12 | Individual transitions and behavioral adoption mechanisms |
| 2 | 3.10, 3.12 | Within-player identification and heterogeneous pilot fit |
| 2 | 4.8–4.10 | Recurrence, modular transfer and historical-model uncertainty |
| 2 | 5.12–5.14 | Feasibility, probability of optimality and passive deferral |
| 2 | 6.9 | Publication availability and revision time |
| 2 | 6.10–6.13 | Identification limits, advice coverage, failure attribution and falsification |

The held-out exercise additionally exposed synthetic ground truth, gameplay-generated evidence, cross-platform transfer, familiarity-adjusted choice and uncertainty-dependent reporting.

These counts describe observed recovery and additions only.

#### 7. Remedies

### Refresh the map

1. Acquire and assess primary sources for the blind-list omissions and held-out candidates, retaining the existing evidence-level distinctions.
2. Add explicit treatments of publication selection, probability of optimality, integrated utility and competitor-specific pilot effects.
3. Represent prior provenance, observation processes, target populations, historical transfer scope, information availability and decision commitment in the frame.
4. Separate a missing methodological principle from a known principle whose required evidence is unavailable.
5. Extend P1 and H1 with the held-out reporting and dependency-scope variants.

### Revise the sample

1. Reconsider P8, U2, U5 and D7 using reasons independent of the incumbent design.
2. Include a public-data-compatible treatment of result-dependent publication, with sensitivity bounds where identification is insufficient.
3. Exercise probability of being best under shared draws and integrated expected utility alongside the current leaders.
4. Make the interaction-plus-shrinkage combination explicit.
5. Compare global, per-unit and hierarchically shared boundaries.
6. Join chosen-action evaluation to a fixed forward protocol with historical publication availability.
7. Distinguish unavailable practitioner inputs from reproducible public-record baselines.
8. Record required identifiers, maintenance burden, fitting cost and auditability for every commissioned alternative.

### Strengthen the challenge

- Add a blind generator focused on data-generating processes, simulation and controlled validation. Those were weaknesses in my own recovery.
- Include probes involving familiarity, information transfer between populations and uncertainty-dependent reporting.
- Preserve an independent held-out set beyond the material used to revise this map.
- Test recovery of decision criteria separately from recovery of model structures.
- Record whether each proposed comparison can actually distinguish its competing approaches under the available sample sizes and observation process.

#### 8. Commissioning judgement

**The sample is suitable for a bounded feasibility and evidence-refresh exercise. I would defer commissioning the full comparative study.**

Three issues affect whether its eventual findings could answer the competitor's question.

1. **Observation validity.** The current design has no explicit treatment of the mechanism that determines which entrants become observable.
2. **Decision validity.** The held-out probability-of-being-best rule is absent, and integrated uncertainty, familiarity and abstention receive incomplete coverage.
3. **Evaluation validity.** The sample contains ingredients for action-level evaluation, but their combination into a fixed, publication-aware forward protocol remains unspecified.

The commissioning decision can be revisited once these gaps receive explicit inclusion, evidence-based exclusion or documented feasibility limits.

**Handback:** All 70 recorded entries accounted for. Ten empty-cell prompts judged and twelve held-out candidates checked. Counts reconciled against the stage 1 and stage 2 records. No files edited, no delegation and no peeragent invocation.