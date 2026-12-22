---
provenance: agent-synthesis
updated: 2026-12-20
facet: pilot-and-selection
campaign: metagame-advice-comparison-t2
intent: calibrate-external
---

# Who was playing and which matches were observed: joint pilot-and-strategy effects, skill adjustment, and selective observation

Scope: outside approaches for separating a strategy's strength from the strength of the people who chose it, and for estimating head-to-head strength when the matches that reach the record are not a random draw. Described in their own terms; no ranking of approaches and no recommendation. Map identifiers P10, P7, P11 and P6 are used as lens labels only. Sources are cited by handle and number; informal and thesis-level sources are marked as such.

## Approaches in their own terms

### 1. Crossed person-and-unit effects with movers (P10, labour-economics form)

**Native description.** Outcome equals a person effect plus a unit effect plus controls. In the worker-and-firm wage model, log earnings are decomposed into additive worker and firm effects; Abowd and McKinney trace the same structure to animal-breeding analyses of cow and sire effects and call it an analysis of covariance with two high-dimensional effects [msa-gappilot-abowd-mixed-effects]{703}.

**What identifies it.** People observed at more than one unit ("movers") link unit effects to person effects [msa-gappilot-abowd-mixed-effects]{703}. Analysts keep the largest connected group; within it, limited-mobility bias arises from jobs connected to the rest by a single edge, which also makes the fixed-effects algorithms singular [msa-gappilot-abowd-mixed-effects]{703}.

**Failure and correction.**
- Plug-in fixed-effects estimates of covariances and correlations between the two effect sets are biased by estimation error; the bias terms are a decreasing function of the number of movers, and in simulation the bias in the covariance tends to zero as movers increase [mac2-pilot-andrews-limited-mobility]{2201}.
- In Italian records, the plug-in estimate attributes about 20% of wage variance to firm effects, a homoscedastic correction lowers that by roughly 18%, and the leave-out estimator gives about 13%. The worker-firm covariance changes from negative to a correlation of 0.21 to 0.28, and the older-versus-younger comparison of firm-effect variance reverses [mac2-pilot-kss-leaveout]{2200}.
- The leave-out authors report non-normal sampling distributions when mobility between blocks of firms is limited, and give a confidence interval valid uniformly in the weakly identified case [mac2-pilot-kss-leaveout]{2200}.
- Abowd and McKinney state that well-implemented mixed-effects methods do not suffer limited-mobility bias, and report that another group concluded the bias is severe for fixed-effects methods [msa-gappilot-abowd-mixed-effects]{703}. The two corrections have not been compared by a source I read (see Contradictions).

**Inputs and burden.** Stable person identifiers across units and periods, outcomes per person-unit spell, and enough movers; the real-data application used a publicly available file, which the authors note makes replication cheap [mac2-pilot-kss-leaveout]{2200}. Leave-out computation at scale used a random-projection approximation [mac2-pilot-kss-leaveout]{2200}.

**Evidence.** Demonstrated on labour data with simulation and real-data comparisons of estimators; there is no ground truth for the real-data decomposition in the passages read. No game, sport or betting application of the fixed-effects form with movers was found in this facet.

### 2. Regularised adjusted plus-minus (P10, team-sport form)

**Native description.** Each stretch of play is an observation; every contributing player is an indicator; the response is the score difference (soccer) or which side scored (hockey). Raw plus-minus is "a marginal effect" that averages over teammates and opponents [mac2-pilot-gramacy-hockey]{2202}; the adjusted form asks what each player contributes beyond the team and other players.

**What identifies it.** Players who appear with different teammates and opponents. The design is extremely sparse and imbalanced: in the hockey data the matrix has 18,154 goals and 1,497 columns, over 99% zeros, and only about 27 thousand of more than a million possible player pairs ever appear together [mac2-pilot-gramacy-hockey]{2202}. In soccer the information matrix is singular or near-singular because few substitutions occur and the same groupings (for example two centre backs) play together all season, so ordinary least squares fails [msa-gappilot-kharrat-soccer-pm]{701}.

**Shrinkage choices.** Ridge in the soccer work, with the penalty and a time-weighting parameter chosen by 10-fold cross-validation on out-of-sample Brier score [msa-gappilot-kharrat-soccer-pm]{701}. The hockey authors prefer an L1 (Laplace) prior so most effects are exactly zero, and report that cross-validation "works poorly" because training and validation sets share little overlap in non-zero covariates [mac2-pilot-gramacy-hockey]{2202}.

**Result worth noting.** "Most players do not stand out as measurably strong (positive or negative) contributors" [mac2-pilot-gramacy-hockey]{2202}: with heavy regularisation the separation of many small effects from noise is limited.

**Evidence.** Demonstrated in hockey and soccer; the passages read give no independent ground-truth check.

### 3. Player, champion and player-by-champion effects on match results (P10 on game data)

**Native description.** Chen and colleagues fit regularised logistic regressions of match outcome whose features are (a) one weight per player, (b) one weight per champion, (c) both, (d) both plus a weight for each player-champion pair; team skill is the sum over members. The player-champion form has N times M parameters [mac2-pilot-chen-moba-skill]{2203}.

**Data.** Public match records with player id, champion id and outcome. League of Legends: 231,212 ranked matches, 93,098 players, 129 champions. Dota 2: 195,538 matches, 117,874 players plus one "universal anonymous player" for profiles that are not public, 111 champions [mac2-pilot-chen-moba-skill]{2203}. From those counts, roughly 25 match appearances per League player on average (2.3 million player-slots over 93 thousand players) against about 12 million player-champion parameters {inferred: aggregate}.

**Results** (10-fold test accuracy, League | Dota 2) [mac2-pilot-chen-moba-skill]{2203}:

| Model | League of Legends | Dota 2 |
|---|---|---|
| player weights only | 56.75% | 52.62% |
| champion weights only | 55.62% | 59.16% |
| player + champion | 58.82% | 59.53% |
| player + champion + player-champion | 60.24% | 59.66% |
| majority class | 53.22% | 52.65% |

The authors read this as: in League all three components add information; in Dota 2 champion weights carry the signal and the player-champion term adds a non-significant 0.13 points [mac2-pilot-chen-moba-skill]{2203}. They name three possible reasons for the divergence — better matchmaking in Dota 2, different game design, and anonymity of many Dota 2 players — and show that marking the same share of League players anonymous lowers accuracy while the player terms still help [mac2-pilot-chen-moba-skill]{2203}.

**What it does and does not give.** It is a predictive comparison, not a decomposition of variance in effect-size units; accuracy differences are what is reported. Folds are random over matches, so the design does not test transfer to later events {inferred: reading of the validation design}.

**Evidence.** Demonstrated on two game datasets; no independent replication found. Applied to game data, not tournament data.

### 4. Skill stratification, reweighting and proxy adjustment (P7)

**Native forms found.**
- Report separately by skill audience: one developer framework defines audiences (average, skilled, elite, professional) with different thresholds and data limits per audience [msa-practice-riot-balance-framework]{106}.
- Hold the field fixed and vary the skill stratum: a community analysis compares Diamond 4-1 and top-1000 Legend win rates with the deck-popularity difference factored out; its author calls the premise (matchup change is entirely due to pilot skill) an assumption [msa-estimation-hs-skill-dr278]{212}. The follow-up reports a per-deck skill effect averaging about ±1.75 points, at most about +3.5 and -4.5, and skill about half of the combined skill-plus-meta effect (down from about 70% in the previous report) [mac2-pilot-hs-dr279]{2209}. Both are forum analyses; the second was read as a tool extract.
- Regress on a rating proxy: a chess article regresses White's score on rating gap, average rating, their product and the opening, after noting White tends to play 1.e4 when lower rated than Black [mac2-pilot-chessbase-best-by-test]{2208}. A piece-value study uses published ratings as the skill control and corrects for rating noise by simulation extrapolation, estimating noise of about 58 rating points [mac2-pilot-pav-chess-piece-values]{2214} (tool extract).
- Weight by the inverse probability of the choice given measured confounders: a bachelor-thesis application to Dota 2 team diversity uses public matchmaking rating as player skill and a hero-skill score [mac2-pilot-goedhart-dota-ipw]{2211}.
- Bound rather than adjust: a trading-card analysis states how large a uniform skill-bias correction would have to be (3.4 points across all matchups) to move one deck to 50% and judges larger values implausible from experience, a stated judgement rather than a measurement [mac1-obs-ramos-pokemon-provenance]{1012}.

**Documented weaknesses.**
- A proxy that imperfectly measures skill leaves residual confounding; a proxy affected by the strategy as well as by skill is a collider and conditioning on it induces bias; a proxy that itself affects the outcome causes overcontrol [mac2-pilot-elwert-winship]{2206}. A rating built from past results of the same strategy is exposed to the second problem {inferred: analogy to Figure 10 of the cited review}.
- Noise in the proxy attenuates the adjustment; the piece-value study treats this explicitly [mac2-pilot-pav-chess-piece-values]{2214}.
- The chess adjustment also found that the rating gap and the average rating interact (White's edge in rating-point terms rises with level from 38 at 2200+ to 46 at 2600+ after 1.e4), so a single linear skill term was not enough [mac2-pilot-chessbase-best-by-test]{2208}.
- Stratifying by skill band needs both strategies in each band; no source I read tests that overlap condition for card-game data {inferred: positivity requirement from the IPW setup in [mac2-pilot-goedhart-dota-ipw]{2211}}.

### 5. Pilot-dependent strategy effects (P11)

The strategy's effect is allowed to depend on the pilot. Examples read: experience with the chosen champion predicts League outcomes, with a player-champion experience feature more influential than champion or player experience alone in prior work the authors cite [msa-gappilot-do-lol-champion-experience]{704}; the chess order effect and tie probability depend on average strength [msa-gappilot-glickman-strength-ties]{702}; an online-chess hierarchical model with player-level slopes on recent results found "little evidence for experiential effects that are consistent across all players" in cohorts of 36 and 23 players with hundreds of thousands of games, and its simulation says individual effects are hard to detect without many games [mac2-pilot-chess-experiential]{2215} (tool extract). The player-by-champion term in [mac2-pilot-chen-moba-skill]{2203} is the nearest direct estimator on game data.

### 6. Partial identification and identified sets under incomplete comparison (P6)

**Native description.** Crippa and Fedchenko characterise which rankings are consistent with outcomes on a fixed tournament graph [mac2-pilot-crippa-partial-ident]{2204}:
- With a Bradley-Terry link, the ranking is point identified if and only if the graph is connected.
- With a nonparametric link (strong stochastic transitivity), point identification needs each object to meet every other or share a common opponent with it; otherwise the identified set is described by moment inequalities, and tests check whether a candidate ranking lies in it (one finite-sample valid but computationally intensive, one pointwise asymptotic).
- The graph and the number of games per pair may depend on latent merit, but "do not depend on the realized values" of outcomes. "Sequential elimination tournaments, such as playoff brackets in which later matchups depend on previous wins, are therefore not covered by the baseline assumption without an additional model for the selection of observed comparisons" [mac2-pilot-crippa-partial-ident]{2204}.
- Model scope: independent outcomes within a pair, one-dimensional merit, binary outcomes, no home advantage or strategic variation [mac2-pilot-crippa-partial-ident]{2204}.
- The earlier extract notes that exact p-values are intractable for larger tournaments and that small samples give low power and wide sets [msa-estimation-mnar-ranking]{211} (search-summary depth).

**Evidence.** Designed and demonstrated on one labour application (firm rankings from job transitions). No sport, game or betting application was found.

### 7. Selection bias, selection corrections and bounds when observation depends on results

**Native description.**
- *Collider framing.* Selecting on the outcome, on something the outcome affects, or conditioning on a variable caused by two factors opens a non-causal association; the authors state "there is, at present, no universal solution to estimating causal effects in the presence of endogenous selection" and point to Heckman-type and truncated-regression estimators [mac2-pilot-elwert-winship]{2206}.
- *Survivor selection measured with full data.* Mutual funds: annual survivorship bias rises from 0.07% for one-year samples to 1% for samples over 15 years, because survival depends on multiperiod performance; a two-step Heckman correction moved estimates toward the full-sample values in the multiple regression but not in the simple ones, with a selection term of the wrong sign in all but one simple regression [mac1-obs-carhart-survivorship]{1007}.
- *Worst-case bounds.* For unobserved units the bound width equals the outcome range times the unobserved share, and the authors conclude identification, not sampling variation, is the dominant problem unless the sample is small or response nearly complete [mac1-obs-horowitz-manski-bounds]{1002}.
- *Trimming bounds.* Lee bounds a treatment effect on selectively observed outcomes by trimming the treated outcome distribution by the share of units induced into the sample; it needs random assignment and a monotonicity assumption (treatment moves selection one way) but no exclusion restriction or bounded support [mac2-pilot-lee-trimming]{2207}.
- *Adaptive pairing.* Results-dependent schedules such as Swiss pairing extremise Bradley-Terry estimates (low-strength items biased down, high up) and inflate reliability measures; a bootstrap-based penalty reduces the bias in simulation [mac2-pilot-hamilton-swiss-bt]{2205}. In chess Swiss tournaments pairing depends on previous results, so weaker performance generally leads to weaker opponents [mac1-field-cseh-swiss-gambit]{1104}.

**Applied to tournament data.** An official event report gives conversion from Day 1 to Day 2 per archetype against the overall 49.2% advancement baseline without any skill or opponent adjustment [mac1-field-pto1-day2-conversion]{1106}. An informal Pokémon TCG analysis finds tracked top players win 75.1% on Day 1 and 63.09% on Day 2 at one event, and says the advantage shrinks from Day 1 to Day 2; it does not compare deck choice between top players and others [mac2-pilot-pokemon-top-players]{2210} (tool extract). I found no source that estimates matchup rates from advanced-only matches against all-round matches.

### 8. Identity resolution as a precondition

Every pilot adjustment needs the same person recognised across events. Linkage guidance defines false matches (different people merged) and missed matches (one person split), warns that even low error rates can bias results when errors are unevenly distributed, and describes checks: implausible-sequence flags, negative controls from populations known not to overlap, linked-versus-unlinked comparisons, and quantitative bias analysis [mac2-pilot-harron-linkage]{2213}. The League and Dota 2 comparison shows what collapsing unidentified players into one id does to the player terms [mac2-pilot-chen-moba-skill]{2203}.

## Identification requirements

| Approach | What must be true for the target to separate | If it is not true (per sources) |
|---|---|---|
| Crossed effects with movers | Stable ids; players seen under several units; a connected set that survives leaving one observation or edge out | Plug-in bias that shrinks with movers [mac2-pilot-andrews-limited-mobility]{2201}; weak identification and non-normality with bottlenecks [mac2-pilot-kss-leaveout]{2200} |
| Adjusted plus-minus | Players seen with varied co-participants | Singular or near-singular design; penalty then decides the allocation [msa-gappilot-kharrat-soccer-pm]{701}, [mac2-pilot-gramacy-hockey]{2202} |
| Player + unit + player-by-unit | Many appearances per player per unit, or a penalty to bridge them | Prediction gain can vanish (Dota 2 term +0.13) [mac2-pilot-chen-moba-skill]{2203} |
| Stratify / proxy / IPW | Proxy measured before the choice and without large error; overlap of strategies in each stratum; no unmeasured pilot traits | Collider and overcontrol bias; attenuation [mac2-pilot-elwert-winship]{2206}, [mac2-pilot-pav-chess-piece-values]{2214} |
| Identified-set ranking | Observation graph fixed before outcomes; connected or 2-path dense | Elimination-dependent data not covered [mac2-pilot-crippa-partial-ident]{2204} |
| Trimming or worst-case bounds | Lee: random assignment of the contrast plus monotone selection; worst-case: only a known outcome range | Lee's conditions do not describe self-chosen strategies {inferred: reading of [mac2-pilot-lee-trimming]{2207}}; bound width equals unobserved share times range [mac1-obs-horowitz-manski-bounds]{1002} |
| Selection model (Heckman-type) | A model of selection with a covariate that moves selection but not the outcome (not stated for Lee's method; contrasted there) | Correction can mis-sign in simple specifications [mac1-obs-carhart-survivorship]{1007} |

## Scenario traces

All traces use one-sentence mechanisms from the sources; the application to card-game tournament data is {inferred: analogy} unless a source applies it.

**A strategy played almost only by a few strong specialists.**
- *Crossed effects:* if those players have no other strategy, the specialists are not movers; the strategy and player effects share the same single edge in the connected set, the configuration Abowd and McKinney link to limited-mobility bias [msa-gappilot-abowd-mixed-effects]{703}. With a penalty the split between player and strategy is set by the prior, as in the hockey design where heavy shrinkage leaves most effects at zero [mac2-pilot-gramacy-hockey]{2202}.
- *Stratification:* a strong-pilot stratum with only this strategy cannot be compared within the stratum; a bound of the kind in [mac1-obs-ramos-pokemon-provenance]{1012} states how much pilot advantage would be needed to erase the gap, without identifying it.
- *Unadjusted:* the pair figure measures strategy-plus-specialist; no source gives a size for this in card-game data.

**A strategy whose results come only from top-eight matches.**
- Those matches are selected on both players' earlier results, so the observation rule depends on outcomes: outside the baseline of [mac2-pilot-crippa-partial-ident]{2204}, a conditioning-on-success structure in the sense of [mac2-pilot-elwert-winship]{2206}, and a multiperiod survival rule, for which funds showed bias growing with the length of the selection history [mac1-obs-carhart-survivorship]{1007}.
- Range restriction: both players are strong, so the strategy-versus-strategy rate is estimated on a skill-restricted stratum, the audience logic of [msa-practice-riot-balance-framework]{106}.
- What bounds would offer: worst-case width of range times the share of non-observed matches [mac1-obs-horowitz-manski-bounds]{1002}; narrow only if most matches are observed.

**A popular strategy played by players of all levels.**
- Best case for stratification and for crossed effects: many players, plausible overlap of skill bands. The remaining limits are per-band counts and the proxy problems in [mac2-pilot-elwert-winship]{2206}.
- Pilot-dependent effects (P11) become estimable only with within-strategy variation in the pilot feature, and only with many games per player [mac2-pilot-chess-experiential]{2215}.

**Player names that are unstable across sources.**
- Missed matches split one person into several ids: fewer apparent movers, so more limited-mobility bias {inferred: reasoning from [mac2-pilot-andrews-limited-mobility]{2201} and the definitions in [mac2-pilot-harron-linkage]{2213}}. False matches merge people: apparent movers appear where none exist {inferred}.
- Anonymous players pooled under one id are a candidate explanation for the null player effect in Dota 2; the authors argue against it by marking the same share of League players anonymous, where the player terms still helped but accuracy fell [mac2-pilot-chen-moba-skill]{2203}.
- Errors concentrated in a subgroup (for example common names, or one region's spelling) bias more than the overall rate suggests [mac2-pilot-harron-linkage]{2213}.

**Swiss-style rounds where pairings depend on records.** Records determine opponents, so later-round matches are between similar records [mac1-field-cseh-swiss-gambit]{1104}; with few matches per pair, Bradley-Terry-type estimates are extremised under such schedules in simulation [mac2-pilot-hamilton-swiss-bt]{2205}.

## Evidence by level

Levels: designed/advocated (D), documented (Doc), demonstrated (Dem), independently measured (IM). "Applied to" is the field of the application; a non-game application is not evidence on tournament data.

| Approach | D | Doc | Dem | IM | Applied to | Sources |
|---|---|---|---|---|---|---|
| Crossed person-unit effects, movers | yes | yes | yes (simulation; real data without ground truth) | corrections compared by different author groups, not against truth | wages; not games | [mac2-pilot-kss-leaveout]{2200}, [mac2-pilot-andrews-limited-mobility]{2201}, [msa-gappilot-abowd-mixed-effects]{703} |
| Adjusted plus-minus, regularised | yes | yes | yes | not found | hockey, soccer | [mac2-pilot-gramacy-hockey]{2202}, [msa-gappilot-kharrat-soccer-pm]{701} |
| Player + unit + player-unit logistic | yes | yes | yes (prediction) | not found | League, Dota 2 | [mac2-pilot-chen-moba-skill]{2203} |
| Skill strata / proxy regression | yes | informal | informal (forum, blog) | not found | Hearthstone, chess | [mac2-pilot-hs-dr279]{2209}, [msa-estimation-hs-skill-dr278]{212}, [mac2-pilot-chessbase-best-by-test]{2208}, [msa-practice-riot-balance-framework]{106} |
| IPW on measured skill | yes | thesis | thesis, 397 games | no | Dota 2 | [mac2-pilot-goedhart-dota-ipw]{2211} |
| Uniform skill-bias bound | stated | yes | judgement, no measurement | no | trading cards | [mac1-obs-ramos-pokemon-provenance]{1012} |
| Proxy-collider theory | yes | yes | no | no | sociology | [mac2-pilot-elwert-winship]{2206} |
| Identified-set ranking | yes | yes | one labour example | no | firms; not games | [mac2-pilot-crippa-partial-ident]{2204}, [msa-estimation-mnar-ranking]{211} |
| Worst-case / trimming bounds | yes | yes | NLSY; Job Corps randomised data | no | surveys, labour | [mac1-obs-horowitz-manski-bounds]{1002}, [mac2-pilot-lee-trimming]{2207} |
| Selection-model correction | yes | yes | yes, with full data | yes (checked against full sample) | mutual funds | [mac1-obs-carhart-survivorship]{1007} |
| Adaptive-pairing bias | yes | yes | simulation, one real comparison | no | essay judging; chess simulation | [mac2-pilot-hamilton-swiss-bt]{2205}, [mac1-field-cseh-swiss-gambit]{1104} |
| Pilot-dependent effects | yes | yes | prediction only | no | League, chess | [msa-gappilot-do-lol-champion-experience]{704}, [msa-gappilot-glickman-strength-ties]{702}, [mac2-pilot-chess-experiential]{2215} |
| Identity resolution checks | yes | guidance | yes (case studies) | no | health data | [mac2-pilot-harron-linkage]{2213} |

## Does the strategy's measured strength depend on who chooses it?

- Players adjust opening choice to the rating gap: White plays 1.e4 more often when lower rated than Black; adjusting overturned the raw preference for 1.d4 but left a practical difference of about 0.2 percent per game [mac2-pilot-chessbase-best-by-test]{2208}.
- Hero pick rates follow win rates weakly: correlations 0.26 to 0.38 with the highest (0.43) in the lowest bracket, falling with rank, in an undergraduate thesis [mac1-field-metsamaa-dota-pickrate]{1115}.
- A tournament-scale forum analysis estimates a skill effect averaging about ±1.75 points per deck between two rank groups but does not test individual choice [mac2-pilot-hs-dr279]{2209}.
- An instrumented check of public hero win rates in Dota 2 reported mixed signs and said the method was unreliable in so complex a setting; one hero's rate was reported heavily confounded (snippet-level) [mac2-pilot-vandermaas-dota-iv]{2212}.
- A results-based Smash tier list is described as sensitive to character popularity, with a single strong player able to lift a less popular character [msa-practice-ringer-smash-tiers]{108} (tool extract).
- Direct measurement of "strong players choose strategy X" at the level of individual players, for a card game, was not found.

## Magnitudes reported, with their incomparability

| Quantity | Value | Source |
|---|---|---|
| Skill effect per deck between two rank groups (Hearthstone) | mean about ±1.75 points; extremes +3.55, -4.64 | [mac2-pilot-hs-dr279]{2209} |
| Uniform skill bias needed to move one deck to 50% (trading card) | 3.4 points | [mac1-obs-ramos-pokemon-provenance]{1012} |
| Opening effect after rating adjustment (chess) | about 0.2 points per game | [mac2-pilot-chessbase-best-by-test]{2208} |
| Top-player Day 1 vs Day 2 win rate (Pokémon TCG, one event) | 75.1% vs 63.09% | [mac2-pilot-pokemon-top-players]{2210} |
| Prediction gain from adding player-champion term | League +1.42 points; Dota 2 +0.13 | [mac2-pilot-chen-moba-skill]{2203} |
| Firm-effect share of wage variance: plug-in vs leave-out | about 20% vs 13% | [mac2-pilot-kss-leaveout]{2200} |
| Corrected vs uncorrected effect of team diversity (Dota 2) | within 0.2 to 0.6 points for three of six metrics, 0.9 to 2.0 points for the other three | [mac2-pilot-goedhart-dota-ipw]{2211} |

They measure different things (contrasts between rank groups, effect sizes, prediction gain, variance share) and cannot be set against a typical difference between strategies without a common definition {inferred: incommensurable at the level of units}. The "about 80% luck" split in the Hearthstone post is a remainder, not a measurement [mac2-pilot-hs-dr279]{2209}.

## Disconfirming analysis

- *Claim: person and unit effects need movers.* Searched for cases without movers. Regularised estimators do produce player effects with very sparse overlap, but with the penalty allocating the effect [mac2-pilot-gramacy-hockey]{2202}, [msa-gappilot-kharrat-soccer-pm]{701}; and Abowd and McKinney say mixed effects avoid the bias [msa-gappilot-abowd-mixed-effects]{703}. So the statement is qualified: movers identify without a prior; without movers the prior decides.
- *Claim: adjusting for the player changes the strategy conclusion.* Both directions found: chess adjustment overturned the raw sign but left about 0.2 points [mac2-pilot-chessbase-best-by-test]{2208}; IPW corrections in Dota 2 were close to uncorrected in most metrics and different in some [mac2-pilot-goedhart-dota-ipw]{2211}; in Dota 2 the player-champion term added 0.13 points while in League adding player terms to a champion-only model added 3.2 points and the player-champion term a further 1.4 [mac2-pilot-chen-moba-skill]{2203}. No source tested this on card-game tournament pair rates.
- *Claim: a skill proxy is safe to condition on.* Disconfirming evidence is conceptual [mac2-pilot-elwert-winship]{2206}; the practical chess adjustment worked well enough to change a conclusion {inferred}, but with measurement error acknowledged [mac2-pilot-pav-chess-piece-values]{2214}.
- *Claim: top-finisher-only data bias head-to-head estimates.* I searched for a measured comparison of pair estimates from advanced-only versus all-round matches and found none. The available evidence is structural [mac2-pilot-crippa-partial-ident]{2204}, [mac2-pilot-elwert-winship]{2206}, analogical [mac1-obs-carhart-survivorship]{1007}, and descriptive within players [mac2-pilot-pokemon-top-players]{2210}. A conversion table is publicly reported without adjustment [mac1-field-pto1-day2-conversion]{1106}. The claim is therefore a mechanism, not a measured magnitude.
- *Claim: selection corrections work.* Mixed: the correction improved the multiple regressions but failed in simple ones [mac1-obs-carhart-survivorship]{1007}.
- Unfetched leads: a Lichess blog on opening statistics, said in search text to discuss rating selection, and a Dotabuff post, were not fetchable (HTTP 403) or not fetched; nothing is cited from them.

## Contradictions

- **Mixed effects versus fixed effects and limited mobility.** [msa-gappilot-abowd-mixed-effects]{703} states that well-implemented mixed-effects methods do not suffer limited-mobility bias. [mac2-pilot-kss-leaveout]{2200} and [mac2-pilot-andrews-limited-mobility]{2201} show plug-in fixed-effects bias and offer leave-out or analytic corrections, and report weak identification when mobility is limited; neither evaluates mixed-effects estimators. {contested: whether random effects remove the problem or move it into the variance-component assumptions}.
- **Does the pilot matter for strategy outcomes?** [mac2-pilot-chen-moba-skill]{2203}: in League, player and player-champion terms add accuracy; in Dota 2 they do not. {ambiguous: matchmaking or game design; the authors' anonymity check argues against anonymity alone}.
- **Adjustment effect.** [mac2-pilot-chessbase-best-by-test]{2208} reports adjustment overturned the raw conclusion; [mac2-pilot-goedhart-dota-ipw]{2211} reports adjusted and unadjusted estimates mostly close. Different games, outcomes, proxies and sample sizes: {incommensurable: settings}.
- **Skill share in one source across snapshots.** [mac2-pilot-hs-dr279]{2209} reports skill about half of skill-plus-meta now versus about 70% in the previous report; the author attributes part of the change to a fresher meta.
- **Size of tolerable skill bias.** [mac1-obs-ramos-pokemon-provenance]{1012} judges a uniform correction above 3.4 points implausible; [mac2-pilot-hs-dr279]{2209} reports per-deck skill effects up to 3.55 points in another card game {tension}.
- **Do selection corrections work?** [mac2-pilot-elwert-winship]{2206} says no universal solution exists; [mac1-obs-carhart-survivorship]{1007} finds the Heckman correction partly effective {qualifies}.

## Decision relevance (non-recommending)

**Decision A: independent per-pair estimates, a pooled structure, or no pair layer.** Relevance of this facet: pooled and joint structures can be affected by who plays what; independent cells are affected by it too.
- *Evidence by level.* Joint player-and-unit structures are demonstrated in labour and team-sport data [mac2-pilot-kss-leaveout]{2200}, [mac2-pilot-gramacy-hockey]{2202} and on League and Dota 2 match records with gains from adding player terms to a champion-only model of 0.4 points (Dota 2) to 3.2 points (League) [mac2-pilot-chen-moba-skill]{2203}. None was found on card-game pair tables. Sparse-overlap data push such designs toward heavy shrinkage [mac2-pilot-gramacy-hockey]{2202}.
- *What would have to hold for a joint structure to be warranted.* Stable ids on a large share of matches; a connected mover set that survives leaving one edge out; a measured player variance component not negligible next to strategy; held-out prediction on later events better than the strategy-only baseline by more than fold-to-fold noise.
- *What retaining independent cells without a player term would need.* A stated limit that each figure includes its pilot mix, plus a balance check showing pilot strength is similar across strategies in the same cell, or a bound of the kind in [mac1-obs-ramos-pokemon-provenance]{1012} saying how much pilot advantage would change a call.
- *Next evidence.* Decisive measurements 1 to 3 below.

**Decision B: whether a player adjustment or a selection bound belongs in the estimator.**
- *Evidence by level.* Player adjustment by proxy is demonstrated informally in games, with effects from about 0.2 to about 3.5 points depending on setting [mac2-pilot-chessbase-best-by-test]{2208}, [mac2-pilot-hs-dr279]{2209}; proxy theory warns of bias in either direction [mac2-pilot-elwert-winship]{2206}. Selection bounds are designed in econometrics [mac1-obs-horowitz-manski-bounds]{1002}, [mac2-pilot-crippa-partial-ident]{2204}, but elimination-style selection is outside the identified-set framework without an extra model [mac2-pilot-crippa-partial-ident]{2204}. No measurement of the selection effect in tournament pair rates exists in what I read.
- *What would have to hold for adoption.* For adjustment: ids, positivity across skill bands, and a pre-choice proxy with known reliability. For a bound: the non-observed share of matches small enough that the width informs a decision [mac1-obs-horowitz-manski-bounds]{1002}.
- *What retaining an unadjusted estimator would need.* Disclosure that observation rules depend on results, and evidence (measurement 3) that estimates from all-round and from advanced-only matches agree within sampling noise, or a width statement.
- *Next evidence.* Measurements 1 to 5.

## Decisive measurements a data owner could run on its own records

Each describes design, fairness and data needs. None predicts the outcome.

1. **Mover census.** Count the players with matches under two or more strategies, and with two or more events; build the player-strategy bipartite graph; report the largest connected set's share of matches, and the share of observations that remain after leave-one-out and leave-two-out trimming as in [mac2-pilot-kss-leaveout]{2200}; report shares of matches whose player is anonymous or ambiguous. Fair if the alias handling is fixed in advance and the census is repeated under conservative and liberal merging. Needs no new data.
2. **Variance components and held-out comparison.** Fit nested models on the same matches: strategy only; strategy plus player; strategy plus player plus pair cell; compare held-out log loss or Brier score on later events, folds by event, using the design of [mac2-pilot-chen-moba-skill]{2203} with the regularisation strength chosen by cross-validation, and its caution that cross-validation can work poorly in sparse designs [mac2-pilot-gramacy-hockey]{2202}. Fair if the same folds, the same shrinkage tuning budget and the same window are used for all models. The required number of matches is set by the fold-to-fold standard deviation relative to the accuracy gap, which the data owner can read from repeated refits.
3. **Selection check.** For events where all rounds are recorded, compute pair estimates from all rounds and from advanced-only (or later-round-only) matches, with intervals by event bootstrap; compare. Because advanced players differ, also compute the within-player contrast between early and later rounds as in [mac2-pilot-pokemon-top-players]{2210}. If no all-round events exist, the output is the worst-case width [mac1-obs-horowitz-manski-bounds]{1002}.
4. **Proxy audit.** Build the skill proxy only from matches before the observation being adjusted; check its balance across strategies before the choice, its reliability (split-half or repeated measurement), and the overlap of the proxy distribution across strategies; compare the adjusted and unadjusted pair figures by pair, as in [mac2-pilot-chessbase-best-by-test]{2208}. Fair if the proxy excludes the strategy-linked results (collider concern in [mac2-pilot-elwert-winship]{2206}).
5. **Alias audit.** Audit a random sample of name matches by hand; run implausible-sequence checks and negative controls as in [mac2-pilot-harron-linkage]{2213}; repeat measurements 1 and 2 under alternative matching thresholds.

## Vocabulary differences

| This facet | Term elsewhere | Source |
|---|---|---|
| movers | switchers, players seen under several strategies | [msa-gappilot-abowd-mixed-effects]{703}, [mac2-pilot-andrews-limited-mobility]{2201} |
| connected set / leave-out set | observed comparison graph | [msa-gappilot-abowd-mixed-effects]{703}, [mac2-pilot-kss-leaveout]{2200}, [mac2-pilot-crippa-partial-ident]{2204} |
| limited-mobility bias | plug-in bias, estimation-error bias | [mac2-pilot-andrews-limited-mobility]{2201} |
| adjusted plus-minus | player impact, conditional player effect | [mac2-pilot-gramacy-hockey]{2202}, [msa-gappilot-kharrat-soccer-pm]{701} |
| player-champion skill | player-hero experience, mastery | [mac2-pilot-chen-moba-skill]{2203}, [msa-gappilot-do-lol-champion-experience]{704} |
| skill audience / stratum | rank bracket, rating band | [msa-practice-riot-balance-framework]{106}, [msa-estimation-hs-skill-dr278]{212} |
| collider, endogenous selection | survivorship, truncation, selection on the dependent variable | [mac2-pilot-elwert-winship]{2206}, [mac1-obs-carhart-survivorship]{1007} |
| identified set | partial identification, bounds | [mac2-pilot-crippa-partial-ident]{2204}, [mac1-obs-horowitz-manski-bounds]{1002} |
| adaptive scheduling | Swiss pairing | [mac2-pilot-hamilton-swiss-bt]{2205}, [mac1-field-cseh-swiss-gambit]{1104} |
| conversion | advancement rate from one day to the next | [mac1-field-pto1-day2-conversion]{1106}, [mac2-pilot-pokemon-top-players]{2210} |
| linkage error: false and missed matches | merged or split identities | [mac2-pilot-harron-linkage]{2213} |

## New categories (not seen in the map sections I read)

- **Identity resolution as a precondition** for any pilot adjustment, with its own error taxonomy and audit methods [mac2-pilot-harron-linkage]{2213}.
- **Measurement-error-corrected skill control** (simulation extrapolation, regression calibration) as a refinement of skill stratification [mac2-pilot-pav-chess-piece-values]{2214}.
- **Within-player contrasts across rounds or days** to read the selection effect of advancement [mac2-pilot-pokemon-top-players]{2210}.
- **Trimming bounds for selectively observed outcomes** [mac2-pilot-lee-trimming]{2207}, near worst-case bounds.
- **Adaptive-pairing bias in Bradley-Terry estimation** [mac2-pilot-hamilton-swiss-bt]{2205}.
- **Scope note on P6.** The partial-identification paper allows the graph to depend on latent merit but excludes dependence on realised outcomes [mac2-pilot-crippa-partial-ident]{2204}; a P6 description phrased as "pairing is not random" should carry that boundary.

## Questions list

1. How many players in the records appear under two or more strategies, and is the connected set large enough to survive a leave-one-out trim?
2. What share of matches has an unambiguous player identity, and does the error rate differ by region, source or name frequency?
3. Do players change strategy after poor results? No source I read treated the choice to move as related to outcomes.
4. What is the player variance component relative to the strategy variance component when estimated on held-out events?
5. For which pairs does a player adjustment change the sign or crossing of the 50% line, and how many matches does each such pair have?
6. Do matches in later rounds or top cuts give pair rates that differ from all-round matches in the same events?
7. Can a pre-choice skill proxy be built from the records, and what is its reliability?
8. Would a bound (worst-case, or a stated uniform bias such as in [mac1-obs-ramos-pokemon-provenance]{1012}) change any call?
9. Is the Dota 2 versus League divergence [mac2-pilot-chen-moba-skill]{2203} about game design, matchmaking or anonymity, and which analogue is closer to a card game?
10. Do mixed-effects and leave-out corrections give the same answers on the same data?
11. Is a model of selection into later rounds available that includes covariates moving selection but not the outcome?
12. Does the pilot-by-strategy interaction (P11) exceed noise at the sample sizes available per player?

## Revisit if

- A source applies a joint player-and-deck model, or a selection model, to card-game tournament pair data, with any independent measurement.
- A measured comparison of advanced-only against all-round pair estimates is found or run.
- The player-identity measurement shows few movers or heavy alias error, which would narrow the practical options.
- The partial-identification paper or follow-ups cover outcome-dependent bracket or Swiss observation.
- A direct measurement shows strong players choosing particular strategies at the individual level.
