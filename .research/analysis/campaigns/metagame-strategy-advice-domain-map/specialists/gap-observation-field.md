---
provenance: agent-synthesis
updated: 2026-12-20
campaign: metagame-strategy-advice-domain-map
facet: gap-observation-field
refresh: 1
---
# Gap facet: how results become observable and which population is estimated

Neutral description of eight candidate approach families. Each is described in its home field's terms from fetched sources; no ranking or recommendation. "Applied to competitive-game or tournament data" is answered only from fetched sources. Depth: `source-direct` unless noted per entry. Reading limits are in each attestation.

## (a) Modelling publication that depends on the result — selection models

- **Status:** found.
- **Native concepts:** selection methods; publication bias; weight function / selection mechanism; Copas selection model (latent variable Z_i with publication iff Z_i>0); p-curve and p-uniform as alternative implementations; sensitivity analysis over assumed severity of bias.
- **Principle:** model the probability that a result becomes available as a function of its size, direction, significance or precision, then maximise a weighted/conditional likelihood so the estimate of the underlying population effect adjusts for what was filtered out. [msa-gapobs-mcshane2016]{600} [msa-gapobs-almalik-copas]{601}
- **Inputs and assumptions:** the set of available studies with effect sizes and standard errors; a parametric or step-function selection mechanism; in Copas' form a joint-normal link between the selection noise and the study error. [msa-gapobs-almalik-copas]{601} The meta-analyst must "define the relevant population of studies", and publication bias covers "availability and accessibility of studies, including cost, language, and familiarity". [msa-gapobs-mcshane2016]{600}
- **Uncertainty:** likelihood-based confidence intervals; grids over selection parameters (alpha, beta) to show how the pooled estimate moves; an Egger-type test of selection. [msa-gapobs-almalik-copas]{601} The McShane authors advocate sensitivity analysis rather than a single adjusted estimate. [msa-gapobs-mcshane2016]{600}
- **Where used:** meta-analysis (psychology, medicine); extended to Bayesian and network settings per the Copas paper's introduction. [msa-gapobs-almalik-copas]{601}
- **Evidence level:** independently measured in simulation, with mixed results: p-curve and p-uniform "perform poorly in more realistic settings" while Hedges variants perform well, and the authors urge caution given "idealistic model assumptions". [msa-gapobs-mcshane2016]{600} Copas' method "is not robust against other realistic mechanisms" of publication bias. [msa-gapobs-almalik-copas]{601}
- **Applied to game/tournament data:** not found in fetched sources (one broad search returned no such application; search-level only).
- **Transfer note** `extends`: the family's object is a filter between occurrence and availability; in tournament data the analogous filter would be which events, lists or players are published. The fetched sources do not make this transfer.

## (b) Partially identified population composition — bounds under declared missingness

- **Status:** found.
- **Native concepts:** partial identification; identified bounds on unidentified population statistics; worst-case ("unabashedly conservative") analysis; ignorable nonresponse as the assumption being relaxed; bounding the asymptotic bias of weights and imputations.
- **Principle:** without assumptions about the missing data a statistic is not point-identified, but the observed data still imply a logically possible interval for it; report that interval, and add assumptions only explicitly. [msa-gapobs-horowitz-manski]{602}
- **Inputs and assumptions:** observed responses plus an always-observed covariate vector; a binary indicator of missingness; no assumption on the missing distribution (bounds), or stated restrictions to narrow them. Weights and multiple imputation assume nonresponse is ignorable. [msa-gapobs-horowitz-manski]{602}
- **Uncertainty:** the interval itself, plus sampling uncertainty in empirical examples; the stated purpose is "a domain of consensus among researchers who may hold disparate beliefs about what assumptions are appropriate". [msa-gapobs-horowitz-manski]{602}
- **Where used:** survey nonresponse (National Longitudinal Survey of Youth examples). [msa-gapobs-horowitz-manski]{602} Also carried into capture–recapture in (c). [msa-gapobs-sun-crc-partial]{604}
- **Evidence level:** demonstrated by proposers (analytic results with empirical examples). Only the abstract and introduction were read, so the width of bounds in practice was not examined here. Whether bounds are usually too wide to be useful is a recorded concern in this campaign's search results only (search-level, not fetched text); see Open questions.
- **Applied to game/tournament data:** not found.

## (c) Multiple-source capture–recapture (multiple systems estimation)

- **Status:** found.
- **Native concepts:** multiple systems estimation (MSE) / capture–recapture (CRC); lists; inclusion pattern; log-linear, decomposable graphical and latent-class models; list dependence; unobserved cell (in none of the lists); internal-consistency validation.
- **Principle:** the overlap pattern among several incomplete lists of the same population identifies how many members appear on no list, so total size can be estimated without a representative sample. [msa-gapobs-binette-mse]{603}
- **Inputs and assumptions:** several lists; independence across individuals (A1); identically distributed inclusion patterns, marginally (A2); and an identifying assumption (A3) — in log-linear models, no full-way interaction — about which the observed data "provides no information". [msa-gapobs-binette-mse]{603} CRC analyses also typically assume restricted inclusion dependence between samples, a closed population and homogeneous capture. [msa-gapobs-sun-crc-partial]{604}
- **Uncertainty:** bootstrap or resampling intervals; trajectories of estimates under perturbed data; or, in the partial-identification variant, confidence sets under bounds on pairwise capture probabilities (test inversion, profile likelihood). [msa-gapobs-binette-mse]{603} [msa-gapobs-sun-crc-partial]{604}
- **Where used:** population ecology, epidemiology, official statistics, social sciences; modern-slavery prevalence; people who inject drugs. [msa-gapobs-binette-mse]{603} [msa-gapobs-sun-crc-partial]{604}
- **Evidence level:** independently measured and contested. Binette & Steorts evaluate estimators on subsets with ground truth; the field has seen "harsh criticism for nearly two centuries", and "no 'ground truth' is available" for most applications. [msa-gapobs-binette-mse]{603} Sun et al. state that real surveys "often use convenience samples in which the assumed dependence cannot be guaranteed". [msa-gapobs-sun-crc-partial]{604}
- **Applied to game/tournament data:** not found.
- **Note** `{inferred: aggregate}`: (b) and (c) meet in the dependence-robust CRC paper, which is a partial-identification treatment inside a capture–recapture family; they are kept as separate principles here (bounding any missingness vs. using overlap among lists) but one source spans both.

## (d) Reporting-delay nowcasting

- **Status:** found.
- **Native concepts:** nowcast; occurred-but-not-yet-reported events; right-truncation; delay distribution; claims reserving (actuarial origin); time-homogeneous vs time-varying delay.
- **Principle:** estimate the delay between occurrence and availability from already-complete history, then inflate or predict the incomplete recent counts accordingly. [msa-gapobs-hohle-nowcast]{605}
- **Inputs and assumptions:** counts indexed by occurrence time and reporting delay; a delay distribution, assumed time-homogeneous in the base model and made covariate- or time-dependent in the hierarchical extension; a model for the underlying trend (penalised spline). [msa-gapobs-hohle-nowcast]{605}
- **Uncertainty:** full predictive distribution (Bayesian, negative-binomial counts); assessed with proper scoring rules against retrospectively known true counts. [msa-gapobs-hohle-nowcast]{605}
- **Where used:** outbreak surveillance; also AIDS/HIV, cancer registries, mortality monitoring, actuarial reserving. [msa-gapobs-hohle-nowcast]{605}
- **Evidence level:** demonstrated by proposers on one outbreak with retrospective truth. The homogeneity assumption gave "only small improvements" because delays changed with interventions and other factors, so the delay-changing structure mattered. [msa-gapobs-hohle-nowcast]{605}
- **Applied to game/tournament data:** not found.

## (e) Occupancy / imperfect-detection models

- **Status:** found at abstract level only (`substrate_confidence: search-summary`).
- **Native concepts:** site occupancy; detection probability; nondetection ≠ absence; detection/nondetection histories; covariates; missing observations.
- **Principle:** repeated detection/nondetection records separate whether a unit is present from whether it is noticed, giving an occupancy estimate corrected for imperfect detection. [msa-gapobs-mackenzie-occupancy]{606}
- **Inputs and assumptions:** the abstract states a likelihood-based model with covariates and allowance for missing observations; simulations show estimates "generally unbiased for moderate detection probabilities (>0.3)". Closure and repeated-visit requirements are not in the abstract and are not asserted here. [msa-gapobs-mackenzie-occupancy]{606}
- **Uncertainty:** likelihood-based; applied to 32 wetland sites. [msa-gapobs-mackenzie-occupancy]{606}
- **Where used:** wildlife monitoring (amphibians). In the one example the corrected occupancy for one species was 44% above the observed proportion; for another it was close to it. [msa-gapobs-mackenzie-occupancy]{606}
- **Evidence level:** demonstrated by proposers (simulation plus one field example), read at abstract depth.
- **Applied to game/tournament data:** not found.

## (f) Encounter distribution under Swiss/bracket pairing; tournament simulation

- **Status:** partially found. Simulation of pairing formats and pairing-driven opponent strength: found. A described approach for the distribution of opponents conditional on round and record, or for conversion rates from entry field to later rounds: not found as such in fetched sources.
- **Native concepts:** tournament format; Swiss system (pairing by similar score, predefined rounds); knockout; group + knockout; Monte-Carlo simulation under assumed winning probabilities; ranking accuracy; Swiss Gambit; agent-based simulation with the official FIDE pairing rules.
- **Principle:** simulate the format's pairing rule on assumed player strengths and read off what the format produces (ranking quality, who meets whom). [msa-gapobs-szikla-swiss]{607} [msa-gapobs-cseh-gambit]{608}
- **Inputs and assumptions:** latent strengths and a win-probability function that rises monotonically in strength difference; no ties or home advantage in Sziklai et al. [msa-gapobs-szikla-swiss]{607} Cseh et al. use the FIDE pairing system and chess-style strength. [msa-gapobs-cseh-gambit]{608}
- **What the sources say about encounter distribution:** "In each round ... players of similar score are paired against each other ... a weaker performance generally leads to weaker opponents", so who a player meets depends on record. [msa-gapobs-cseh-gambit]{608} Whether an early loss produces a better final rank "requires a high degree of predictability of match results" and gains are limited. [msa-gapobs-cseh-gambit]{608}
- **Uncertainty:** distributions over simulation runs under six probability assumptions. [msa-gapobs-szikla-swiss]{607}
- **Where used:** chess, esports, badminton, tournament-design research; the Swiss system is "especially" relevant to "emerging esports". [msa-gapobs-szikla-swiss]{607} [msa-gapobs-cseh-gambit]{608}
- **Evidence level:** demonstrated by the proposers via simulation; not validated against observed tournaments in the parts read.
- **Applied to game/tournament data:** simulated tournaments of players only; nothing fetched models strategy choices (decks/builds) or an entry-field-to-later-round composition shift. Absence recorded under Open questions.

## (g) Individual-level adoption dynamics: switching/retention and imitation

- **Status:** found (two sub-principles).
  1. **Transition (Markov) models of switching.** Native concepts: transition probability matrix; stationary distribution; brand share. A matrix of switching probabilities among options, estimated here from aggregate share series alone under assumptions, because individual-level records are "difficult to obtain". [msa-gapobs-chiba-markov]{610} The assumption is that each observed share vector is the stationary distribution of an underlying Markov process; the authors say the matrix cannot be "uniquely determined" from shares alone. [msa-gapobs-chiba-markov]{610} Demonstrated by proposers on automobile share data. [msa-gapobs-chiba-markov]{610}
  2. **Imitation/diffusion (Bass-type).** Native concepts: innovation coefficient p, imitation coefficient q, market potential, adopter fraction F(t); dF/dt=[1−F(t)][p+qF(t)]; extensions as counting, diffusion and uncertain processes; agent-based alternatives. [msa-gapobs-langrene-bass]{611} Imitators "are influenced by the decisions of other members within the social system". [msa-gapobs-langrene-bass]{611} Estimation uses classical techniques through Bayesian filtering; a linear Kalman filter is a poor fit because the Bass model "is fundamentally nonlinear". [msa-gapobs-langrene-bass]{611}
- **Applied to game data (found):** Zuparic et al. use weekly crowd-sourced Hearthstone archetype frequencies and win-rates (a plugin recorded the play of 2,000–5,000 contributing players per week) and test a choice rule where choice depends on the previous period's frequencies and win-rates with a class-switching hurdle; the rule explains "approximately 20% of the Hearthstone meta" for most periods, and explained information drops after large system changes. [msa-gapobs-zuparic-hearthstone]{609}
- **Uncertainty:** entropy-based explained-share measure in the game paper; the survey covers parameter estimation methods. [msa-gapobs-zuparic-hearthstone]{609} [msa-gapobs-langrene-bass]{611}
- **Evidence level:** switching from aggregates: demonstrated by proposers. Bass-type: long-standing home-field literature (a 2026 survey); I did not read an independent forecast evaluation. Game application: documented by its authors on one game; it measures explanatory share, not forecast accuracy.
- **Applied to game/tournament data:** yes for Hearthstone (above). Not found for paper-format tournament data or for imitation specifically toward visible winners in a game.

## (h) Cross-population transfer: transportability / domain shift

- **Status:** found for the formal treatment; the game-specific question (online data to in-person events) found only as practitioner opinion.
- **Native concepts:** external validity; transportability; selection diagram; do-calculus; study vs target population; transport formula.
- **Principle:** the analyst states, in a diagram, which mechanisms differ between populations; graph criteria then decide before data collection whether a target-population quantity can be computed from study-population findings plus target observations, and how. [msa-gapobs-pearl-transport]{612}
- **Inputs and assumptions:** experiments in a study population, observational data in the target, and an analyst-declared difference structure; "if the target environment is arbitrary, or drastically different ... nothing can be transferred". [msa-gapobs-pearl-transport]{612}
- **Uncertainty:** the paper's contribution is deciding identifiability; it contrasts itself with meta-analysis and hierarchical models whose performance is "evaluated primarily by simulation". [msa-gapobs-pearl-transport]{612}
- **Evidence level:** formal results by the proposers; this is a causal-effect framework, so a mapping onto forecasting an event's strategy shares is `extends` and not made in the source.
- **Applied to game/tournament data:** not found formally. Practitioner statements from professional Magic, via a tool-processed extract (`{confidence: search-summary}`): online data comes from sources like MTGMelee and Magic Online events, win rates "are important, but not necessarily because they are accurate", top decks "naturally have a higher win rate against non-tier decks", and one player is sceptical of ladder data. [msa-gapobs-magicgg-data]{613}

## Decision dimensions with reusable values

- **Target population:** the entry field of a given event; the field in later rounds or after a cut; the whole circulating strategy population; the unobserved or unpublished part of it. (a) targets the unfiltered study population [msa-gapobs-mcshane2016]{600}; (c) targets the unlisted part [msa-gapobs-binette-mse]{603}; (d) targets eventual counts [msa-gapobs-hohle-nowcast]{605}; (f) targets who is met by round and record [msa-gapobs-cseh-gambit]{608}; (h) targets a different population from the data's [msa-gapobs-pearl-transport]{612}.
- **Observation mechanism:** result-dependent publication [msa-gapobs-almalik-copas]{601}; unit-level nonresponse/missingness [msa-gapobs-horowitz-manski]{602}; list membership overlap [msa-gapobs-binette-mse]{603}; detection with repeated records [msa-gapobs-mackenzie-occupancy]{606}; reporting lag [msa-gapobs-hohle-nowcast]{605}; self-selected contribution [msa-gapobs-zuparic-hearthstone]{609}.
- **Information timing:** complete-after-the-fact vs incomplete-in-the-recent-window (nowcast) [msa-gapobs-hohle-nowcast]{605}; record-dependent pairing within an event [msa-gapobs-cseh-gambit]{608}.
- **Unit of data:** individual-level histories vs aggregate shares only [msa-gapobs-chiba-markov]{610}; lists of units [msa-gapobs-binette-mse]{603}; study-level effects [msa-gapobs-almalik-copas]{601}.
- **Missingness assumption:** ignorable [msa-gapobs-horowitz-manski]{602}; parametric selection [msa-gapobs-almalik-copas]{601}; bounded only [msa-gapobs-horowitz-manski]{602}; dependence bounded between sources [msa-gapobs-sun-crc-partial]{604}.
- **Population change:** closed population assumed in CRC [msa-gapobs-sun-crc-partial]{604}; time-varying delay [msa-gapobs-hohle-nowcast]{605}; behaviour disrupted by external change (publisher patches) [msa-gapobs-zuparic-hearthstone]{609}.

## Scenarios (including adverse)

1. **Results published mainly for successful entries.** (a) would estimate and bound the distortion, but needs a selection mechanism; Copas' form performs unevenly when the true mechanism differs. [msa-gapobs-almalik-copas]{601} Adverse: the mechanism is unknown, and selection-model estimates are sensitive to it. [msa-gapobs-mcshane2016]{600}
2. **Several incomplete sources cover overlapping parts of the field.** (c) estimates the unseen share. Adverse: sources that are conveniences correlated with each other make dependence untestable, which is why the bounds version exists. [msa-gapobs-sun-crc-partial]{604}
3. **Recent events not yet fully reported.** (d) completes recent counts. Adverse: if the delay distribution itself shifts (as it did during the outbreak), a time-homogeneous delay model gives little gain. [msa-gapobs-hohle-nowcast]{605}
4. **Only aggregate shares visible, switching wanted.** (g1) infers a transition matrix. Adverse: non-uniqueness without extra assumptions. [msa-gapobs-chiba-markov]{610}
5. **A rule change or card change reshuffles choices.** The Hearthstone study found explained information fell sharply after large changes, so choice-from-history models are weakest when most needed. [msa-gapobs-zuparic-hearthstone]{609}
6. **Online data used as stand-in for in-person events.** No fetched formal treatment; practitioners hedge on this. [msa-gapobs-magicgg-data]{613}

## Contradictions

- **Model-based adjustment vs bounds-only.** Selection-model and ignorability-based methods obtain a single adjusted estimate from an assumed mechanism [msa-gapobs-almalik-copas]{601} [msa-gapobs-horowitz-manski]{602}; Horowitz & Manski argue the literature over-focuses on such "best-case" assumptions and report what survives without them. `{contested: how much untestable assumption is acceptable}`. These positions stand side by side; I do not adjudicate.
- **Point estimate or sensitivity analysis.** McShane et al. advocate using selection methods less for a single estimate and more for sensitivity analysis [msa-gapobs-mcshane2016]{600}; the Copas paper notes Copas' method has been preferred in a comparison for its more conservative standard errors but fails under other mechanisms [msa-gapobs-almalik-copas]{601}. `tension`.
- **Capture–recapture dependence.** Binette & Steorts treat the identifying assumption as unavoidable and untestable, and assess sensitivity by trajectories [msa-gapobs-binette-mse]{603}; Sun et al. replace it with bounds and report confidence sets [msa-gapobs-sun-crc-partial]{604}. `qualifies` rather than contradicts: different treatments of the same untestability.

## Disconfirming analysis

- (a) Searched attested sources for evidence that selection models work across mechanisms: McShane finds Hedges variants perform well in realistic settings but p-curve/p-uniform do not [msa-gapobs-mcshane2016]{600}; Almalik finds Copas fails under other mechanisms [msa-gapobs-almalik-copas]{601}. Net: family-internal variants differ; no source shows robustness to an unknown mechanism.
- (b) No source I read reports the width of bounds in practice; the "bounds too wide" concern is not in the fetched text, so it is left as an open question rather than asserted.
- (c) Disconfirming material present and prominent: two centuries of criticism, untestable assumption A3, convenience samples. [msa-gapobs-binette-mse]{603} [msa-gapobs-sun-crc-partial]{604}
- (d) Disconfirming: delay changes defeated the time-homogeneous model. [msa-gapobs-hohle-nowcast]{605}
- (e) Could not test assumptions because only the abstract was read.
- (f) The simulation papers assume a monotone win-probability model on a single strength attribute; no matchup-structured (non-transitive) strength was found in what I read. `{inferred: absence}` — the sections on the six probability assumptions were not read, so this is not established.
- (g) The Hearthstone rule explains about 20% and collapses after changes. [msa-gapobs-zuparic-hearthstone]{609} The Bass survey notes linear filters fail on the nonlinear model. [msa-gapobs-langrene-bass]{611}
- (h) The source stresses transport is impossible for arbitrary targets. [msa-gapobs-pearl-transport]{612}

## Open questions and evidence absences

- No fetched source applies (a), (b), (c), (d), (e) or a formal (h) to competitive-game or tournament data. One broad search for such applications found nothing (search-level only).
- (e) was read at abstract depth; its closure/repeat-visit assumptions are unattested here.
- For (f), no source examined the composition shift between entry field and later rounds or post-cut, nor strategy-choice-dependent pairing; only player-strength simulations.
- For (b), practical bound width is unattested.
- For (g), no independent forecast-accuracy evaluation read; the Hearthstone data source is a self-selected plugin sample. [msa-gapobs-zuparic-hearthstone]{609}
- Several full texts were read only in their opening sections; method and results sections are unread (see attestations).

## Vocabulary

selection model / weight function; publication bias; partial identification / identified bounds / worst-case analysis; ignorable nonresponse; multiple systems estimation = capture–recapture; list dependence; inclusion pattern; nowcast; right-truncation; occurred-but-not-reported; detection probability / occupancy; Swiss system / Swiss gambit; stationary distribution / transition matrix; innovation coefficient p / imitation coefficient q; transportability / selection diagram.

## Revisit if

- A source applying any of (a)–(e) to tournament or ladder data surfaces.
- The unread method/results sections of the attested sources change a stated assumption or evidence level, especially (e), (b) and (f).
- The project's target population (entry field, later rounds, post-cut) changes.
- An independent forecast evaluation of switching or imitation models on game data is found.
