---
provenance: agent-synthesis
updated: 2026-12-20
facet: decision-level-validation
campaign: metagame-advice-comparison-t1
intent: calibrate-external
---

# Decision-level validation of strategy advice: how outside practice scores the action, the ranking and the withheld call

Scope: how outside fields evaluate the advice itself (the action a rule would take, the ordering it implies, the calls it withholds), set against scoring the probabilities behind it. Eleven sources were read at full or section-level text (depth recorded in each attestation). No approach is ranked and nothing here says what a project should do. Claims that combine sources are marked `{inferred: ...}`; the fetched sources contain no application of off-policy evaluation or risk-coverage reporting to tournament deck data (a gap in what was found, not evidence of absence).

## Approaches in their own terms

### 1. Decision-value scoring by betting return (V5, sports-betting form)

*Native description.* Instead of scoring probabilities, run the rule's decisions through a payoff model and compare the returns of rules that differ only in how the underlying model was selected. Walsh and Joshi hold the strategy fixed (bet every game where model probability exceeds the bookmaker-implied probability) and vary only whether the SVM was selected by lowest classwise calibration error or highest accuracy; stakes are fixed $100 or eighth-Kelly [mac1-dval-walsh-betting]{1401}.

*Inputs and assumptions.* Published closing odds as the payoff reference; an outcome observed for every game, so the unchosen options (games not bet) are not needed to score the chosen ones; a payoff rule fixed in advance [mac1-dval-walsh-betting]{1401}.

*Operating burden.* Needs odds history aligned with forecasts; the authors needed a two-branch pipeline with feature selection and hyperparameter optimisation on each branch [mac1-dval-walsh-betting]{1401}.

*Failure and correction.* The authors name the single season as the most obvious critique and call their 80%-non-empty-bin constraint arbitrary [mac1-dval-walsh-betting]{1401}. The calibration-selected system's lead arose in the first half-season; in the second half the two systems placed almost identical bets [mac1-dval-walsh-betting]{1401}. Under Kelly staking the same identical bets produced very different bankroll paths, because stake size depends on bankroll and probability {inferred: path dependence of the payoff rule adds noise unrelated to model quality}.

*Evidence.* Demonstrated on one NBA season, one model pair: ROI +32.45% and +36.93% (calibration-selected) against +5.56% and -75.9% (accuracy-selected), while the accuracy-selected model was marginally the more accurate (64.62% vs 64.27%) [mac1-dval-walsh-betting]{1401}. No independent measurement was fetched. A search-result snippet describing a different paper on betting returns versus accuracy was not readable at source and is not used (see Acquisition candidates).

### 2. Off-policy evaluation from logged choices (V5, bandit form)

*Native description.* When only the chosen action's reward is observed, three estimators exist: a reward model (direct method), reweighting by the logging probabilities (inverse propensity score), and a doubly robust combination that is accurate if either model is [mac1-dval-dudik-dr]{1402}.

*Inputs and assumptions.* A logging policy whose action probabilities are known or well estimated; support for the evaluated policy's actions in the logs. In the benchmarks, logging was uniformly random with known probability 1/k [mac1-dval-dudik-dr]{1402}.

*Failure and correction.* IPS variance grows as the logged probability of the evaluated action shrinks; DR keeps the correction but uses the reward model as baseline [mac1-dval-dudik-dr]{1402}. Direct-method bias was 0.063-0.281 on nine datasets against at most 0.007 for IPS and DR; RMSE for the 214-example dataset was IPS 0.194, DR 0.142 [mac1-dval-dudik-dr]{1402}, so small-sample variance remains material even for DR.

*Evidence.* Demonstrated on classification-turned-bandit benchmarks and a web-portal estimation task; no game, tournament or betting data in the source.

### 3. Bounds on policy value under unobserved confounding (V11)

*Native description.* When past choices were not random and the unobserved drivers of choice cannot be ruled out, policy value is not point-identified; report the worst case over a set of propensity weights limited by an odds-ratio bound Gamma [mac1-dval-kz18-robust]{1403}.

*Inputs.* Nominal propensities, a baseline policy, and a Gamma chosen by the analyst; Gamma may be calibrated by asking whether an omitted variable could shift selection as much as an observed one does [mac1-dval-kz18-robust]{1403}.

*Failure and correction.* The bound is conservative by design: when treatment is almost uniformly good the method treats less and does worse than unconfounded learners; when treatment is almost uniformly bad it reverts to the baseline [mac1-dval-kz18-robust]{1403}. Width depends on Gamma, which the data cannot supply.

*Evidence.* Demonstrated with simulations (n=200, 50 replications) and a semi-synthetic case where policies learned from a confounded observational study (n=48,458) were scored on a randomised trial (n=13,594) [mac1-dval-kz18-robust]{1403}. The source reports the confounded-assumption learners causing harm in that case; no numeric interval widths were read for a small-sample setting.

### 4. Safe-change gating from a high-confidence lower bound

*Native description.* Return a changed policy only if an importance-sampling lower bound on its performance exceeds the baseline's with confidence 1-delta; otherwise keep the baseline [mac1-dval-hcpe-safe]{1409}.

*Burden and failure.* The authors state these guarantees need more data; concentration-inequality bounds are conservative, t-test bounds can be conservative with heavy-tailed weights, and BCa bootstrap bounds can miss the stated error rate [mac1-dval-hcpe-safe]{1409}. In Mountain Car the concentration version needed about 900 trajectories to change the policy, 400 with k-fold, and BCa as few as 50 [mac1-dval-hcpe-safe]{1409}. This is the only fetched source in which "withhold the change" is a formal output of the evaluation.

### 5. Forward validation of orderings (V10)

*Tournament rank probability score.* A prediction is a team-by-rank probability matrix fixed before the event; the score compares cumulative predicted and observed rank distributions, accepts rank classes (5th-8th), rewards near misses, and can weight top ranks [mac1-dval-trps]{1404}. Properties with few items: for 8-team knockouts with sigma=1, true-strength TRPS 0.129 ± 0.048 against flat 0.18, true-strength beat flat in 85% of simulated events; at 32 teams 96% [mac1-dval-trps]{1404}. Confident, wrong predictions score worse than flat [mac1-dval-trps]{1404}. The authors say TRPS is meant to compare predictions on one tournament, not one prediction across tournaments [mac1-dval-trps]{1404}. Evidence: simulation plus one World Cup with five predictions; the log-loss and TRPS orders of the two best predictions differed, the authors attributing this to high probability on favourites who did poorly [mac1-dval-trps]{1404}.

*Rank-metric comparison on a game.* Six metrics (accuracy, MAE, Kendall's tau, MRR, AP, NDCG) were compared for Elo, Glicko and TrueSkill against a previous-rank baseline on 25,000+ PUBG matches [mac1-dval-battleroyale-rank]{1405}. Tau went negative early because new players with default ratings produced ties broken at random; in the "best players" set-up accuracy, MAE and tau could not separate the systems from the baseline; NDCG separated them, though it too ranked TrueSkill below the baseline for frequent players [mac1-dval-battleroyale-rank]{1405}. Conclusions rest on trend lines without intervals {inferred: no uncertainty statement accompanies the metric differences}.

*Ties and weighting.* Unweighted tau treats all rank positions alike and standard weighted variants assume no ties; a tie-aware weighted tau exists [mac1-dval-vigna-weighted-tau]{1411}. Exponentially decaying weights are described as reasonable for very short lists [mac1-dval-vigna-weighted-tau]{1411}. Only the framing sections were read; behaviour with few items was not examined in the source.

### 6. Risk-coverage evaluation when advice may be withheld (V12)

*Native description.* Selective risk (error among accepted calls) at a working point; area under the selective-risk curve (AURC) for multi-threshold comparison; the generalised risk, which counts rejected cases as non-failures, and its area (AUGRC), interpretable as average risk of silent failure [mac1-dval-augrc-full]{1406}.

*Failure.* The authors show AURC can improve when accuracy and ranking quality both worsen (toy: accuracy 0.8 vs 0.9, AURC 169 vs 205), because a few high-confidence failures dominate; on CIFAR-10 those failures were ambiguous or mislabelled images [mac1-dval-augrc-full]{1406}. Proper scores (NLL, Brier) are said to blend calibration with ranking quality [mac1-dval-augrc-full]{1406}. Rankings of 13 confidence functions changed in the top three on 5 of 6 datasets; stability was checked with 500 bootstrap resamples of the test set [mac1-dval-augrc-full]{1406}. For specific applications the authors suggest a partial area [mac1-dval-augrc-full]{1406}. Evidence: image and medical classification only; calibration-versus-ranking is left to future work [mac1-dval-augrc-full]{1406}.

### 7. Probability-level scoring versus decision quality

Three sources bear on this. (a) Walsh and Joshi: selecting by calibration rather than accuracy gave higher simulated returns in one season [mac1-dval-walsh-betting]{1401}. (b) Hu and Wu: a calibration error of 0.2 caused zero payoff loss for a threshold decision, because recalibration left the action unchanged; their decision-weighted calibration measure bounds loss over all payoff-bounded tasks [mac1-dval-huwu-cdl]{1408}. (c) Choe and Ramdas compare forecasters by proper-score differences with anytime-valid intervals: over 25,165 baseball games the Brier difference between closing odds and a model forecast was (-0.00265, -0.00062), so resolving a difference of that size took ten seasons of games [mac1-dval-choe-sequential]{1407}. The authors state such results are descriptive of past performance, not predictive [mac1-dval-choe-sequential]{1407}.

### 8. Within-sample resampling (V9, baseline)

Ramos and Soria draw each cell of a 14-deck matchup matrix from its Wilson interval 10,000 times and recompute the equilibrium: the exact support set recurred in 2.1% of draws, three core decks in 96.5-98.3%, and the headline deck received zero weight in 77.9% [mac1-dval-pokemon-nash]{1410}. Intervals were not propagated through the optimisation; the paper's own predictive check was three directional predictions, two confirmed one day later, with the miss attributed to a counter-deck's rise [mac1-dval-pokemon-nash]{1410}. It notes self-selection in result reporting and online-versus-in-person effects as unmodelled biases [mac1-dval-pokemon-nash]{1410}. What resampling shows: sensitivity to cell sampling error, given the matrix. What it cannot show (by construction, as the source frames it): bias in who reports, or later results.

## Scenario traces

Source numbers are used where they exist; where a trace applies a method to the project's setting, it is marked `{inferred}` and uses no project data.

**Six past decision dates with later results.** TRPS scores each date's pre-event ordering against that event's finish classes. With 8-team knockouts the single-event SD of 0.048 against a true-versus-flat gap of about 0.05 gives 85% separation for a perfect-knowledge predictor [mac1-dval-trps]{1404}; averaging six independent events would shrink the SD by roughly the square root of six {inferred: independence across events assumed; not shown in source}. The source's own application used a single event and called differences between its two best predictions negligible [mac1-dval-trps]{1404}. Betting-return scoring over six dates would lean on a handful of payoffs; Walsh's lead emerged within half a season of about a thousand games and disappeared when bets coincided [mac1-dval-walsh-betting]{1401}. The paired-forecaster interval work needed 25,165 games to resolve a 0.002 Brier difference [mac1-dval-choe-sequential]{1407}. The sources give no sample size for comparing decision rules on six events {inferred: gap}.

**Advice that named a leader who later underperformed.** In the 2018 World Cup, the bookmaker-odds model put high probability on Germany, Brazil and Spain, which fared poorly; TRPS still ranked it first, log loss ranked it second [mac1-dval-trps]{1404}. {confidence: the source record carries only that log loss "swaps the order of the two best predictions"; the detail about the favourites is not recorded there} A Nash-support call from a single window had a leading-fitness deck trend down within a day because a counter-deck rose [mac1-dval-pokemon-nash]{1410}. These show that a missed leader can be scored kindly or harshly depending on the rule, and that one-step calls omit second-order shifts.

**Only the chosen option's later results are well observed.** This is the contextual-bandit situation: reward seen only for the action taken [mac1-dval-dudik-dr]{1402}. If the advised option was played by others at the later event, its results are observed but players choosing it are self-selected {inferred}; unadvised options are observed in proportion to how often others played them {inferred}. DR needs the logging probabilities, which here would be field shares and are themselves estimated {inferred}; Gamma-bounds replace knowledge of those propensities with an assumed limit [mac1-dval-kz18-robust]{1403}.

**A rule that sometimes withholds advice.** Selective risk at a fixed coverage answers "how often wrong when it speaks"; generalised risk counts withheld cases as non-failures [mac1-dval-augrc-full]{1406}. Safe-change gating keeps the baseline unless a lower bound clears it [mac1-dval-hcpe-safe]{1409}. Kallus-Zhou's robust rule defaults to the baseline where evidence is thin [mac1-dval-kz18-robust]{1403}. The sources report no case from tournament data.

**Thin data and new entrants.** In PUBG, newcomers with default ratings made many tied predictions and distorted tau and accuracy early in the sequence [mac1-dval-battleroyale-rank]{1405}; the same issue (ties among unobserved items) is the stated motivation for tie-aware weighted tau [mac1-dval-vigna-weighted-tau]{1411}.

## Evidence by level

Levels: D designed/advocated; Doc documented (procedure and properties stated, worked); Dem demonstrated on data by the authors; Ind independently measured by others (none fetched in this facet).

| Approach | D | Doc | Dem | Ind | Tournament/game/sport/betting data |
|---|---|---|---|---|---|
| Betting-return decision scoring [mac1-dval-walsh-betting]{1401} | yes | yes | one NBA season, one model pair | not found | yes (sport, betting) |
| IPS/DR off-policy evaluation [mac1-dval-dudik-dr]{1402} | yes | yes | UCI benchmarks, uniform logging | not found | no |
| Confounding-robust bounds [mac1-dval-kz18-robust]{1403} | yes | yes | simulation; semi-synthetic against a randomised trial | not found | no |
| High-confidence gating [mac1-dval-hcpe-safe]{1409} | yes | yes | simulated tasks, one marketing dataset | not found | no |
| TRPS [mac1-dval-trps]{1404} | yes | yes | simulation; one World Cup | not found | yes (sport) |
| Rank-metric comparison [mac1-dval-battleroyale-rank]{1405} | yes | yes | 25k PUBG matches, no intervals | not found | yes (game) |
| Tie-aware weighted tau [mac1-dval-vigna-weighted-tau]{1411} | yes | partly read | not read | not found | no (graph scores) |
| Risk-coverage AUGRC [mac1-dval-augrc-full]{1406} | yes | yes | 6 image/medical benchmarks, bootstrap | not found | no |
| Sequential forecaster comparison [mac1-dval-choe-sequential]{1407} | yes | yes | 25k MLB games, weather | not found | yes (sport) |
| Decision-weighted calibration [mac1-dval-huwu-cdl]{1408} | yes | partly read | none (theory, examples) | not found | no |
| Cell-resampling stability [mac1-dval-pokemon-nash]{1410} | yes | yes | one TCG window; 3-prediction check | not found | yes (card game) |

A missing documentation of independent measurement is "unknown", not "absent".

## Decisive experiments

The sources cannot settle what a protocol with few events can conclude about a decision rule {inferred}. The measurement a data owner could run, without predicting its result:

1. **Paired replay of rules at past dates.** For each of N past event dates, reconstruct the field available at that date (vintage), have each candidate rule (and a named baseline) pick one option, and score the realised results of players who played the picked option at that event. Per-date paired differences between rules form the sample. Report the anytime-valid interval on the mean paired difference [mac1-dval-choe-sequential]{1407} and the number of dates until the interval excludes zero. Favours decision-level scoring if rules that tie on probability scores separate here; favours probability scoring alone if separations appear only at date counts the data cannot reach.
2. **Agreement test between the two scoring levels.** Across a grid of method configurations, rank them by rolling-origin probability score and by experiment 1's decision score. Concordant orderings (using a tie-aware, top-weighted rank measure [mac1-dval-vigna-weighted-tau]{1411}) would mean the decision level adds little at that sample; discordant configurations are the cases to examine (compare the log-loss/TRPS swap in [mac1-dval-trps]{1404}).
3. **Synthetic ground truth with chosen-only feedback.** Generate fields and matchup tables with known best options, apply rules, observe results only for played options with players self-selecting, and measure how often each evaluator (probability scoring, IPS/DR, Gamma-bounds) picks the truly better rule as the number of dates grows. This yields the sample needed per evaluator directly, which none of the fetched sources provides.
4. **Gamma calibration.** Measure how much an omitted observed covariate (for example event size) shifts which option players choose, to bracket the Gamma that [mac1-dval-kz18-robust]{1403} says may be calibrated against observed variables.
5. **Withholding audit.** Run the rule at several abstention thresholds on past dates and report generalised risk alongside selective risk [mac1-dval-augrc-full]{1406}; check whether withheld dates cluster in thin pairings.

## Decision relevance

(Non-recommending; for the decision on what the sealed protocol must score and what may be called validated.)

*Evidence by level.* Decision-level evaluation with chosen-only feedback is documented and demonstrated outside the domain [mac1-dval-dudik-dr]{1402}[mac1-dval-kz18-robust]{1403}; in sport and betting, one fetched demonstration scored decisions by return on one season [mac1-dval-walsh-betting]{1401}. Ranking-level evaluation has an event-level score for partial tournament rankings with simulated resolution properties [mac1-dval-trps]{1404} and a game-rating comparison without uncertainty statements [mac1-dval-battleroyale-rank]{1405}. Risk-coverage reporting is demonstrated on classification only [mac1-dval-augrc-full]{1406}. Probability-score comparison with anytime-valid intervals is demonstrated on 25k baseball games [mac1-dval-choe-sequential]{1407}. No independently measured comparison of decision-level versus probability-level validation on tournament data was found.

*What would have to hold for adding decision-level or ranking-level evaluation to be warranted.* (a) The reward of the advised option at later events is observable for enough dates to separate rules; the sources give resolution examples of tens of thousands of games for small differences [mac1-dval-choe-sequential]{1407} and up to hundreds of trajectories for gated change [mac1-dval-hcpe-safe]{1409}, so the number of dates available is the binding quantity {inferred}. (b) Either choice propensities can be estimated with support [mac1-dval-dudik-dr]{1402} or a defensible Gamma exists [mac1-dval-kz18-robust]{1403}; without these, decision value on past logs is not identified. (c) The decision score disagrees with the probability score on cases that matter (experiment 2); calibration error and decision loss were shown to diverge in both directions in theory [mac1-dval-huwu-cdl]{1408} and in one betting season [mac1-dval-walsh-betting]{1401}. (d) For ranking-level evaluation, rank classes and ties are handled explicitly [mac1-dval-trps]{1404}[mac1-dval-vigna-weighted-tau]{1411}.

*What retaining probability scoring at rolling origins alone would need to hold.* The probability score must order methods the way decision value would for the choices at stake (not shown in any fetched tournament source); enough origins to separate methods, since small score differences took very long streams in the one worked sports case [mac1-dval-choe-sequential]{1407}; and any claim of "validated" restricted to what is scored, since the sources distinguish descriptive from predictive performance [mac1-dval-choe-sequential]{1407} and report that a calibration measure can overstate or understate decision consequences [mac1-dval-huwu-cdl]{1408}.

*Next evidence that would settle it.* Experiments 1-3 above, in particular the number of past dates at which paired decision differences resolve, and the agreement between the two scoring levels across configurations.

## Disconfirming analysis

- *Decision-level evaluation too noisy; probability scoring sufficed.* Supporting: Walsh's lead came from half a season and vanished when bets coincided, single season [mac1-dval-walsh-betting]{1401}; the paired-forecaster interval needed 25,165 games [mac1-dval-choe-sequential]{1407}; TRPS authors restrict it to one-tournament comparisons [mac1-dval-trps]{1404}; DR RMSE at small n stays high [mac1-dval-dudik-dr]{1402}. Against: in the same betting study the accuracy-selected and calibration-selected models differed by under half a point of accuracy but by tens of ROI points [mac1-dval-walsh-betting]{1401} (one season, one pair).
- *Probability scoring approved a method whose decisions were poor.* No fetched source shows a proper score approving a poorly deciding method with decision outcomes measured. Nearest: the accuracy criterion (not a proper score) selected the model that lost under Kelly [mac1-dval-walsh-betting]{1401}; Brier/NLL said to blend calibration and ranking in selective classification [mac1-dval-augrc-full]{1406}; theoretical separation between calibration error and decision loss [mac1-dval-huwu-cdl]{1408}. This asymmetry (calibration beating accuracy is supportive of probability scoring, not a counterexample) means the question is open.
- *Ranking metrics.* Metrics disagreed with each other and with baselines in the PUBG study [mac1-dval-battleroyale-rank]{1405}; no source checks whether better rank scores yield better single choices.
- *Resampling stability.* Strong core stability coexisted with a fragile exact support and one directional miss [mac1-dval-pokemon-nash]{1410}.

## Contradictions

- `tension` between [mac1-dval-walsh-betting]{1401} (calibration-based selection yielded higher return than accuracy-based selection; calibration treated as decision-relevant) and [mac1-dval-huwu-cdl]{1408} (calibration error can be positive with zero payoff loss; ECE overestimates decision loss). Both stand: the first compares selection criteria in one season; the second is a theoretical separation for threshold decisions. They are not stated in a shared frame {incommensurable: criterion comparison vs loss bound}.
- `qualifies` between [mac1-dval-trps]{1404} (TRPS preferred for full-ordering predictions; log loss swapped the top two) and [mac1-dval-choe-sequential]{1407} (log-type scores handled through a normalised difference; no preference stated); no source adjudicates which order better predicts decisions.
- `qualifies` between [mac1-dval-battleroyale-rank]{1405} (NDCG judged best of six) and [mac1-dval-vigna-weighted-tau]{1411} (weighted tau with ties as the remedy for unweighted tau); the sources use different data and no common comparison exists.

## Vocabulary differences

- Off-policy "logging/behaviour policy" [mac1-dval-dudik-dr]{1402}[mac1-dval-hcpe-safe]{1409} ~ what players collectively chose {inferred}; "propensity" ~ share of players choosing an option {inferred}.
- "Treatment effect/regret against a baseline" [mac1-dval-kz18-robust]{1403} ~ advice versus a named alternative rule.
- "Calibration" as classwise ECE [mac1-dval-walsh-betting]{1401} versus "calibration error for decision making" [mac1-dval-huwu-cdl]{1408}; "risk" in selective classification is error rate, not variance [mac1-dval-augrc-full]{1406}.
- "Coverage" = fraction of calls made; "silent failure" = wrong and not withheld [mac1-dval-augrc-full]{1406}.
- "Partial ranking" / rank classes [mac1-dval-trps]{1404}; "ties" in scores [mac1-dval-vigna-weighted-tau]{1411}.
- "Safe" = bounded probability of falling below a baseline [mac1-dval-hcpe-safe]{1409}; "anytime-valid" = valid under continuous monitoring [mac1-dval-choe-sequential]{1407}.

## New categories

- **Gate-by-lower-bound policy change** [mac1-dval-hcpe-safe]{1409}: the evaluation output is "keep the baseline", distinct from risk-coverage thresholds on confidence.
- **Decision-weighted calibration** [mac1-dval-huwu-cdl]{1408}: a calibration measure defined by decision payoff.
- Possible map overlaps: anytime-valid forecaster comparison [mac1-dval-choe-sequential]{1407} sits near the map's repeated-looks entry; flag for the orchestrator to confirm.

## Questions list

1. How many past event dates are available with a reconstructible field, and how many are needed for a paired decision difference to resolve (experiment 1/3)?
2. Can the choice propensity of a deck be estimated from public results with support for rarely played options?
3. What Gamma bracket does an observed covariate (event size, region) imply?
4. Do configurations ordered by rolling-origin probability score keep their order under decision scoring?
5. Should withheld dates count as failures, successes or neither in a coverage-based summary (selective vs generalised risk)?
6. How should ties among unobserved or unplayed options enter rank-level comparison?
7. Does the independent literature on betting return versus accuracy agree with the single season fetched here (not read; see candidates)?
8. What does a resampling check cover when reporting is selective (the source lists the bias but does not model it) [mac1-dval-pokemon-nash]{1410}?

## Revisit if

- An independent comparison of decision-level and probability-level validation on tournament or game data is found.
- A source reports sample sizes for comparing decision rules over a few events.
- The project's data owner runs experiment 1 or 3, or logging propensities become estimable.
- A tournament-data application of off-policy bounds or risk-coverage reporting appears.

## Revisions

- 2026-12-20, correction (position preserved), after the adversarial read of the campaign synthesis: marked the World Cup detail in the scenario trace as not recorded in the source record. The word "semi-synthetic" for the confounding-robust case study is this brief's description; the source record describes policies learned from an observational study and scored on a randomised trial.
