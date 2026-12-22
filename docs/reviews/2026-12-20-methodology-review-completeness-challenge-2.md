---
description: Read when checking how complete the methodology review's refreshed domain map and revised sample were judged to be — the second blind completeness challenge, run cross-model after map refresh 1.
type: review
kind: research
summary: >
  Second staged blind completeness challenge for methodology review
  methodology-review-deck-rankings-taxonomy-eras, by a fresh Codex session on gpt-6.3-astra with a
  different cue. Verbatim challenger output for the blind list (stage 1), the comparison with the
  refreshed map and sample revision 2 (stage 2), and the judgement of uncovered values and
  held-out families (stage 3). Adjudication lives in the review's loop record.
updated: 2026-12-20
key_findings:
  - "The challenger recorded 88 entries blind: 8 without a counterpart on the refreshed map (7 after merging), 24 on the map but unsampled, 56 sampled."
  - "The first challenge found 27 of 70 entries absent from the map; after the refresh the second found 8 of 88. Both are observed counts from single challengers and support no estimate of a total."
  - "The pushed second pass still produced four map gaps after merging, so a quiet pass was not reached."
  - "All four held-out project families were recovered at least partly by both the blind list and the refreshed map."
  - "The challenger advised revising the sample before commissioning: several exclusions marked 'already the current method' hide untested variants, and feasibility exclusions were applied inconsistently."
---

# Completeness challenge 2 (verbatim challenger output)

Challenger: Codex CLI 0.179.0, model `gpt-6.3-astra`, effort high, through peeragent 0.35.0, a
fresh session resumed across the three stages. Stage 1 ran in a new empty directory outside the
repository with the job, constraints, decisions, the revised frame (dimensions A to Y) and a cue
different from challenge 1 (cheapest workable approach first; which assumed ingredient could be
dropped). Residual cues: the frame's dimension values, which after refresh 1 carry values drawn
from the first challenge's findings; the challenger's own stored memory, not inspected, which may
hold the first challenge. This challenge is therefore reported as cued to that extent, not as
fully blind. Stage 2 used the map as it stood after correction 3; correction 4 changed wording
only.


---

## Stage 1 output

### Approach families for tournament strategy selection

These are **candidate design families**, without ranking or endorsement. Unless accompanied by a citation, they are proposals derived from general knowledge and reasoning about the problem. Citations establish the adjacent mechanism, without establishing its effectiveness for this tournament setting.

Dimension codes follow the supplied frame. Each entry lists distinguishing dimensions only. Throughout, assume **D = tournament records**, **R = competitor**, and public evidence only. Where an approach requires additional information, its applicability is conditional on that information being publicly available.

### Pass 1

#### 1. Group raw entries into strategies — D5

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 1.1 | Published-label reuse | Accept the strategy names supplied by tournament publishers and preserve unknown labels. | A people · B hard · C component identity |
| 1.2 | Deterministic signature rules | Assign entries through a versioned set of component-presence and exclusion rules. | A people · B hard/hierarchical · C component identity |
| 1.3 | Functional classification | Group entries by the mechanism through which they pursue their objectives, irrespective of particular components. | A people · B hierarchical/mixed · C function |
| 1.4 | Supervised classification | Learn the mapping from entry contents to strategy labels from previously labelled public examples. | A labelled examples · B hard/probabilistic |
| 1.5 | Unsupervised similarity grouping | Discover groups from the similarity of complete entry compositions. | A data · B hard/hierarchical · C component identity |
| 1.6 | Latent component decomposition | Infer reusable packages of components that co-occur and represent each entry as a mixture of packages. | A data · B mixed · C co-occurrence |
| 1.7 | Behavioural equivalence | Group entries according to similarities in their observed performance against opponents. | A data · B hard/probabilistic · C behaviour |
| 1.8 | Lineage tracking | Define strategy identity through continuity of modification from earlier entries. | A data/people · B hierarchical · C descent |
| 1.9 | Label reconciliation | Infer a common classification from disagreements among several public labelling sources. | A reconciliation · B probabilistic |
| 1.10 | Label-free entry representation | Retain each actual entry as the observation and compare entries directly through their contents. | A no one · C fixed by selection · B requires an ungrouped value |

Behavioural classification would need to be learned separately within each historical training window to avoid leaking later outcomes into earlier labels.

#### 2. Estimate the current and upcoming field — D2

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 2.1 | Published frequency snapshot | Count distinct published entries in a defined recent period and report their shares. | G ignored · H snapshot · S published entries · Q count |
| 2.2 | Event-level aggregation | Treat each tournament as a sampled environment and combine its composition with other tournaments using explicit event weights. | H snapshot · S different event population · F across groups |
| 2.3 | Target-population standardization | Reweight observed strata to represent the expected mix of regions, event types or pilot skill at the destination. | G reweighted · S different event/target pilots |
| 2.4 | Publication-selection reconstruction | Model how finishing position and strategy affect publication and infer compatible underlying entrant shares. | T result-dependent publication · S all entrants · G reweighted |
| 2.5 | Partial-identification bounds | Allocate missing entries across strategies in every way consistent with known publication limits and constraints. | G bounded · S all entrants · Q identified set |
| 2.6 | Trend extrapolation | Forecast future relative shares from observed changes in strategy prevalence. | H trend extrapolated · J evolving parameter |
| 2.7 | Adoption and substitution dynamics | Model competitors switching between strategies following observed success, novelty or displacement. | H strategic response · C descent/function |
| 2.8 | Strategic counter-response | Forecast the field by considering which strategies competitors might adopt in response to the expected choices of others. | H strategic response · L stability against deviation |
| 2.9 | Encounter-conditioned field | Estimate the opponents a competitor will meet conditional on round, record and advancement. | S opponents by round and record · G stratified |
| 2.10 | Multiple plausible fields | Retain several coherent future compositions without assigning a single definitive forecast. | H snapshot/trend/response · Q scenarios · M ambiguity region |

The publication-selection and bounding families require some constraint on missingness. With completely unknown publication coverage and selection, the compatible entrant field can be essentially unrestricted.

#### 3. Estimate pairwise strength — D1

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 3.1 | Direct matchup ledger | Report observed wins, losses and draws for each pairing, leaving unseen pairings unresolved. | E per pair · F none · U as played · Q count/interval |
| 3.2 | Exchangeable matchup shrinkage | Treat matchup probabilities as draws from a shared distribution and pull sparse observations toward a pooled prior. | E per pair · F pooled mean · Q interval |
| 3.3 | Transitive strength ratings | Estimate one underlying strength per strategy and derive matchup probabilities from strength differences. | E per unit · F model prediction |
| 3.4 | Baseline strength plus matchup exceptions | Estimate general strength and allow individual pairings to depart from its prediction. | E unit plus interaction · F model prediction |
| 3.5 | Latent interaction factors | Represent each strategy with a small set of offensive and defensive attributes whose interactions generate matchup probabilities. | E low rank · F model prediction |
| 3.6 | Component-based outcome prediction | Predict match outcomes directly from the contents and structural features of the opposing entries. | A no one possible · E requires feature parameters · F model prediction |
| 3.7 | Pilot-adjusted decomposition | Estimate separate contributions from strategy choice and pilot ability using publicly identifiable repeated appearances. | U net of pilot · G skill-stratified · E unit/interaction |
| 3.8 | Population-specific matchup estimation | Estimate how the pairing performs within observable pilot or tournament strata and aggregate for a specified target. | U target pilots · G reweighted · F across groups |
| 3.9 | Local analogue estimation | Estimate a pairing from outcomes involving sufficiently similar entries or strategy pairs. | F model prediction/local neighbours · C component/function |
| 3.10 | Set-valued matchup evidence | Retain all matchup strengths compatible with sampling uncertainty and stated structural assumptions. | E per pair/none · M ambiguity region · Q identified set |
| 3.11 | Direct strategy-value estimation | Estimate expected event performance for each candidate directly, dispensing with a full matchup table. | E per unit/none · L average or threshold · S target event |

Pilot separation requires meaningful overlap between pilots and strategies. A pilot observed exclusively playing one strategy provides little evidence for separating those contributions without additional assumptions.

#### 4. Determine admissible historical evidence — D6

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 4.1 | Declared-format reset | Discard every observation preceding a specified ban, release or rules change. | I declared · J hard · K global · W environment |
| 4.2 | Mechanical applicability filtering | Retain historical evidence only where the relevant entries and interactions remain mechanically applicable. | I declared · J hard · K per unit · W unit/mechanism |
| 4.3 | Continuous forgetting | Reduce the contribution of observations as they age, without declaring distinct regimes. | I none · J soft · K global/per unit |
| 4.4 | Statistical change detection | Identify breaks from changes in observed outcomes or composition and restrict pooling across detected breaks. | I detected · J hard/soft · K global/per unit |
| 4.5 | Continuously evolving strength | Allow underlying strength and prevalence to change over time while carrying forward uncertainty about their previous states. | I none · J evolving parameter · K hierarchical |
| 4.6 | Mechanism-level transfer | Transfer evidence about persistent components or roles into new strategies while withholding evidence about disrupted interactions. | K hierarchical · W region/mechanism |
| 4.7 | Historical analogue retrieval | Retrieve observations from previous environments resembling the current one, regardless of chronological distance. | I detected/declared · W stored regime · J soft |
| 4.8 | Competing history hypotheses | Maintain several possible histories or boundary placements and weight their predictions by available evidence. | W weighted hypotheses · J agreement-dependent · Q scenarios |
| 4.9 | Permanent pooling | Treat the entire legal historical record as exchangeable without a temporal boundary. | I none · J requires no discounting · W environment |
| 4.10 | Evidence reset with abstention | Decline to transfer predictive evidence into a disrupted environment until sufficient fresh observations accumulate. | I declared/detected · J hard · K global/per unit · Y abstain |

#### 5. Turn estimates into a choice — D3

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 5.1 | Transparent matchup scorecard | Present observed favourable and unfavourable matchups, counts and gaps for the competitor to judge. | L none · M shown · N narrative · Y shortlist |
| 5.2 | Expected field performance | Choose the strategy with the highest field-weighted estimated outcome. | L average · M ignored · N single pick |
| 5.3 | Uncertainty-integrated utility | Average the competitor’s utility over joint uncertainty in field composition and matchup performance. | L average/tail/threshold · M averaged |
| 5.4 | Tournament attainment | Optimize the probability of reaching a specified record, qualification threshold or finishing position. | L rank/threshold · S opponents by round and record |
| 5.5 | Worst-case protection | Choose the strategy whose least favourable plausible performance is greatest. | L worst case · M ambiguity region |
| 5.6 | Probability of superiority | Choose the strategy most likely to outperform every alternative under uncertain parameters. | L probability of being best · M averaged |
| 5.7 | Strategic equilibrium | Find a choice or distribution of choices for which unilateral counter-selection offers no improvement under the specified game. | L stability against deviation · N mixture/single |
| 5.8 | Evolutionary persistence | Prefer strategies expected to retain support under repeated competitive adaptation. | L long-run support · H strategic response |
| 5.9 | Non-dominated alternatives | Eliminate choices that are inferior across all declared criteria or admissible environments and retain the survivors. | N non-dominated set · Y shortlist · M set |
| 5.10 | Evidence-gated switching | Retain a declared incumbent unless the evidence for switching exceeds a predetermined threshold. | M corrected/shown · Y abstain/shortlist · L threshold |
| 5.11 | Adaptive comparison | Allocate additional local computation to unresolved candidates or scenarios until the choice is sufficiently distinguished. | M sampled adaptively · Y defer |
| 5.12 | Precautionary constraint satisfaction | Require minimum acceptable performance against designated threats and return all candidates that satisfy those constraints. | L threshold · M set · N non-dominated set/shortlist |

A mixed strategy can describe randomized selection before registration. Its interpretation depends on whether the competitor has one event, repeated events or a genuine opportunity to randomize.

#### 6. Validate advice on later results — D4

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 6.1 | Frozen prospective ledger | Timestamp each prediction and recommendation before the event, then append the subsequently published result. | P later fixed/continuous · X available at decision · O chosen action |
| 6.2 | Rolling historical replay | Reconstruct successive past decision dates, fitting only on information available by each date and evaluating subsequent observations. | P later fixed · X available at decision · O probabilities/ranking/action |
| 6.3 | Probability verification | Evaluate whether predicted probabilities agree with subsequent frequencies and assign appropriate predictive scores. | O probabilities · P later fixed/continuous · Q interval |
| 6.4 | Ranking verification | Compare the ordering of predicted strategy performance with ordering supported by later observations. | O ranking · P later fixed |
| 6.5 | Decision-value comparison | Compare the later observable performance of the selected strategy against predefined alternative selection policies. | O chosen action · P later fixed |
| 6.6 | Regime-transfer challenge | Reserve entire later formats, releases or disrupted periods to evaluate how the historical-transfer policy behaves under change. | P later fixed · W environment/regime · O any |
| 6.7 | Population-transfer challenge | Evaluate subsequent events from distinct regions, skill strata or publication systems separately. | S different event/target pilots · T varying · O any |
| 6.8 | Continuous forecast monitoring | Accumulate forecast errors sequentially and flag sustained departures from expected performance. | P continuous · X available at decision · O probabilities/action |
| 6.9 | Falsification and negative controls | Test whether apparent predictive value survives comparisons designed to remove the purported information or expose leakage. | O requires pipeline validity · P later fixed/within-sample |

Rolling historical replay has a direct analogue in [rolling-origin time-series evaluation](https://otexts.com/fpp3/tscv.html).

A later published win rate for a recommended strategy is an observable proxy for decision quality. It does not identify what the particular competitor would have achieved by playing each alternative.

### Pass 2 — Additional families

These families revisit the jobs after removing assumed ingredients and examining mechanisms from adjacent fields.

#### Additional unit-definition families

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 1.11 | Decision-relative partitioning | Distinguish entries only when treating them separately could change a relevant choice or forecast. | A data/people · C requires decision relevance · B hierarchical |
| 1.12 | Multi-resolution identity | Maintain several simultaneous partitions so broad strategy evidence and narrow build evidence remain separately addressable. | A people/data · B hierarchical · C multiple bases |

#### Additional field-estimation families

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 2.11 | Detection and occupancy modelling | Estimate the probability a strategy is present separately from the probability it appears in a public sample. | T imperfect detection · S all entrants · Q interval |
| 2.12 | Overlap-based population estimation | Use independently identifiable overlaps between public result sources to infer the size and composition of their unseen population. | T overlapping incomplete sources · S all entrants |
| 2.13 | Publication-delay nowcasting | Estimate results that have occurred but have yet to appear publicly using historical publication-delay patterns. | T reporting lag · H snapshot · X available at decision |
| 2.14 | Field-free exposure envelope | Specify constraints on possible opponent exposures without constructing a probability distribution over the field. | H requires unspecified · S opponents met · G bounded · Q identified set |

The first two draw on different ecological observation mechanisms. [Occupancy estimation](https://pubs.usgs.gov/publication/5224176) separates presence from detection, whereas [mark-recapture methods](https://pubs.usgs.gov/of/2008/1363/pdf/OF08-1363_508.pdf) use repeated identification to estimate abundance. Their tournament adaptations require suitable repeated observations or source overlap and defensible detection assumptions.

#### Additional strength-estimation families

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 3.12 | Common-reference comparison | Compare strategies through their results against shared reference opponents within comparable environments. | E per unit/pair · F across groups · G stratified |
| 3.13 | Within-pilot crossover | Estimate strategy contrasts from pilots who change strategies while holding observable circumstances comparable. | U net of pilot · G stratified · E requires matched contrasts |
| 3.14 | Ordinal dominance inference | Infer only directional superiority relationships supported by observations and leave unresolved or cyclic comparisons intact. | E none · Q identified set · N tiers/non-dominated |
| 3.15 | Context-response profiles | Estimate how each strategy responds to environmental characteristics across tournaments without modelling individual opponent pairs. | E unit plus environmental interaction · S different event population |

The common-reference family borrows the comparison principle from crop trials using [check varieties](https://smallfarms.cornell.edu/2019/04/what-can-variety-trialing-do-for-your-vegetable-farm/) and clinical [indirect treatment comparisons](https://pubmed.ncbi.nlm.nih.gov/34292922/). Shared opponents alone do not justify assuming transitivity or comparable pilot populations.

#### Additional historical-evidence families

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 4.11 | Compatibility-controlled borrowing | Allow historical evidence to contribute in proportion to its agreement with fresh evidence about the same quantity. | J agreement-dependent · K per unit/hierarchical · W unit |
| 4.12 | Prior-only historical transfer | Use older environments to estimate general prior properties such as the dispersion of matchup advantages while discarding their specific directional estimates. | W requires distributional properties · J hard for effects · F pooled mean |
| 4.13 | Structural invariance transfer | Retain relationships that remain stable across multiple past disruptions and withhold relationships that vary by environment. | I detected · K hierarchical · W mechanism |
| 4.14 | Predictive-policy competition | Let alternative history-management rules earn influence from their successive out-of-sample forecast performance. | W weighted hypotheses · J agreement-dependent · P continuous |

Compatibility-controlled borrowing is inspired by clinical-trial methods that adjust historical information according to current-data similarity, such as this [dynamic borrowing method](https://pubmed.ncbi.nlm.nih.gov/38345148/). Predictive-policy competition instead evaluates whole forecasting rules, drawing on the [prediction with expert advice](https://proceedings.mlr.press/v206/bhaskara23a/bhaskara23a.pdf) framework.

#### Additional decision families

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 5.13 | Minimax opportunity loss | Choose the strategy minimizing the largest gap between its outcome and the best choice in each plausible environment. | L requires regret · M ambiguity region · N single/mixture |
| 5.14 | Relative-to-incumbent downside protection | Optimize improvement over a declared fallback while limiting the probability or magnitude of underperforming it. | L requires benchmark-relative utility · M averaged/set |
| 5.15 | Diversification across events | Allocate choices across repeated events to control correlated failures and aggregate performance risk. | L tail/average · N mixture · Y requires repeated commitment |
| 5.16 | Information-value deferral | Delay committing when the expected benefit of forthcoming public information exceeds the cost of waiting. | Y defer · M averaged · L requires information value |
| 5.17 | Model-consensus shortlist | Retain candidates supported across independently constructed plausible analyses and expose the disagreements to the competitor. | M shown/set · N shortlist · Y abstain |
| 5.18 | Prediction-free competitive coverage | Withhold assumptions that historical frequencies will recur and identify choices covering a declared set of possible threats. | H unspecified · E none/set · L worst case · N shortlist |

Minimax opportunity loss adapts [minimax-regret portfolio selection](https://www.sciencedirect.com/science/article/pii/S0377221717302631). Its reference point is the best attainable outcome within each scenario, which differs from protecting an absolute minimum outcome.

Prediction-free competitive coverage requires defensible present-tense constraints on threats or interactions. If none are available, its honest output may contain every legal candidate.

#### Additional validation families

| ID | Family | Principle | Distinguishing dimensions |
|---|---|---|---|
| 6.10 | Decision-curve evaluation | Evaluate the advice against simple fallback policies across a range of explicitly declared switching costs or benefit thresholds. | O chosen action · P later fixed · L threshold |
| 6.11 | Logged-policy evaluation | Use later observed choices and their estimated selection probabilities to estimate the value of a proposed choice policy where observational support permits. | O chosen action · G reweighted · U target pilots |
| 6.12 | Selective-prediction evaluation | Evaluate recommendation error jointly with the proportion of events on which the system was willing to commit. | O chosen action · Y abstain · P later fixed |
| 6.13 | Uncertainty-coverage verification | Check how frequently subsequent observations fall within the system’s declared predictive intervals or scenario envelopes. | O requires uncertainty coverage · Q interval/set · P continuous |
| 6.14 | Revision and provenance replay | Compare advice computed from contemporaneous public snapshots against advice recomputed from later corrected records to measure information leakage and revision sensitivity. | X both timings · O requires reproducibility/revision sensitivity |
| 6.15 | Prospective policy disagreement test | Freeze competing policies and separately evaluate later events where they would have selected different strategies. | O chosen action · P later fixed · X decision time |

Decision-curve evaluation borrows from clinical [net-benefit analysis](https://pubmed.ncbi.nlm.nih.gov/17099194/). Logged-policy evaluation borrows from [offline contextual-bandit evaluation](https://proceedings.mlr.press/v119/si20a/si20a.pdf), subject here to particularly consequential overlap, selection and confounding assumptions. If those assumptions cannot be defended from public records, the corresponding policy value remains unidentified.

### Frame extensions exposed by the search

| Dimension | Additional values or distinction |
|---|---|
| B — Membership | Ungrouped entries; simultaneous multi-resolution partitions |
| C — Identity | Decision-relative equivalence |
| E — Parameters | Component features; environmental response; matched contrasts; ordinal relations |
| F — Borrowing | Local similarity neighbourhoods; prior-distribution transfer |
| H — Horizon | No probabilistic field forecast |
| J — Boundary | No discounting |
| L — Objective | Regret; benchmark-relative utility; information value; feasibility |
| N — Output | Unordered shortlist; explicit insufficient-evidence finding |
| O — Validation | Uncertainty coverage; pipeline validity; revision sensitivity |
| W — Transfer | Distributional properties without directional estimates |
| Y — Commitment | Repeated allocation across events |

Several further distinctions could be independent dimensions.

- **Evidence identifiability** — directly observed, assumption-identified, partially identified, unidentified.
- **Comparison reference** — absolute performance, incumbent, common opponent, scenario-specific optimum.
- **Decision frequency** — one registration, repeated registrations, conditional future commitment.
- **Resource burden** — manual ledger, deterministic batch calculation, iterative fitting, repeated simulation.
- **Provenance granularity** — source snapshot, entry, match, derived label, fitted estimate, final decision.
- **Fallback behaviour** — retain incumbent, broaden uncertainty, return alternatives, suppress prediction.

### Ingredient-removal check

| Assumption removed | Resulting families |
|---|---|
| Strategy labels | 1.10, 3.6, 3.9 |
| Pairwise table | 3.11, 3.15 |
| Single predicted field | 2.10, 2.14, 5.13 |
| Reliable transfer from past results | 4.10, 5.18 |
| Exact probability estimates | 3.14, 5.1, 5.12 |
| Exactly one recommendation | 5.9, 5.17, 6.12 |
| Complete entrant population | 2.1, 2.5, 2.11, 2.12 |
| Observable counterfactual outcomes | 6.3, 6.4, 6.12, with validation claims limited to observable quantities |

**Handback:** No files created or changed, as requested. Both passes completed and adjacent mechanisms checked against public sources. The required `peeragent inbox` checks failed with an untrusted-directory error, including the retry outside the sandbox. Launcher messages could not be verified.
---

## Stage 2 output

### Stage 2 — Comparison with the refreshed map and revision 2 sample

All **88 recorded stage 1 entries** are accounted for below. I have merged variations for comparison without changing the recorded list.

| Classification | Recorded entries |
|---|---:|
| (i) Absent from the map | 8 |
| (ii) Mapped but unsampled | 24 |
| (iii) Already sampled | 56 |
| **Total** | **88** |

These are counts of recorded entries, not independent principles. The eight absent entries represent seven candidate principles after merging.

I count the proposed simpler baselines as sampled. I count entries excluded because they represent the current method as unsampled. Where a sampled principle crosses jobs, I credit the principle while identifying any missing application. A partly found match retains the map's evidence qualification.

#### I. Absent from the map

| Stage 1 | Family after merging | Nearest map entry and remaining difference | Dimension implications |
|---|---|---|---|
| 1.11 | Decision-relative partitioning | U9 separates concepts from classification criteria. Here the downstream decision determines which distinctions warrant separate units. U10 is related but requires behavioural similarity. | New C value, decision relevance |
| 2.10, 2.14 | Scenario-based field construction and exposure envelopes | C9 bounds an incompletely observed population. D4 consumes declared states. Neither describes constructing alternative future fields or exposure constraints without estimating one future distribution. | H unspecified or multiple futures, Q scenarios, M set |
| 3.9 | Local analogue estimation | P12 explicitly records nearest-neighbour and kernel filling as unfound. Local similarity supplies the borrowing rule without requiring global low rank. | New F value, local neighbours |
| 3.12 | Common-reference comparison | P3 fits shared latent strength. The recorded family constructs comparisons through common reference opponents within comparable environments, without necessarily fitting a global strength model. | Comparison reference and environmental blocking are missing dimensions |
| 3.15 | Environmental response profiles | P8 removes the pair layer, but does not describe estimating strategy-specific responses to changing environmental characteristics across events. | New E value, unit-by-environment interaction |
| 4.12 | Prior-only historical transfer | H6 transfers preserved mechanisms and H5 discounts historical observations. This family discards historical directional estimates while retaining information about the distribution or magnitude of effects. | New W value, distributional properties |
| 5.11 | Adaptive allocation of computation | D3 chooses which additional observations to acquire. The recorded approach chooses which calculations to perform on already available evidence. | M sampled adaptively, with a missing distinction between computational and observational sampling |

### Qualifications on absence

- **2.10/2.14** are absent as field-construction mechanisms. Their downstream use is covered substantially by D4 and D5.
- **3.12** collapses into P3 if common-reference comparison is implemented solely through a transitive latent-strength model. The independent principle is reference-based comparison within comparable blocks.
- **5.11** is a computational decision procedure. If the map intentionally excludes computational allocation from its scope, it is a scope omission rather than a missing statistical estimand.
- **3.6 component-based outcome prediction** is absent from the job 3 table but receives credit below through sampled U7, which explicitly describes direct outcome modelling. The map already acknowledges this cross-job gap.

These are candidate absences from the supplied material, not claims that literature establishing each approach has been found.

#### II. Mapped but unsampled

The dimension column distinguishes values missing from the **draft sample itself** from values also missing after including the current method.

| Stage 1 | Family | Map | Dimension value missing from sample? |
|---|---|---|---|
| 1.5 | Unsupervised hard grouping | U3 | Hard, data-defined grouping is absent in this combination. Current method includes it. |
| 1.7 | Behavioural equivalence | U10, partly found | **Yes, C behaviour against opponents.** Missing even with current method. |
| 1.12 | Multi-resolution identity | U1 + U3 | **B hierarchical** is not explicit in the sample. Current method includes it. |
| 2.11 | Detection and occupancy | C12 | **Yes, T imperfect detection.** Missing even with current method. |
| 2.12 | Overlap-based population estimation | C10 | **Yes, T overlapping incomplete sources.** Missing even with current method. |
| 3.2 | Exchangeable matchup shrinkage | P2 | Pooled-mean borrowing is mentioned elsewhere, but the explicit per-cell pooled prior is absent. Current method uses the model-predicted alternative. |
| 4.1 | Declared-format reset | H1 | **I declared event** is absent as an independent boundary policy. Current method includes it. |
| 4.4 | Statistical change detection | H3 | **I detected from data** as a boundary-producing rule is absent. Current method includes it. |
| 4.10 | Reset with abstention | H1/H3 + D16 | Boundary component unsampled, abstention sampled. No additional dimension value. |
| 5.1, 5.9 | Human trade-off judgement and non-dominated alternatives | D11 | **M shown to person, N non-dominated set** are not explicit in the sample. Current method includes them. |
| 5.2 | Expected field performance | D1 | **M ignored** as the explicit choice baseline is absent. Current method includes it. |
| 5.5, 5.13 | Worst-case and minimax-regret choice | D4 | Worst-case overlaps D5. **Regret** is missing as an explicit objective even with current method. |
| 5.10 | Evidence-gated incumbent retention | D19, with D16 as neighbour | Threshold attainment is covered generally. Incumbent-relative commitment is missing from the frame. |
| 5.12, 5.18 | Threshold feasibility and prediction-free threat coverage | D19, with D4 as neighbour | Thresholds occur in D9, but feasibility without a probabilistic forecast is absent. H lacks an unspecified-field value. |
| 5.15 | Diversification across events | D10 | Mixture and tail objectives are covered elsewhere. Repeated commitment is absent from the frame and outside the stated single-event task. |
| 6.1 | Frozen prospective ledger | V3 + V5 | **P later data with a plan fixed in advance** is supplied by the current method. Action evaluation is sampled. |
| 6.2, 6.6, 6.7 | Rolling replay and temporal or population blocking | V2 + V15 | V15 covers information timing. The blocked evaluation design is unsampled as an independent principle. Current method includes rolling origins. |
| 6.3, 6.13 | Probability verification and predictive coverage | V1 | Probability validation is present through current V1. Explicit predictive interval coverage is not represented as a separate O value. |

**Total: 24 recorded entries.**

Two qualifications matter here.

- D19's documented implementation takes the first satisfactory alternative. Returning **all** satisfactory alternatives is a variation of the threshold principle, with a different commitment and output.
- V1 covers predictive calibration broadly. Checking coverage of parameter confidence intervals would require a different validation target and appropriate ground truth. The recorded 6.13 concerns predictive intervals and scenario envelopes.

#### III. Already sampled

These tables merge recorded variations where the underlying sampled principle is shared.

### Job 1 — Units

| Stage 1 | Merged family | Map match |
|---|---|---|
| 1.1, 1.2 | Human-authored component taxonomy, whether inherited or maintained locally | U1 baseline |
| 1.3 | Functional classification | U6 |
| 1.4 | Supervised classification | U2 |
| 1.6 | Latent component decomposition | U4 |
| 1.8 | Lineage tracking | U11 |
| 1.9 | Label reconciliation | U8 |
| 1.10 | Label-free entry representation | U7, with U5 for learned similarity |

### Job 2 — Field

| Stage 1 | Merged family | Map match |
|---|---|---|
| 2.1, 2.2 | Published-share aggregation with entry or event weighting | C1 baseline, C5 where weights express a target population |
| 2.3 | Target-population standardization | C5 |
| 2.4 | Publication-selection reconstruction | C8 |
| 2.5 | Missing-population bounds | C9 |
| 2.6 | Trend extrapolation | C3/C4 |
| 2.7 | Adoption and substitution dynamics | C14/C15 |
| 2.8 | Strategic counter-response | D6/D8, cross-job |
| 2.9 | Encounter-conditioned field | C13, partly found |
| 2.13 | Publication-delay nowcasting | C11 |

The D6/D8 match covers strategic-response reasoning. The map expressly lacks a fetched demonstration of equilibrium as a forecast of the coming field.

### Job 3 — Strength

| Stage 1 | Merged family | Map match |
|---|---|---|
| 3.1 | Raw matchup ledger | P1 |
| 3.3 | Transitive ratings | P3/P4 |
| 3.4 | General strength plus matchup exceptions | P5, with P2 where exceptions are independent residual cells |
| 3.5 | Latent interaction factors | P12, overlapping P5 |
| 3.6 | Component-based outcome prediction | U7, cross-job |
| 3.7, 3.13 | Pilot-adjusted estimation using repeated pilots and switchers | P10 |
| 3.8 | Population-specific matchup estimation | P7/P11 + C5, partial coverage |
| 3.10, 3.14 | Set-valued evidence and partially ordered comparisons | P6 |
| 3.11 | Direct strategy-value estimation | P8 |

**Residual gap in 3.8:** The sampled ingredients do not explicitly establish a matchup distribution standardized to a target pilot population. The map acknowledges this under P11. This leaves **U unit for a target pilot population**, as well as S target pilots, insufficiently covered despite sampling neighbouring methods.

P6 likewise covers partial identification of rankings more directly than the construction of probability bounds for every matchup.

### Job 4 — History

| Stage 1 | Merged family | Map match |
|---|---|---|
| 4.2, 4.6, 4.13 | Mechanical applicability and invariant-mechanism transfer | H6, partly found |
| 4.3, 4.9 | Forgetting schedules, including the limiting case of no discount | H2 baseline |
| 4.5 | Continuously evolving strength | H4 |
| 4.7 | Historical analogue retrieval | H8 |
| 4.8, 4.14 | Competing history policies weighted by predictive performance | H9 |
| 4.11 | Compatibility-controlled borrowing | H5 |

The full-history, equal-weight limit of H2 is mathematically included but not explicitly scheduled as a comparison. It is a distinct null hypothesis worth recording as such when counting coverage.

### Job 5 — Choice

| Stage 1 | Merged family | Map match |
|---|---|---|
| 5.3 | Uncertainty-integrated utility | D14 |
| 5.4 | Tournament attainment | D9 |
| 5.6 | Probability of superiority | D15 |
| 5.7 | Strategic equilibrium | D6 |
| 5.8 | Evolutionary persistence | D7 |
| 5.14 | Benchmark-relative downside protection | D5, with a different reference outcome |
| 5.16 | Information-value deferral | D18 |
| 5.17 | Consensus-gated shortlist | D16, with D11 for presentation |

For 5.17, agreement across analyses supplies the rejection criterion. D13 would instead aggregate expert opinions and does not capture the recorded principle.

### Job 6 — Validation

| Stage 1 | Merged family | Map match |
|---|---|---|
| 6.4 | Ranking verification | V10 |
| 6.5, 6.10, 6.11, 6.15 | Decision-value comparison, including threshold sweeps, logged-policy evaluation and disagreement subsets | V5, V11 where bounded |
| 6.8 | Continuous forecast monitoring | V8/V17 |
| 6.9 | Falsification and negative controls | V14, partly found |
| 6.12 | Selective-prediction evaluation | V12 |
| 6.14 | Revision and provenance replay | V15 |

Decision curves introduce an explicit utility-threshold sweep. I count that as a variation of decision-value evaluation. The disagreement subset changes the evaluation population, while the logged-policy implementation changes the identification assumptions.

**Total across the six sampled tables: 56 recorded entries.**

#### IV. Sampled families that may be variants

There are two different counting problems. Some sampled identifiers duplicate a principle, while some grouped identifiers represent materially different mechanisms.

### Likely duplicate or overlapping principles

| Sampled identifiers | Adjudication |
|---|---|
| P3/P4 | Already correctly grouped when sequential updating retains the same scalar strength model. Time evolution also recurs under H4. |
| C3/C4 | Already reasonably grouped as extrapolation of compositional dynamics. Pooling and transition assumptions remain variations. |
| P5/P12 | Merge where the cyclic interaction is simply a particular low-rank factorization. Keep separate where P5 imposes a distinct transitive/cyclic decomposition or P12 permits structure outside it. |
| C5/H7 | Same target-distribution reweighting principle applied to different jobs. Count once in a cross-job principle inventory. |
| C9/P6/V11 | Same partial-identification principle applied to population shares, comparisons and policy value. The identifying assumptions differ. |
| D5/D14 | Overlap where both integrate a loss over the same uncertainty distribution. Remain distinct when D5 protects against distributional ambiguity and D14 averages under a specified distribution. |
| D9/D14 | These can be composed. D9 specifies the tournament objective and D14 specifies treatment of estimation uncertainty. They are not mutually exclusive choice families. |
| U5/U7 | Embedding is a representation mechanism. If the representation directly feeds a label-free outcome model, the two identifiers describe successive parts of one approach. |
| V5/V11 | Bounded policy value is the partially identified version of policy evaluation. It is separately informative about identification, but not a second validation objective. |

An additional degeneracy affects the comparison with the current method. **D14 can produce exactly the same choice as D1** when utility is linear and the plugged-in estimates already equal the relevant posterior expectations. The distinction requires nonlinearity, consequential joint dependence, a different loss, or another reason integration changes the ordering.

### Proposed groupings that conceal different principles

| Identifiers | Reason to distinguish |
|---|---|
| C14/C15 | A transition model describes flows between strategies. Imitation specifies a behavioural mechanism driving adoption. One can estimate switching without assuming response to success. |
| P7/P10/P11 | Stratification changes the population compared, joint effects remove a pilot contribution, and pilot-dependent effects allow heterogeneous strategy performance. These answer different questions. |
| P1/P14 | Raw estimation and suppression are separate operations. Suppression can be applied to other estimators. |
| V8/V17 | Recording successive forecast failures and maintaining error guarantees under repeated inspection serve different functions. |
| D6/D7/D8 | These share strategic-response framing but use different solution concepts. Equilibrium, long-run evolutionary support and bounded reasoning need not select the same strategy. |

The sample already treats the last group as separately named approaches. The distinction matters if its final size is expressed as a count of principles.

#### V. Exclusions dependent on the current method's design

### Direct design dependence

| Exclusion | Dependency |
|---|---|
| **P2 — already current** | The current method uses a model-predicted prior. Excluding all P2 also removes the pooled-mean prior, a substantive alternative for D1. |
| **U3 — already current behind gates** | A subordinate clustering stage inside an expert taxonomy is different from allowing clustering to define the primary units. The current hierarchy determines the exclusion. |
| **H1/H3 — already current** | Using declared and detected boundaries together does not test either independently, their disagreement policy, or global against per-unit scope. |
| **D4 — already current** | The current worst-pairing leader implements one particular adversary. Minimax regret, constrained plausible fields and uncertainty sets over matchup values remain untested alternatives within D4. |
| **D11 — already current** | A non-dominated display is one presentation design. It does not exhaust human judgement procedures, especially the inexpensive public-evidence scorecard in 5.1. |
| **V1/V2/V3 — already current** | The chosen probability target, six origins and sealed protocol are particular implementations. Their presence does not establish coverage of alternative blocked designs, validation targets or prospective recording practices. |
| **D19 — no estimator** | Requiring a decision rule to provide an estimator imposes the current pipeline's decomposition. A threshold rule can consume existing evidence or operate directly on observed constraints. |
| **D20 — no estimator** | An individualized rule can define the decision target without replacing the matchup estimator. Public-data feasibility is a separate question. |
| **V6/V13 — no estimator** | An evaluation design or diagnostic does not need to generate an estimator to distinguish competing methods or diagnose failed advice. |

D1 itself is reasonably excluded as a separate research alternative if the current method is retained as an explicit comparator. The same reasoning applies to exact implementations of V1–V3. The problem is excluding the entire family based on one implementation.

### Conditional or inconsistently applied exclusions

- **D3 adaptive sampling.** The public-results constraint excludes commissioning new matches or tests. It does not exclude adaptive computation over existing records. Stage 1's 5.11 exposes that distinction.
- **C2 skill weighting.** Stable identities and history are also implicated by sampled P10. Holding C2 for feasibility while sampling P10 needs a consistent explanation of the different data requirements.
- **C16 transportability.** The necessary assumptions and target observations may be unavailable. However, whether transfer is identifiable can itself be investigated, including whether a contemplated C5 reweighting has sufficient support.
- **U10 behavioural grouping.** The partly found status is a legitimate evidence qualification, but C13, H6 and V14 are sampled despite analogous transfer gaps. The threshold for accepting an adjacent-field analogue appears inconsistent.
- **No fetched competitor use.** This criterion would exclude numerous sampled methods transferred from other domains if applied uniformly. It cannot independently distinguish D19, D20, V6 and V13 from the remainder.
- **P9 practitioner judgement.** Its documented own-testing component violates the evidence constraint. The public-record-only judgement alternative in 5.1 does not. Treating P9 as the sole practitioner baseline obscures that distinction.

### Exclusions grounded in the stated task

The following exclusions have independent scope or feasibility grounds.

- P13, D13 and C7 require evidence outside public tournament records in their documented forms.
- D3's acquisition of additional experimental observations is unavailable under a fixed public-results design.
- C10 and C12 require appropriate overlap or repeated detection data.
- D10 requires repeated events or multiple simultaneous selections.
- D12 serves a different decision-maker in the documented implementation.

#### VI. Corrections to the stated dimension-coverage assessment

The draft's uncovered-value inventory is broadly consistent with the comparison, with several qualifications.

| Dimension | Additional finding |
|---|---|
| **U** | Target-pilot-standardized matchup strength remains uncovered as a complete estimand. Sampling P7, P10 and P11 does not establish it. |
| **M** | Adaptive observation acquisition and adaptive computational sampling have different feasibility under the public-results constraint. |
| **L** | Regret and benchmark-relative performance are not explicit objective values. D4's inclusion in the current-method exclusion conceals the former. |
| **H** | The frame lacks field uncertainty represented without a single predictive composition. |
| **F** | Local similarity borrowing has no distinct value. |
| **W** | Prior-distribution transfer without directional transfer has no distinct value. |
| **O** | Predictive coverage and provenance/revision sensitivity are not explicit validation objects. |
| **C** | Decision-relative identity is absent alongside the acknowledged behavioural-identity gap. |

One further distinction cuts across the entire comparison. **Coverage of dimension values does not establish coverage of their consequential combinations.** The sample can contain hierarchical units, pilot adjustment, uncertainty integration and forward evaluation separately while lacking any approach that evaluates the resulting personalized decision under historical information constraints.

---

**Handback:** All 88 recorded entries classified against the supplied map and draft. No files changed, no delegation, no peeragent calls and no additional research. Verification was a manual crosswalk and count reconciliation. The partly found matches retain their original evidence limitations.
---

## Stage 3 output

### Completeness challenge 2 — Final judgement

**Advisory conclusion: revise the sample before commissioning it.** The draft spans substantially different approaches across all six jobs. The remaining concerns are omitted principles, exclusions that depend on the incumbent design, and several cases where coverage of a neighbouring method overstates coverage of the intended question.

#### 1. Stage 2 classification

Counts use the recorded stage 1 list and the same merging decisions as stage 2.

| Classification | Recorded entries | Merged groups |
|---|---:|---:|
| (i) Absent from map | 8 | 7 |
| (ii) Mapped but unsampled | 24 | 18 |
| (iii) Already sampled | 56 | 45 |
| **Total** | **88** | **70** |

The merged counts are job-level comparison groups. Some principles recur across jobs.

### Absent from the map

| Stage 1 | Principle | Nearest mapped neighbour |
|---|---|---|
| 1.11 | Decision-relative partitioning | U9/U10 |
| 2.10, 2.14 | Construction of alternative future fields or exposure envelopes | C9/D4 |
| 3.9 | Local analogue or kernel estimation | P12 |
| 3.12 | Common-reference comparison within comparable environments | P3 |
| 3.15 | Strategy-specific environmental response profiles | P8 |
| 4.12 | Transferring distributional prior information while discarding historical directional estimates | H5/H6 |
| 5.11 | Adaptive allocation of computation over fixed evidence | D3 |

Common-reference comparison merges into P3 when implemented entirely through scalar latent strengths. Adaptive computation is a procedural family whose inclusion depends on the map's treatment of computational methods.

### Mapped but unsampled

| Job | Map matches |
|---|---|
| Units | U3, U10, hierarchical U1+U3 |
| Field | C10, C12 |
| Strength | P2, especially its pooled-mean variant |
| History | H1, H3, their combination with D16 |
| Choice | D1, D4, D10, D11, D19 and incumbent-relative threshold variants |
| Validation | V1, V2, V3, including predictive coverage and blocked transfer evaluation |

The remaining 56 recorded entries receive sampled coverage, including partial and cross-job matches. The consequential qualifications are U7 covering component prediction indirectly, P11 leaving target-pilot standardization unresolved, and C13/H6 covering their intended applications by analogy.

### Merge and split decisions

- **Merge** scalar sequential ratings with P3 when only the updating schedule changes, C3/C4 as compositional extrapolation, and V11 with V5 as bounded policy evaluation.
- **Recognize recurring principles** across C5/H7 and C9/P6/V11.
- **Conditionally merge** P5/P12 when the cyclic model is simply a particular low-rank representation. Preserve the distinction where their structural restrictions differ.
- **Split** C14 switching from C15 imitation, P7 stratification from P10 adjustment and P11 effect heterogeneity, P14 suppression from P1 estimation, and V8 monitoring from V17 repeated-look validity.
- **Keep separate** D6/D7/D8. Their strategic solution concepts differ.
- **Check for decision equivalence** between D14 and current D1. Integrating linear utility can reproduce the plug-in ranking when the estimates already represent the relevant expectations.

#### 2. Uncovered-value judgements

These judgements concern the supplied candidates and their practical applicability. They do not generate additional map absences.

| Value | Judgement |
|---|---|
| D — opt-in telemetry | Genuine observation mechanism with self-selection concerns. Outside the specified evidence boundary. |
| D — operator data | Genuine alternative observation mechanism. Unavailable here. |
| D — simulation and own testing | Genuine alternative evidence families, represented by P13/P9. Exclusion is justified for the present task. |
| C — behaviour against opponents | Genuine grouping principle. U10 supplies an adjacent analogue. Sparse response profiles and outcome leakage are material complications. No fetched strategy-specific implementation is established. |
| S — target pilot population | Genuine estimand. Skill stratification, pilot adjustment and standardized heterogeneous effects answer different questions. P7/P10/P11 provide incomplete coverage. |
| T — imperfect detection | Genuine observation family, C12. Requires meaningful repeated detection opportunities. Presence alone does not establish entrant share. |
| T — overlapping sources | Genuine observation family, C10. Requires linkable overlapping records and defensible assumptions about dependence. |
| M — adaptive sampling | Genuine for active evidence acquisition, which the constraint excludes. Adaptive computation over fixed public evidence remains feasible and was independently identified in stage 1. |
| K — global versus per-unit | A consequential design comparison within H1/H3. A separate family arises when boundaries are inferred jointly with borrowing across units, already acknowledged under H3. |
| Y — shortlist | A genuine commitment choice. Shortlisting alone is an output distinction. Pareto filtering, threshold feasibility and uncertainty-based rejection provide different mechanisms for producing it. |

The most consequential incomplete combinations are target-pilot strength with pilot-dependent effects, behavioural grouping with prospective validation, and history-boundary scope with joint versus independent inference.

#### 3. Held-out check

Here I distinguish principle recovery from recovery of a specific implementation.

| # | Held-out family | Stage 1 | Domain map |
|---|---|---|---|
| 1 | Frequentist interval cells with display tiers | **Partial.** 3.1 included counts and intervals, without explicit display tiers. | **Partial.** P1/P14 cover raw cells and suppression. Explicit frequentist interval-based tiering is missing. |
| 2 | Probability of best under shared field and cell draws | **Recovered.** 5.6, with joint uncertainty in 5.3. Shared-draw construction was implicit. | **Recovered.** D15 with D14. Joint draws are not explicit. |
| 3 | Distance, reduction and density clustering | **Recovered.** 1.5. | **Recovered.** U3/U5. |
| 4 | Penalised offline and Bayesian online per-unit segmentation | **Recovered.** 4.4. | **Recovered.** H3. |
| 5 | Pair prediction from both component vectors | **Recovered.** 3.6. | **Partial.** U7 covers the principle. Missing as a job 3 estimator entry. |
| 6 | Nearest-neighbour or kernel cell filling | **Recovered.** 3.9. | **Absent.** P12 explicitly records this gap. |
| 7 | Optimal stopping for commitment | **Partial.** 5.16 covers information-value deferral without a sequential stopping policy. | **Partial.** D18 covers deferral. Explicit optimal stopping is absent. |
| 8 | Online performance-weighted expert aggregation | **Partial.** 4.14 covers competing history policies, without general expert ensembles. | **Partial.** H9 covers history hypotheses. General online aggregation is absent. D13 averages opinions. |

**My misses:** explicit display tiering, sequential optimal stopping, and general online expert aggregation. The latter two have neighbouring principles in my list.

**Map misses:** local analogue estimation is the clear independent absence. Component-based pair prediction, explicit stopping policies and general online expert aggregation are missing in their intended applications. Frequentist tiered interval reporting is an implementation-level gap.

The four known families supplied from earlier work were all recovered at least partially by both exercises. Of the four unsourced probes, neither the blind list nor the map explicitly recovered every mechanism.

#### 4. Questionable exclusions

| Exclusion | Concern |
|---|---|
| P2 already current | Removes pooled-mean shrinkage even though the incumbent uses model-predicted shrinkage. |
| U3 already current | Subordinate clustering behind gates does not examine clustering as the primary definition of units. |
| H1/H3 already current | Their combination leaves declared-only, detected-only and alternative boundary scopes unexamined. |
| D4 already current | Worst individual pairing does not exhaust constrained uncertainty sets or minimax regret. |
| D11 already current | The incumbent display does not exhaust public-evidence practitioner judgement or shortlist construction. |
| D19/D20/V6/V13 lacking an estimator | Choice rules and evaluation procedures need not supply a strength estimator. This criterion depends on the incumbent pipeline. |
| D3 unavailable | Justified for acquiring new observations, overly broad for adaptive computation. |
| C2 held while P10 sampled | Both face pilot-identification requirements. The feasibility standard needs consistent application. |
| U10 partly found | Comparable analogical evidence is accepted for C13, H6 and V14. |
| P9 as practitioner baseline | Own testing violates the evidence constraint. A public-record-only scorecard supplies an admissible human-judgement baseline. |

#### 5. Observed coverage

| Pass | Entries added | New merged groups | Sample overlap, entries | New sampled groups | New map-absent groups |
|---|---:|---:|---:|---:|---:|
| Pass 1 | 62 | 55 | 42 | 38 | 3 |
| Pass 2 | 26 | 15 | 14 | 7 | 4 |
| **Observed total** | **88** | **70** | **56** | **45** | **7** |

Pass 2 still produced four previously unidentified map gaps after merging. These counts provide no estimate of the total family population.

**Pass 1 additions opening dimensions or filling uncovered values** included behavioural identity, target-pilot estimation, local-neighbour borrowing, multiple prospective fields, and adaptive computational allocation.

**Pass 2 additions** included decision-relative identity, imperfect detection, overlapping-source reconstruction, common-reference contrasts, environmental response parameters, distribution-only historical transfer, regret, benchmark-relative objectives and explicit predictive coverage.

Some additions expose missing frame values while remaining variants of existing principles.

#### 6. Remedies and commissioning judgement

| Remedy | Findings addressed |
|---|---|
| **Refresh the map** | Investigate the seven blind-list candidate gaps and the held-out gaps in component prediction, stopping and online aggregation. Record tiered interval reporting as a variant. Preserve evidence qualifications. |
| **Revise the sample** | Restore explicit pooled-mean, boundary-scope and regret comparisons. Include a public-only judgement baseline and examine threshold-based shortlists. Separate pilot estimands and switching mechanisms. Apply feasibility exclusions consistently. |
| **Strengthen the challenge** | Retain independent held-out probes, distinguish principle recovery from implementation recovery, and test combinations of dimensions. Include probes that remove an entire assumed modelling stage. |

**Commissioning judgement: conditional revision required.** The sample is sufficiently developed to support a bounded refresh and revision. I would withhold approval of revision 2 as the final commissioning specification until the incumbent-dependent exclusions are resolved and the remaining map gaps receive explicit dispositions. Exhaustive discovery is unnecessary for that decision.

**Verification:** Reconciled all 88 recorded entries, 70 merged comparison groups and eight held-out probes against the supplied material. No files changed, delegation, peeragent calls or additional source searches.