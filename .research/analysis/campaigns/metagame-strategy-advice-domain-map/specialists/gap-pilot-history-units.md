---
provenance: agent-synthesis
updated: 2026-12-19
campaign: metagame-strategy-advice-domain-map
facet: gap-pilot-history-units
refresh: 1
---

# Facet brief: separating strategy from pilot, surviving a change, and unit identity (candidates a-k)

Neutral description of eleven candidate approach families. Sources are fetched texts only; where no source was found a candidate is marked "not found" and not described. Evidence-level vocabulary: advocated / documented / demonstrated by proposers / independently measured. Depth: sources with `source-direct` were read as text; the two phylogenetics rebuttal papers [msa-gappilot-greenhill-horizontal]{716} and [msa-gappilot-currie-horizontal]{717} were read as tool extracts only (`{confidence: search-summary}`).

## Candidate (a): joint estimation of player and strategy effects

- **Status:** found in two home fields; the player-plus-strategy form for a competitive game was **not found** in any fetched source.
- **Native concepts:** adjusted plus-minus, regularized adjusted plus-minus (RAPM), segment of play, design matrix of +1/-1/0 player indicators [msa-gappilot-kharrat-soccer-pm]{701}; person effect and firm effect, AKM model, analysis of covariance with two high-dimensional effects, mixed effects, conditional modes [msa-gappilot-abowd-mixed-effects]{703}.
- **Principle:** regress outcomes on indicators for every contributing unit at once so that each unit's coefficient is adjusted for who else was involved; the adjustment is the separation of effects.
- **Inputs and assumptions:** an observation lists which units were present (a stint of play with a fixed set of players in sport; a job linking a person and a firm in labour data). Effects are additive. In soccer, X'X is singular or near-singular because few substitutions occur and the same groupings of players recur, so ordinary least squares fails and ridge regularisation is used [msa-gappilot-kharrat-soccer-pm]{701}. In the labour setting, identification of one effect type depends on units that appear with more than one counterpart (see (b)) [msa-gappilot-abowd-mixed-effects]{703}.
- **Uncertainty:** ridge shrinkage with the penalty and a time-weighting hyperparameter chosen by 10-fold cross-validation on out-of-sample Brier score [msa-gappilot-kharrat-soccer-pm]{701}; in the labour setting, mixed-effects conditional modes, or leave-one-out bias correction of variance components [msa-gappilot-abowd-mixed-effects]{703}.
- **Where used:** basketball, ice hockey and soccer player ratings (the soccer paper reports attributions to Rosenbaum 2004, Sill 2010, Macdonald 2012 for earlier uses, cited through [msa-gappilot-kharrat-soccer-pm]{701}); wage decomposition; the labour paper says the model's statistical origin is animal breeding (cow effect and ancestry/sire effect) [msa-gappilot-abowd-mixed-effects]{703}.
- **Evidence level:** documented across several fields; the soccer application is demonstrated by its proposers on 20,868 games from 11 leagues [msa-gappilot-kharrat-soccer-pm]{701}; independent measurement exists for the labour version (Bonhomme et al. 2022 conclusion that limited-mobility bias is severe, quoted in [msa-gappilot-abowd-mixed-effects]{703}).
- **Applies to competitive-game or tournament data?** Sport: yes (soccer). Tournament strategy/deck data: no fetched source. Closest game source is a paired-comparison model for chess with one scalar strength per competitor [msa-gappilot-glickman-strength-ties]{702}, which does not separate player from chosen strategy.

## Candidate (b): within-player crossover comparison

- **Status:** found only as the "movers" identification logic of the fixed-effects person/firm model; no standalone crossover design, and no application to players switching strategies, was found.
- **Native concepts:** movers, mobility graph, connected group (largest connected set), limited-mobility bias, leave-one-out correction [msa-gappilot-abowd-mixed-effects]{703}.
- **Principle:** a unit observed under more than one counterpart links the counterparts' effects, so comparisons are made within the unit.
- **Inputs and assumptions:** repeated observation of the same unit under different counterparts; analysts restrict to the largest connected group; within it, jobs joined to the rest by a single edge cause singularities and bias [msa-gappilot-abowd-mixed-effects]{703}. Additive effects (as in (a)).
- **Uncertainty:** bias correction (leave-one-out) or shrinkage (mixed effects); the authors state well-implemented mixed-effects methods do not suffer limited-mobility bias [msa-gappilot-abowd-mixed-effects]{703}.
- **Where used:** labour economics (wage studies).
- **Evidence level:** documented, with independent critique of the fixed-effects variant (above).
- **Games/tournaments:** no fetched source. `{inferred: extension}` the sparse-link problem has an obvious analogue where few players switch strategies; this is not asserted by any source.

## Candidate (c): heterogeneous player-by-strategy effects; standardising; familiarity

- **Status:** found in parts; the specific "distribution of matchup effects across players, then standardise to an intended population" was **not found** as a described approach.
- **Native concepts:** player-champion experience, champion mastery points [msa-gappilot-do-lol-champion-experience]{704}; strength-dependent order and tie effects [msa-gappilot-glickman-strength-ties]{702}; covariate shift and importance weighting (target-population reweighting) [msa-gappilot-lu-importance-weighting]{707}.
- **Principle:** effect of a strategy is allowed to differ with the pilot (experience, skill level), and estimates are reweighted or conditioned to a target pilot population.
- **Inputs and assumptions:** per-player experience features on the chosen option (mastery points and ranked win rate on the champion); in the League of Legends study these were the only features among those tried that were suitable predictors [msa-gappilot-do-lol-champion-experience]{704}. Covariate-shift reweighting assumes p(y|x) is unchanged while the input distribution differs, and the weights can have high variance in finite samples [msa-gappilot-lu-importance-weighting]{707}.
- **Uncertainty:** accuracy and standard error across models (75.1% DNN; 75.4% gradient boosting with larger standard error) [msa-gappilot-do-lol-champion-experience]{704}; in the paired-comparison model, posterior estimates of strength-dependent parameters [msa-gappilot-glickman-strength-ties]{702}.
- **Where used:** League of Legends ranked play (NA, 2020, Iron-Diamond); US Chess Open 2006-2019 [msa-gappilot-glickman-strength-ties]{702}.
- **Evidence level:** demonstrated by proposers. The LoL paper attributes to Chen et al. a finding that player-champion experience was more influential than champion or player experience alone (60.24% accuracy), cited through [msa-gappilot-do-lol-champion-experience]{704}. Chess: estimated white advantage rises from 0.545 to about 0.554 of decisive games between average and strong evenly matched players, and draw likelihood rises with absolute strength [msa-gappilot-glickman-strength-ties]{702}.
- **Games:** yes (LoL, chess); neither is a deck-selection game with a shifting metagame. The LoL authors conclude players "should only play champions that they have mastered" [msa-gappilot-do-lol-champion-experience]{704}; their stated limits include no coverage of top 1% play and a changing player base.

## Candidate (d): local analogue estimation of sparse cells

- **Status:** found (low-rank matrix completion of pairwise tables); nearest-neighbour and kernel variants **not found** in fetched sources.
- **Native concepts:** matrix completion, singular value thresholding, nuclear norm, low-rank hypothesis, true winning-probability matrix, Bradley-Terry-Luce ratings with low-rank MAP [msa-gappilot-ji-march-madness-mc]{710}, [msa-gappilot-massion-tennis-lowrank]{711}.
- **Principle:** assume the pairwise table has few degrees of freedom (a hidden structure of types), so observed cells determine missing cells.
- **Inputs and assumptions:** a sparse pairwise table; the tennis thesis postulates a true winning-probability matrix that generated all results and a low-rank structure that "reveal[s] some main types of players" [msa-gappilot-massion-tennis-lowrank]{711}. The basketball study completes team-by-team performance-statistic matrices (not win probabilities directly), notes only 3,771 games in a 2015 regular season, and needed a tuned weight parameter, averaging 50 completions because some settings produced negative values [msa-gappilot-ji-march-madness-mc]{710}.
- **Uncertainty:** point predictions evaluated by log loss (basketball: 0.529547 on the 2015 tournament, 49 of 63 games correct) [msa-gappilot-ji-march-madness-mc]{710}; the thesis uses ML, MAP and conditional-mean estimators and derives that symmetric priors do not affect prediction accuracy [msa-gappilot-massion-tennis-lowrank]{711}.
- **Where used:** NCAA basketball (Kaggle competition entry), men's tennis 2000-2016 (46,652 matches); the thesis is a master's thesis, not peer reviewed.
- **Evidence level:** demonstrated by proposers (a ranked 61 of 347 entry against a seed benchmark 0.56915 vs 0.59071 on stage one) [msa-gappilot-ji-march-madness-mc]{710}.
- **Competitive-game strategy data:** no fetched source. Both applications are individual or team identity tables, where units persist across years; the thesis itself chose tennis partly because team composition changes yearly in team sports [msa-gappilot-massion-tennis-lowrank]{711}.

## Candidate (e): matchup estimates from simulation or self-play

- **Status:** found.
- **Native concepts:** AI proxies of play styles, black-box win-probability function, simulated matches, evolutionary balancing, win-rate matrix [msa-gappilot-chen-qdeckrec]{712}, [msa-gappilot-silva-hearthstone-meta]{713}.
- **Principle:** replace observed human results with win rates from simulated games between agents.
- **Inputs and assumptions:** a rules engine and an agent. Q-DeckRec defines win probability as f(deck_p; deck_o, A_p, A_o), approximated by many simulated matches, and states a sufficient number must be simulated for stable estimates [msa-gappilot-chen-qdeckrec]{712}. The Hearthstone study uses a breadth-first-search agent with a heuristic to approximate Aggro or Control play and calls it "sub optimal" but sufficient for its experiments [msa-gappilot-silva-hearthstone-meta]{713}.
- **Uncertainty:** simulated win-rate sampling; no human-play validation reported in the passages read.
- **Where used:** deck recommendation against specified opponents (Q-DeckRec) and designer-side balancing toward 50% matchups (Hearthstone study). The second purpose is not competitor advice.
- **Evidence level:** demonstrated by proposers.
- **Limitations recorded by proposers:** Q-DeckRec's proxy is a greedy heuristic not trained on human traces; online patches change cards and the authors want to transfer knowledge without full re-training [msa-gappilot-chen-qdeckrec]{712}. Earlier genetic-algorithm builders needed hours or days per run because each fitness needs many simulated matches (same source).
- **Tournament data:** these papers do not combine simulated and observed tournament results; no fetched source does.

## Candidate (f): mechanism- or component-specific invalidation; modular transfer

- **Status:** found only as analogues; dependency-scoped invalidation by named components was **not found** as a described approach.
- **Native concepts:** regional (local) concept drift, local drift degree, suspending only drifted regions [msa-gappilot-liu-regional-drift]{706}; causal mechanism transfer under independent component shift [msa-gappilot-lu-importance-weighting]{707}.
- **Principle:** discard history only where the change touched the data-generating process, and carry over what a shared mechanism preserves.
- **Inputs and assumptions:** regional drift needs a feature-space density comparison between old and new samples and discards only instances in regions where density changed [msa-gappilot-liu-regional-drift]{706}. Causal mechanism transfer assumes domains share a causal mechanism, in a multi-source few-shot regression setting [msa-gappilot-lu-importance-weighting]{707}.
- **Uncertainty:** accuracy on benchmark streams (including an electricity-price set) [msa-gappilot-liu-regional-drift]{706}.
- **Evidence level:** demonstrated by proposers; the regions are defined by data density, not by dependency on named components, so the mapping to "changed cards or rules touch which matchups" is `{inferred: analogy}` and `extends` the sources.
- **Games:** none. Q-DeckRec lists transfer after patches as unsolved future work [msa-gappilot-chen-qdeckrec]{712}.

## Candidate (g): conditional exchangeability / covariate-shift treatment

- **Status:** found in the transfer-learning form (covariate shift, importance weighting); the causal-inference vocabulary "conditional exchangeability" was not in a fetched source.
- **Native concepts:** covariate shift, importance weight (test-over-training density ratio), IWERM, adaptive importance weighting [msa-gappilot-lu-importance-weighting]{707}.
- **Principle:** keep all history and reweight it so training inputs resemble the target period's inputs, valid when the outcome given the inputs is unchanged.
- **Inputs and assumptions:** p_tr(y|x) = p_te(y|x) with p_tr(x) != p_te(x); features that make the change "immaterial" must be observed. Weights are unstable when their variance is high, so stabilised (adaptive) versions are preferred in finite samples [msa-gappilot-lu-importance-weighting]{707}.
- **Uncertainty:** consistency results for the weighted estimator; finite-sample instability is acknowledged (same source).
- **Where used:** general supervised learning under distribution shift (medical records, autonomous driving examples).
- **Evidence level:** documented (review).
- **Games:** none fetched.

## Candidate (h): recurring-regime retrieval

- **Status:** found.
- **Native concepts:** recurrent concept drift, concept history, pool of classifiers, concept repository, partial and evolving recurrence, periodic/semi-periodic/random recurrence [msa-gappilot-gunasekara-recurrent-drift]{705}.
- **Principle:** store a model or data summary per past regime and, when the current stream resembles a stored regime, reuse it.
- **Inputs and assumptions:** a way to compare the present sample with stored concepts (e.g. RCD compares the current buffer against a pool using a multivariate non-parametric test); recurrence may be partial or may evolve into a different concept, and random recurrence is hard to determine [msa-gappilot-gunasekara-recurrent-drift]{705}.
- **Uncertainty:** drift detectors; evaluation depends greatly on the base classifier chosen (same source).
- **Where used:** streaming data (weather, time of day examples).
- **Evidence level:** documented (survey); the survey flags evaluation methodology as a design concern.
- **Games:** none in the text read.

## Candidate (i): historical model competition; joint change-point models

- **Status:** found for forecast combination with time-varying weights and for joint changepoints; "online expert aggregation" as a named literature was seen only in search-result text and is **not attested** here.
- **Native concepts:** model averaging, forecast combination, time-varying model weights, structural instability [msa-gappilot-ravazzolo-forecast-combination]{708}; hierarchical changepoint prior exchangeable across sequences, empirical Bayes [msa-gappilot-fan-mackey-basic]{709}.
- **Principle:** hold several hypotheses about which history applies and weight them by predictive performance; or infer change locations jointly across related series so evidence about one series informs another.
- **Inputs and assumptions:** the combination study works on data with low predictability and structural instability; the changepoint model assumes sequences homogeneous between changepoints and co-occurrence of changepoints across sequences [msa-gappilot-fan-mackey-basic]{709}.
- **Uncertainty:** Bayesian posteriors over weights and parameters; out-of-sample forecast accuracy over long evaluation periods [msa-gappilot-ravazzolo-forecast-combination]{708}.
- **Where used:** financial and economic series; DNA copy number and stock volatility.
- **Evidence level:** demonstrated by proposers (simulation and an S&P 500 application).
- **Reported result:** time-varying weight schemes beat other averaging schemes under low forecast correlation and structural location shifts; marginal-likelihood Bayesian averaging performed poorly when forecast correlation was low [msa-gappilot-ravazzolo-forecast-combination]{708}.
- **Games:** none.

## Candidate (j): grouping artifacts by behavioural or outcome equivalence

- **Status:** partly found; grouping **strategies** by response profile against opponents was **not found** as a described approach.
- **Native concepts:** strategic view, cluster-based representation, "twins" game [msa-gappilot-ficici-twins]{714}; low-rank "types" in a probability table [msa-gappilot-massion-tennis-lowrank]{711}.
- **Principle:** agents (or players) with similar payoff-relevant behaviour are treated as one unit, with clustering and payoffs learned from strategy profiles and payoffs from observation or a simulator [msa-gappilot-ficici-twins]{714}.
- **Inputs and assumptions:** profiles and payoffs; the clustering is of agents, not of strategies. The abstract reports lower regret than model-free methods with few observations (proposers' result).
- **Evidence level:** demonstrated by proposers.
- **Games:** many-player game-theory instances; no tournament data. The tennis thesis's low-rank hypothesis implies latent types but does not cluster artifacts by composition-independent behaviour as an end in itself [msa-gappilot-massion-tennis-lowrank]{711}.

## Candidate (k): lineage reconstruction

- **Status:** found as an actively disputed method in cultural evolution; application to software, decks or texts as version lineage was **not found** in fetched sources.
- **Native concepts:** phylogeny, cladistics, descent with modification, homology, horizontal transmission, reticulation, network models [msa-gappilot-gabora-cultural-lineage]{715}.
- **Principle:** identity and relatedness of artifacts are defined by descent between versions, inferred from shared traits.
- **Inputs and assumptions:** tree-like descent; similarity reflects homology. Critics: artifacts can converge as alternative solutions to similar constraints, and cultural relatedness arises through horizontal (inter-lineage) transmission, producing a bushy, reticulated tree; relatedness may sit at a conceptual (functional) level that attribute-based methods miss [msa-gappilot-gabora-cultural-lineage]{715}.
- **Uncertainty:** simulation studies of robustness: topologies stayed accurate at realistic borrowing levels while date estimates were less robust [msa-gappilot-greenhill-horizontal]{716} `{confidence: search-summary}`; phylogenetic comparative methods can be robust to horizontal transmission under stated conditions (bifurcating tree known without error, Brownian trait evolution, unsystematic borrowing) [msa-gappilot-currie-horizontal]{717} `{confidence: search-summary}`.
- **Evidence level:** documented as a debate, with simulation evidence on both sides; no independent measurement on designed artifacts.
- **Games:** none.

## Decision dimensions with reusable values

1. **Strength estimand:** unit-alone effect; unit effect net of pilot (adjusted/crossed effects) [701][703]; unit effect for a target pilot population (reweighted) [707]; unit effect under agent play (simulated) [712].
2. **Link structure required for separation:** shared-unit appearances (movers, overlapping line-ups) [701][703]; none required for simulated play [712].
3. **Sparse-cell filling:** none; shrinkage toward a prior [701]; low-rank structure [710][711]; simulation [712][713].
4. **Unit of historical transfer after a change:** whole history kept; history in the unchanged region of feature space [706]; shared mechanism [707]; stored regime model [705]; weighted set of competing history hypotheses [708].
5. **Structural assumption:** additivity of effects [701][703]; invariance of p(y|x) [707]; low rank [711]; tree-like descent [715]; recurrence of regimes [705]; co-occurring changepoints [709].
6. **Uncertainty carrier:** ridge penalty chosen by cross-validation [701]; mixed-effects conditional modes [703]; Bayesian posterior over weights [708]; log loss on held-out matchups [710].
7. **Unit identity:** by composition (default in these sources); by response profile [714]; by descent [715].

## Scenarios

- **Favourable:** many players appear with several strategies and many strategies appear with several players, so the link graph is well connected; additive effects are adequate [703].
- **Adverse, sparse links:** few players switch strategies, so strategy effects are identified through a handful of linking observations; in the labour analogue this is the limited-mobility bias that fixed-effects estimates suffer and bias correction targets [703]. `{inferred: analogy}`
- **Adverse, collinearity:** the same line-ups recur (soccer centre-back pairs), making the design near-singular; ridge is the response [701]. Players who always play one strategy create the same structure in a pilot-by-strategy design `{inferred: analogy}`.
- **Adverse, pilot heterogeneity:** effect of an option rises or falls with pilot skill (Glickman's skill-dependent order effect; LoL mastery); an average effect misdescribes both groups [702][704].
- **Adverse, proxy mismatch:** simulated agents are weaker or different from tournament players (greedy or BFS heuristics) [712][713].
- **Adverse, rules change:** a patch alters cards; the simulated and observed win rates change in unclear regions; Q-DeckRec names the transfer problem as open [712]; regional-drift methods need density comparisons that sparse new data may not support [706].
- **Adverse, regime recurrence not exact:** returns may be partial or evolve into another concept [705].
- **Adverse, hypothesis competition with similar forecasts:** marginal-likelihood weighting did poorly when forecasts were weakly correlated in the simulation study [708].

## Contradictions

- **Cultural phylogenetics, robust vs distorted.** [msa-gappilot-greenhill-horizontal]{716} (extract): borrowing does not necessarily invalidate phylogenetic inference, topologies are robust at realistic borrowing levels under a tree-like Dollo simulation. [msa-gappilot-gabora-cultural-lineage]{715}: horizontal transmission and convergence distort phylogenetic reconstruction for artifacts, and conceptual relatedness is missed. Positions stand side by side; they are made on different evidence (simulated language data vs archaeological artifacts) `{contested: validity of tree models for designed artifacts}`.
- **Constant vs strength-dependent order effects.** [msa-gappilot-glickman-strength-ties]{702} states classical paired-comparison extensions hold ties and order effects constant and fit poorly; the plus-minus and crossed-effects models treated here ([701], [703]) assume additive, homogeneous coefficients. `{incommensurable: different outcomes (win/loss/draw vs margin/earnings)}`.
- **Accuracy vs log loss on completed matrices.** [msa-gappilot-massion-tennis-lowrank]{711} derives that accuracy-maximising probabilities should be clipped to zero or one; [msa-gappilot-ji-march-madness-mc]{710} is scored by log loss and was penalised for confident upset losses (0.95 on a seed that lost). `{incommensurable: different scoring rules}`.
- **Fixed vs mixed effects.** [msa-gappilot-abowd-mixed-effects]{703} reports the fixed-effects estimator suffers limited-mobility bias, corrected by leave-one-out, while mixed-effects methods "do not suffer" it; the same paper's pointer to Bonhomme et al. says bias correction is important `{ambiguous: whether shrinkage under mixed effects trades one bias for another; the paper's own treatment of that was not read in full}`.

## Disconfirming analysis

- (a) Searched fetched sources for a player-plus-strategy model on game data: none found; the nearest game source models one scalar strength per chess player [702]. The soccer paper's own limitation is the near-singular design [701].
- (b) Searched for a crossover design applied to strategy switching: only the labour movers logic found; the labour literature in the paper is explicit that sparse mobility biases estimates [703].
- (c) LoL results are single-title and rank-bounded; the authors state they may not hold at top play [704]. Glickman's linear dependence on average strength is flagged as possibly too simple [702].
- (d) Searched for card-game or strategy-table applications: none; both applications use persistent individual or team identities [710][711]. The thesis is unreviewed.
- (e) Both proxies are acknowledged weak; no fetched source validates simulated matchup tables against human tournament tables.
- (f) The regional-drift method is defined on feature-space density, not component dependency, and was evaluated on non-game streams [706].
- (g) Importance weights can be unstable [707]; no game application.
- (h) No fetched text applies recurrence retrieval to games; survey notes evaluation depends on the base classifier [705].
- (i) Only simulation and financial evidence read; no out-of-time test on game data. Search-result snippets mentioning a "forecast combination puzzle" (equal weights hard to beat) were not read and are not asserted.
- (j) No fetched approach clusters strategies by outcome profile; the one clustering paper groups agents [714].
- (k) Debate unresolved by the fetched sources, and the rebuttal papers were read only as extracts.

## Open questions and evidence absences

- No fetched source estimates player and deck/strategy effects together on tournament data, or reports how many strategy-switchers are needed.
- No fetched source tests simulated matchup tables against observed human results.
- Nearest-neighbour and kernel local-analogue methods were not found in the sources read.
- Component-dependency invalidation and modular transfer after a rules change: no described approach found; only region-based and mechanism-based analogues.
- Online expert aggregation and conditional-exchangeability vocabulary: not read directly.
- Version-lineage methods for software, decks or texts: not found.
- The Massion thesis's later experimental chapters and the twins paper's experiments were not read in full.

## Vocabulary

adjusted plus-minus (RAPM), segment, person effect / firm effect (AKM), movers, connected group, limited-mobility bias, mixed effects, player-champion experience, strength-dependent order effect, matrix completion, singular value thresholding, low-rank hypothesis, AI proxy, regional (local) drift, recurrent drift, concept repository, covariate shift, importance weight, causal mechanism transfer, time-varying model weights, hierarchical changepoint prior, strategic view, twins game, homology, horizontal transmission, reticulation.

## Revisit if

- A source applying joint pilot-and-strategy effects, crossover designs, or simulation-versus-observed validation to tournament data is acquired.
- A described method for dependency-scoped invalidation after a rules patch is found.
- The two phylogenetics extracts are replaced by full texts.
- The Massion thesis or the twins paper's later sections change the reading of (d) or (j).
