---
provenance: agent-synthesis
updated: 2026-12-21
facet: borrowing-and-drift
description: Within-specialist brief for tranche 3, history facet: how outside practice treats drifting strength and old evidence (fixed window or decay; evolving-parameter paired comparison; agreement-weighted borrowing; scoped transfer; reweighting; weighted history hypotheses; spread-only borrowing), with evidence levels, disconfirming cases and measurement designs.
type: brief
summary: Sixteen new sources plus twelve earlier attestations read for map entries H2, H4, H5, H6, H7, H9 and H11. Dynamic paired-comparison models are demonstrated on sports data only by their proposers, with small or absent gains over static baselines in two of four reported datasets and no fixed-window or hard-cut baseline anywhere; agreement-weighted borrowing is measured independently only in clinical trials; scoped transfer, reweighting and spread-only borrowing have no application to tournament data in the sources read.
---

# Borrowing and drift (facet `borrowing-and-drift`)

Commission: the tranche 3 packet section of `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md` (D6 admissible history), with the domain map as lens only. Generic setting used for every search: public, sparse head-to-head results of a competitive game whose strategies form a changing metagame. Nothing from the project went into a search. Source handles are attestations in `.research/attestation/`; numbers in braces are bibliography entries (block 3300-3399 for new sources; earlier numbers carried from the campaign's `references.md`).

## 1. Findings by family

### H2 (baseline): fixed, expanding or rolling window; exponential decay

- The bias-variance argument is stated and tested in forecasting with breaks. In a regression with one break and strictly exogenous regressors, using pre-break data can lower the mean squared forecast error (MSFE), because the full sample gives "forecast errors that are no longer unbiased, although they may have a lower variance"; the authors call their assumptions "unlikely to hold empirically" [mac3-drift-pesaran-timmermann-window]{3301}.
- Their Monte Carlo (bivariate VAR(1), 5,000 draws, break at 25%, 50% or 75% of a sample of 100 to 200) reports MSFE relative to the full-sample estimator. When the autoregressive root drops from 0.9 to 0.7 (experiment 2, panel A, break date unknown) cross-validation, weighted-average and pooled-window forecasts score 0.739, 0.744 and 0.736. With no break the same three score 1.032, 1.014 and 1.030, and when only the error scale rises fourfold (experiment 7) 1.030, 1.020 and 1.034 [mac3-drift-pesaran-timmermann-window]{3301}. Large breaks favour estimating the break date and cutting; small breaks favour treating the date as unknown and pooling across windows, because small breaks are located poorly (average estimated date 16 against a true 25 in experiment 4) [mac3-drift-pesaran-timmermann-window]{3301}.
- A later simulation focused on forecasts one to ten steps after a recent single break (T = 50, 100, 150; 10,000 replications) found the expanding window best in 52 of 108 combinations, rolling windows never best, and the expanding window poor only under large autoregressive-parameter changes; in an inflation application the alternatives had 7.5 to 52.9 percent larger errors. The conclusion is limited to "at least for macroeconomic time series" and to one recent break [mac3-drift-hannikainen-window-recent-break]{3302}. The stated reason is that after a recent break "the error component dominates the bias component" and a post-break window needs observations "at least two to three times the number of parameters" [mac3-drift-hannikainen-window-recent-break]{3302}.
- For cointegrated systems, extending the window across a break "can be beneficial" under conditions, and break tests regain importance to tell when neglecting a break is appropriate [mac3-drift-nocciola-cointegrated-window]{3303} {confidence: abstract and introduction only}.
- Adaptive selection of window length is an active line; the introduction of one 2026 paper attributes combinations of recursive and rolling forecasts (Clark and McCracken 2009) and selection of "an optimal rate of downweighting older data" (Giraitis et al. 2013) to the literature, and says most such methods target linear regressions and mean squared error [mac3-drift-li-adaptive-window-selection]{3304} {confidence: introduction only, cited through}.
- Exponential forgetting and a window are linked through the fading factor's effective sample: a stream-learning paper gives the normalising weight N_alpha tending to 1/(1 - alpha) and says fading factors "are faster and memoryless" compared with sliding windows [mac1-field-gama-fading-windows]{1117}.
- In rating systems the decay is built in. The Elo update weights new evidence against the old estimate by a K factor [mac3-drift-dangauthier-ttt]{3310}. Glicko lets the rating deviation grow with time away from play, with a constant that "can be determined by optimizing predictive accuracy of future games" or fixed by the number of rating periods that takes a typical player to the unrated level (30 two-month periods give c = 63.2) [mac2-unit-glickman-glicko]{2007}.

### H4: evolving-parameter paired-comparison models (possibly with jumps in variance)

- Glickman's stochastic-variance model lets the state variance vary so sudden shifts can be captured; applied to American football and chess; the full text was not read {confidence: search-summary} [msa-temporal-glickman-dynamic-pc]{403}.
- Exponentially weighted moving-average (EWMA) abilities with separate smoothing for home and away results were fitted to one NBA season (1230 matches) and one Serie A season. Estimated smoothing weights were 0.043 and 0.025 for home and away in the NBA, "close to 0, thus supporting the effect also of remote match results"; the profile log-likelihood was -752.22 against -830.56 for no evolution [mac3-drift-cattelan-dynamic-bt]{3306}.
- Gaussian-process dynamics (Maystre et al.) were compared on four timestamped datasets with a constant-score version of the same model, Elo and TrueSkill, using a chronological 70/30 split and prediction from "all the data ... up to the day preceding" each test match [mac3-drift-maystre-flexible-dynamics]{3305}. The fitted timescale of the dynamic component was 1.75 years for basketball and 7.47 for tennis [mac3-drift-maystre-flexible-dynamics]{3305}.
- Distribution-free dynamic Bradley-Terry fits: penalised differences between adjacent time points [mac3-drift-bong-bttv]{3307} and a kernel over time whose bandwidth is set by cross-validation [mac3-drift-bong-nonparam-dbt]{3308}. Change-point versions assume piecewise-constant parameters and estimate the dates by dynamic programming, on all items at once [mac3-drift-li-abrupt-btl]{3309}.
- Smoothing is retrospective; filtering is online. TrueSkill Through Time smooths each player's yearly skill using later results as well as earlier ones, because "when taking a historical view" the aim is skill at a past date, unlike filters [mac3-drift-dangauthier-ttt]{3310}.
- Glicko-2 adds a volatility term for erratic performance and constrains its change by a constant whose reasonable range (0.3 to 1.2) "should be tested to decide which value results in greatest predictive accuracy" [mac2-unit-glickman-glicko2]{2008}. Glicko is documented to work best with "an average of 5-10 games per player in a rating period" and Glicko-2 with "at least 10-15" [mac2-unit-glickman-glicko]{2007} [mac2-unit-glickman-glicko2]{2008}.

### H5: agreement-weighted borrowing (power priors, commensurate priors, robust mixture priors)

- Definitions as recorded: the power prior raises the historical likelihood to a power in [0, 1]; the commensurate prior centres the current parameter on the historical one with a precision that measures commensurability; the record states that full borrowing under conflict can inflate type I error, to about 0.8 at n = 60 under 95% credible intervals {confidence: search-summary} [msa-temporal-hobbs-commensurate]{404}.
- One independent comparison was read: a clinical-trial simulation (3 historical trials and one current, 150 per arm, 500 data sets per scenario). Fixed-discount methods (power prior with weight 0.5, Pocock's method) have "no adaptive borrowing" and type I error 0.156 at moderate heterogeneity (SD 0.2) and 0.428 at large (SD 0.4) for the power prior, against 0.040 and 0.048 with no borrowing; the meta-analytic-predictive (MAP) prior held 0.040 and 0.048 with power 0.714 and 0.682 against 0.668 and 0.670 without borrowing; the modified power prior reached 0.076 and 0.102 [mac3-drift-vanrosmalen-historical-data]{3314}. In scenario 1 (no trend, SD 0.1) MAP power was 0.756 against 0.690 with no borrowing, equivalent in the authors' words to sample-size reductions of 14 and 10 percent in scenarios 1 and 5, "useful, they are not spectacular" [mac3-drift-vanrosmalen-historical-data]{3314}.
- Under a time trend in the outcome (hazard ratio 0.95 per trial) every borrowing method except test-then-pool gave a biased treatment-effect estimate and "none of the methods showed adaptive borrowing" [mac3-drift-vanrosmalen-historical-data]{3314}.
- Tuning the robust mixture prior (weight, location, dispersion, form of the robust part) "strongly impact[s] the operating characteristics"; for some choices "TIE rate may rise to one while RMSE may increase unconstrained"; the recommended unit-information robust component behaves worse at small current sample size; a prior on the mixture weight gives the same inference as a fixed weight equal to its prior mean for a single mixture [mac3-drift-weru-robust-mixture-tuning]{3311} [mac3-drift-neuenschwander-mixture-weights]{3313}.
- A gate that decides whether to borrow at all, before the weighting method sets the amount, was proposed because adaptive methods "can still lead to overly aggressive borrowing under prior-data conflict"; simulation (n = 150 concurrent controls, historical rate 0.3, historical sizes 150 to 1500, 2000 replicates) by its authors found gated versions had lower bias and MSE under conflict [mac3-drift-zhou-wow-gating]{3312}.

### H6: region- or mechanism-scoped transfer (partly found)

- Drift confined to a region of input space is handled by dropping data only in that region; the region is defined by density change, not by named components [msa-gappilot-liu-regional-drift]{706}. Transfer through a shared causal mechanism under independent component shift is described in a transfer-learning review [msa-gappilot-lu-importance-weighting]{707}.
- No source read in this facet applies either to paired comparisons or to tournament data. The change-point model for paired comparisons lets every item change at each change point and has no device to restrict a change to a subset of items [mac3-drift-li-abrupt-btl]{3309} {inferred: from the model statement}. Scoping by named components stays `extends`, as in the map.

### H7: reweighting history under covariate shift

- Importance weighting is consistent but "can also produce an unstable predictor due to high variance of the importance weights" [msa-gappilot-lu-importance-weighting]{707}. A theory paper shows "simple cases where importance weighting can fail", gives guarantees for unbounded weights when their second moment is bounded, and states the weights' variance as d_2(P||Q) - 1, the exponentiated order-2 Renyi divergence minus one; the weight function is taken as known [mac3-drift-cortes-importance-weights]{3315}.
- The setting named as covariate shift is one where the conditional outcome given the inputs does not change [msa-gappilot-lu-importance-weighting]{707}. No source read applies it to games or to a covariate that is a strategy mix.

### H9: weighting competing history hypotheses

- Time-varying model weights outperform other averaging schemes "both when the correlation among individual forecasts is low and the underlying data generating process is subject to structural locations shifts" in simulation and S&P 500 returns [msa-gappilot-ravazzolo-forecast-combination]{708}.
- Dynamic model averaging combines dynamic linear models with weights that adapt through two forgetting factors; with fixed forgetting "its performance depends critically on the choice" and "no choice appears to be uniformly better"; the adaptive variant improved on AR(1) by 15 percent mean MSFE across 13 housing markets but static Bayesian model averaging was close, ahead in four markets with "very small" differences [mac3-drift-yusupova-adma]{3316}. The original Raftery, Karny and Ettler paper could not be read; DMA is described here through the second source.
- Forecast pooling across estimation windows of different lengths is the same family applied to windows [mac3-drift-pesaran-timmermann-window]{3301}.

### H11: borrowing spread, not level

- Past analyses set a prior for between-study heterogeneity while the new effect keeps a vague prior; the authors say their example "should not be understood as a recommendation of any generality" [msa-gap2-roever-heterogeneity]{900}; a zero-centred prior whose width is fitted to a large collection varies six-fold between topics [msa-gap2-bartos-empirical-priors]{901}.
- The nearest tested relative is the MAP prior, which estimates between-trial heterogeneity and kept type I error at 0.030 to 0.048 in the three scenarios recorded with a smaller power gain at larger heterogeneity {inferred: read as borrowing less} [mac3-drift-vanrosmalen-historical-data]{3314}; under a time trend it still did not adapt. Both preprints borrow across earlier studies, not across periods around a rule change {inferred: placement under admissible history is an extension, as in the map}.

## 2. The carried questions

**Window length against drift.** The bias-variance statement is documented and simulated in forecasting [mac3-drift-pesaran-timmermann-window]{3301} [mac3-drift-hannikainen-window-recent-break]{3302}. Conditions that favour a short or post-break window in those papers: a large mean-parameter break, a break date that can be located, and enough post-break observations. Conditions that favour the long window: no break, variance-only changes, small breaks, and forecasts made soon after a break. Optimal window under breaks in games was not found.

**Time-varying strength against fixed window or hard cut, later-result prediction, small samples.** No source read compares a time-varying paired-comparison model with a fixed-length window or a hard cut. The baselines used are: a constant model over the whole history [mac3-drift-maystre-flexible-dynamics]{3305}; a static per-team model refitted on all matches so far [mac3-drift-cattelan-dynamic-bt]{3306}; per-time-point Bradley-Terry fits [mac3-drift-bong-bttv]{3307} [mac3-drift-bong-nonparam-dbt]{3308}; Elo and TrueSkill [mac3-drift-maystre-flexible-dynamics]{3305}. The first two are expanding windows. Reported predictive differences: constant against dynamic log loss 0.581 against 0.552 (tennis), 0.692 against 0.630 (basketball, 72 years), 0.929 against 0.926 (football) and 1.030 against 1.026 (chess subset) [mac3-drift-maystre-flexible-dynamics]{3305}; within one NBA season the static unstructured model scored a better mean Brier score than the EWMA model (0.409 against 0.421) and in Serie A the rank probability scores were 0.450 and 0.451 [mac3-drift-cattelan-dynamic-bt]{3306}. Sample sizes in the sports tests are far above the target setting: the football and chess test portions are about 30 percent of 19,158 and 306,764 matches {inferred: from the split and the dataset table}.

**Different windows for the two directions of one pairing, or for different pairings.** No source read discusses this. What the sources show: a single score vector per time point gives win probabilities s_i/(s_i + s_j) that sum to one by construction [mac3-drift-bong-bttv]{3307}; the EWMA model gives each team separate home and away abilities with separate smoothing parameters, so one team's effective memory differs by role, and each match's probability is a single cumulative-logit value [mac3-drift-cattelan-dynamic-bt]{3306}. That is role-specific memory, not direction-specific memory within a pairing; whether the sum-to-one defect named in the commission follows from estimating each direction separately is a property of the estimator, not something these sources test {inferred: structural reading}.

## 3. How an error or a choice in this facet changes downstream estimates and choices

Measured sizes, none of which is a measured change in a chosen strategy:

- Window choice, no break to a large break: relative MSFE from 1.03 (cost of a hedged window when nothing broke) to 0.74 (gain when the autoregressive root fell) [mac3-drift-pesaran-timmermann-window]{3301}; after a recent break, rolling windows were never best and alternatives to the expanding window were 7.5 to 52.9 percent worse in one inflation application [mac3-drift-hannikainen-window-recent-break]{3302}.
- Time-varying against static in sports prediction: log-loss gaps of 0.003 to 0.062 [mac3-drift-maystre-flexible-dynamics]{3305}; Brier or rank-probability gaps of 0.012 in favour of the static model in basketball and 0.001 in football [mac3-drift-cattelan-dynamic-bt]{3306}.
- Ranking recovery, simulation only: average absolute rank difference to the true ranking 3.75 (win rate and per-period Bradley-Terry) against 2.29 (kernel dynamic) in a sparse design, and 10.70 against 5.48 with 50 items and one comparison per pair per period, while leave-one-out win/loss error was the same 0.49 for all three [mac3-drift-bong-nonparam-dbt]{3308}. Win/loss prediction did not separate methods that ranking recovery separated {inferred: from Table 2}.
- Borrowing: fixed-discount borrowing inflated type I error to 0.156 and 0.428 under moderate and large between-trial heterogeneity; adaptive heterogeneity-estimating borrowing kept it at 0.040 and 0.048 and raised power by 0.046 and 0.012 over no borrowing [mac3-drift-vanrosmalen-historical-data]{3314}. Under a trend, bias remained for all borrowing methods but test-then-pool [mac3-drift-vanrosmalen-historical-data]{3314}.
- A choice of strategy changes only through estimate rank and uncertainty; no source reports it. The measurement in section 5 is aimed at that gap.

## 4. Evidence by level, per family

Levels: designed or advocated; documented (stated by a practitioner or a source describing use); demonstrated (shown by the proposers' own experiment); independently measured (shown by someone other than the proposer). A documentation gap is unknown, not absence.

| Family | Designed or advocated | Documented | Demonstrated | Independently measured | Tournament or game data |
|---|---|---|---|---|---|
| H2 window or decay | yes [mac3-drift-pesaran-timmermann-window]{3301} | rating systems build in decay [mac2-unit-glickman-glicko]{2007} | forecasting simulations [mac3-drift-pesaran-timmermann-window]{3301} | simulation and macro data by a different author [mac3-drift-hannikainen-window-recent-break]{3302} | none comparing window lengths |
| H4 evolving parameters | yes | Glicko, Glicko-2, Elo | sports data by the proposers [mac3-drift-maystre-flexible-dynamics]{3305} [mac3-drift-cattelan-dynamic-bt]{3306} | none found in the sources read | yes, by proposers; baselines are expanding or per-period |
| H5 agreement-weighted | yes {confidence: search-summary} [msa-temporal-hobbs-commensurate]{404} | trial practice [mac3-drift-weru-robust-mixture-tuning]{3311} | gating paper [mac3-drift-zhou-wow-gating]{3312} | clinical-trial simulation by a separate group [mac3-drift-vanrosmalen-historical-data]{3314} | none |
| H6 scoped transfer | yes [msa-gappilot-liu-regional-drift]{706} | no | benchmark streams (analogue) | none | none |
| H7 reweighting | yes [mac3-drift-cortes-importance-weights]{3315} | review [msa-gappilot-lu-importance-weighting]{707} | not read | none | none |
| H9 weighted hypotheses | yes [msa-gappilot-ravazzolo-forecast-combination]{708} | DMA literature, described second-hand [mac3-drift-yusupova-adma]{3316} | finance and housing, by proposers | none | none |
| H11 spread only | yes [msa-gap2-roever-heterogeneity]{900} | no | meta-analysis collections [msa-gap2-bartos-empirical-priors]{901} | none | none |

Independence caveat: the note on fixed and uncertain weights has the rMAP originator among its authors [mac3-drift-neuenschwander-mixture-weights]{3313}, so it is not independent of that method; the clinical-trial comparison names its authors from a different institution [mac3-drift-vanrosmalen-historical-data]{3314}.

## Disconfirming analysis

Search for cases where the alternative added nothing or did worse than a fixed grouping, fixed window or hard cut, across all attested sources:

- Static beat dynamic within a season: the static unstructured model had the better Brier score (0.409 against 0.421) and equal rank probability score (0.450 against 0.451) [mac3-drift-cattelan-dynamic-bt]{3306}.
- Where the dynamic model won by 0.003 to 0.004 log loss (football 0.926 against 0.929, chess subset 1.026 against 1.030), the constant model's loss was already below Elo's (0.929 against 0.950; 1.030 against 1.035) [mac3-drift-maystre-flexible-dynamics]{3305}.
- Expanding window best after a recent break, rolling windows never best, hedged windows scored 1.014 to 1.034 relative to the full sample (panel A) when nothing broke or only the error scale rose [mac3-drift-hannikainen-window-recent-break]{3302} [mac3-drift-pesaran-timmermann-window]{3301}.
- Drift-aware learners often do worse than batch learning on streams {confidence: abstract only} [msa-temporal-window-dilemma]{406}.
- Borrowing: gains in power were modest, none of the methods adapted to a time trend, and fixed discounts failed under heterogeneity [mac3-drift-vanrosmalen-historical-data]{3314}; adaptive borrowing can still lose without limit for some tunings [mac3-drift-weru-robust-mixture-tuning]{3311}.
- Richer is not uniformly better: with sparse games per player a one-scalar Elo beat a per-pair estimator (tennis 0.6242 against 0.6820 cumulative log loss) while in a dense 27-player dataset the per-pair estimator was ahead (0.6853 against 0.6898) [mac2-unit-tang-elo-misspec]{2003}. This concerns richness of the strength model, not time variation, and is cited as an analogy {inferred: analogy}.
- Combined forecasts: static Bayesian model averaging was within a small margin of the adaptive scheme [mac3-drift-yusupova-adma]{3316}.
- Not found: any report in which a time-varying paired-comparison model was beaten by a fixed-length window or a hard cut. This is a gap in the baselines used, not evidence for the alternative.

## Contradictions

Named-source positions side by side; no merger.

1. Dynamic against static on sports data. Position A: the Gaussian-process model "matches or outperforms other approaches in almost all cases", and beats the constant model in all four datasets [mac3-drift-maystre-flexible-dynamics]{3305}. Position B: within a season the EWMA model was "very competitive with" but not better than the static unstructured model [mac3-drift-cattelan-dynamic-bt]{3306}. Relationship: `tension`. Spans differ (up to 110 years against one season), baselines differ (constant over the whole span against refitted each day), scores differ.
2. Pre-break data and window rules. Position A: pre-break data can help; for small breaks, treating the break date as unknown and pooling windows is preferred to estimating pre- and post-break parameters [mac3-drift-pesaran-timmermann-window]{3301}. Position B: rolling windows never best after a recent break; the expanding window most often best (52 of 108 combinations) [mac3-drift-hannikainen-window-recent-break]{3302}. Relationship: `qualifies`; the second design puts the break at the forecast origin, the first at 25 to 75 percent of the sample.
3. Sufficiency of adaptive borrowing. Position A: heterogeneity-estimating priors held type I error at 0.030 to 0.048 in the three scenarios recorded [mac3-drift-vanrosmalen-historical-data]{3314}. Position B: adaptive weights "can still lead to overly aggressive borrowing", and a mixture prior's losses can be unmitigated for some tunings [mac3-drift-zhou-wow-gating]{3312} [mac3-drift-weru-robust-mixture-tuning]{3311}. Relationship: `tension` {contested: whether adaptive borrowing needs a separate eligibility gate}; methods, endpoints and sample sizes differ.

## 5. Decision relevance (non-recommending)

Baseline as the commission describes it: hard cut at a boundary, pre-boundary evidence entering only through a prior. Two readings of "prior borrowing" matter: a fixed discount (like the fixed-weight power prior) or a weight estimated from agreement.

**Time-varying strength model (H4) warranted if:** later-result prediction under a rolling origin shows gains over both a hard cut and a decay window at the per-period counts of the owner's data; the sources show gains over constant or per-period baselines only, with differences from 0.001 to 0.062 [mac3-drift-maystre-flexible-dynamics]{3305} [mac3-drift-cattelan-dynamic-bt]{3306}. Needs: smoothing parameter estimated without leakage (both sports papers estimate it on training data or the fitted season).

**Agreement-weighted borrowing (H5) warranted if:** the baseline's prior discount is fixed and old and new evidence disagree by amounts like the heterogeneity levels that inflated error with fixed discounts (SD 0.2 and 0.4 on the log-hazard scale in a trial setting) [mac3-drift-vanrosmalen-historical-data]{3314}; and the post-boundary sample is large enough to detect conflict, which the same paper flags as harder with fewer current controls. Not warranted if the evidence disagrees through a trend, because no method adapted to one there.

**Scoped transfer (H6), reweighting (H7), weighted history hypotheses (H9), spread only (H11):** no source read supports them on tournament data. H9 would need a set of history rules to weight (hard cut, windows, decay) and a record of their later-result performance [mac3-drift-pesaran-timmermann-window]{3301}; H7 needs an unchanged conditional outcome and weights with bounded second moment [mac3-drift-cortes-importance-weights]{3315}; H6 needs a rule for which parts a change touched, which no source supplies; H11 needs a set of past boundary events to estimate spread, and the sources borrow across studies, not periods.

**Retaining hard cuts needs:** boundaries that are large relative to noise, so that dropping is near-optimal [mac3-drift-pesaran-timmermann-window]{3301}; enough post-boundary data per unit; and evidence that the expanding or hedged window does no better after the cut, which the macro and sports evidence read does not settle either way. Retaining also needs a statement of what the prior does when the new period conflicts.

**Next evidence that would settle it:** the rolling-origin comparison below on the owner's own results.

## 6. Decisive measurements (design only)

1. Rolling-origin comparison of history rules on the owner's records. For each origin (each event or date), fit: hard cut at the declared or detected boundary with the current prior; expanding window; fixed windows of several lengths; exponential decay over a grid of half-lives; an EWMA or kernel time-varying Bradley-Terry; and, where defined, a power-prior or robust-mixture borrower with discount fixed by cross-validation and with estimated discount. Score the next period's matches by log loss and Brier score per pairing, stratified by pairing sample size and by distance from the nearest boundary. Report differences with block bootstrap intervals by event. Hyperparameters chosen on earlier data only, as in the sports papers' protocols [mac3-drift-maystre-flexible-dynamics]{3305}.
2. Decision-level comparison. For each rule, record the strategy ranking and the recommended choice at each origin; measure disagreement across rules and the realised later win rate of each rule's choice. Gains in rank recovery may not appear in win/loss prediction [mac3-drift-bong-nonparam-dbt]{3308}.
3. Boundary placebo. Move each declared boundary by a fixed number of days, or draw dates at random, and recompute; shows whether estimates and choices depend on the boundary date.
4. Window per direction. For a sample of pairings, estimate each direction with different windows and compute the sum-to-one defect and the predictive loss against a single-window, one-score-vector estimate [mac3-drift-bong-bttv]{3307}.
5. Power. Before running 1, state the log-loss gap that would matter to the owner and the number of later matches needed to detect it; the gaps in the sports papers were 0.001 to 0.06 on test sets of thousands to hundreds of thousands [mac3-drift-maystre-flexible-dynamics]{3305}.

## 7. Vocabulary differences

- Borrowing, discounting, pooling, effective sample size, prior-data conflict, commensurability (clinical trials) [mac3-drift-weru-robust-mixture-tuning]{3311}.
- Window, forgetting factor, fading factor, exponentially weighted (forecasting and stream learning) [mac1-field-gama-fading-windows]{1117}.
- Filtering against smoothing; rating deviation; volatility; K factor (rating systems) [mac3-drift-dangauthier-ttt]{3310} [mac2-unit-glickman-glicko2]{2008}.
- Dynamic or time-varying Bradley-Terry; bandwidth; fused penalty; change point [mac3-drift-bong-bttv]{3307} [mac3-drift-li-abrupt-btl]{3309}.
- Covariate shift; importance weight; Renyi divergence [mac3-drift-cortes-importance-weights]{3315}.
- Dynamic model averaging; forgetting at two levels (parameters and model weights) [mac3-drift-yusupova-adma]{3316}.

## 8. Categories possibly absent from the map

- Gate before amount: a compatibility check that decides whether to borrow at all, before a weight sets how much [mac3-drift-zhou-wow-gating]{3312}; the test-then-pool method compared in trial simulations is a hard version [mac3-drift-vanrosmalen-historical-data]{3314}. The map's H5 covers weights by agreement; a separate eligibility step may be new.
- Smoothing against filtering: using later results to revise earlier strengths [mac3-drift-dangauthier-ttt]{3310}. It concerns retrospective estimates; relevance to forecasting the next event was not established.
- Role-specific memory: separate smoothing for the same unit in two roles [mac3-drift-cattelan-dynamic-bt]{3306}. Closest to the direction question; the roles are home and away, not the two directions of a pairing.
- Window combination across lengths is present in the map under H2; selection of the downweighting rate [mac3-drift-li-adaptive-window-selection]{3304} is a named variant {confidence: cited through}.

## 9. Limits and depth of reading

- Read in substantial part from PDF text: [mac3-drift-pesaran-timmermann-window]{3301} (working-paper version, not the journal version), [mac3-drift-hannikainen-window-recent-break]{3302}, [mac3-drift-maystre-flexible-dynamics]{3305}, [mac3-drift-cattelan-dynamic-bt]{3306}, [mac3-drift-bong-bttv]{3307}, [mac3-drift-vanrosmalen-historical-data]{3314}. Theory and proofs not read in [mac3-drift-bong-nonparam-dbt]{3308}, [mac3-drift-li-abrupt-btl]{3309}, [mac3-drift-cortes-importance-weights]{3315}. Method sections not read in [mac3-drift-weru-robust-mixture-tuning]{3311} beyond the discussion, [mac3-drift-zhou-wow-gating]{3312} beyond section 5 text, [mac3-drift-yusupova-adma]{3316}.
- Abstract and introduction only: [mac3-drift-nocciola-cointegrated-window]{3303}, [mac3-drift-li-adaptive-window-selection]{3304}, [mac3-drift-dangauthier-ttt]{3310}; earlier attestations at abstract level: [msa-temporal-glickman-dynamic-pc]{403}, [msa-temporal-hobbs-commensurate]{404}, [msa-temporal-window-dilemma]{406}.
- Not read: Glickman 2001 full text, Hobbs et al. 2011 full text, Raftery, Karny and Ettler 2010 (the fetched PDF would not extract), Schmidli et al. 2014, Ibrahim and Chen 2000, Clark and McCracken 2009, Giraitis et al. 2013.
- Domain limits: the borrowing sources are clinical trials with Gaussian, binary or survival outcomes and a few historical studies; the window sources are macroeconomic or financial; none has roughly 80 units with most pairings unobserved.
- Sample variation sought: forecasting, rating systems, trial borrowing, transfer learning and model averaging; the sports sources all come from one methods tradition (state-space or Gaussian-process or convex-penalty Bradley-Terry); practitioner write-ups of metagame windows are in the domain map's earlier tranches and were not repeated here.

## 10. Acquisition candidates

Blocking:
- Hobbs, Carlin, Mandrekar, Sargent 2011 (Biometrics 67(3)): full text. Attempts: PMC page (browser-verification page), Europe PMC REST (server error), render URL (HTML), direct PDF (challenge page). Browser-class and operator routes not yet tried. Completes: the definitions and simulation conditions behind the commensurate-prior claims now held at search-summary depth [msa-temporal-hobbs-commensurate]{404}. Class: ingestible; web availability: open access on PMC, blocked to automated fetch.
- Glickman 2001 (J. Applied Statistics 28(6)): full text; publisher paywall. Completes: stochastic-variance evidence in H4, currently abstract-level [msa-temporal-glickman-dynamic-pc]{403}. Class: ingestible via library; operator-escalation.

Enriching (each named in a fetched source):
- Raftery, Karny, Ettler 2010 (Technometrics), named as the originator of dynamic model averaging [mac3-drift-yusupova-adma]{3316}; the fetched PDF was non-extractable; class `ingestible`; completes H9's original evidence.
- Schmidli et al. 2014 (Biometrics), named as the source of the robust meta-analytic-predictive prior [mac3-drift-weru-robust-mixture-tuning]{3311}; completes H5.
- Clark and McCracken 2009 and Giraitis et al. 2013, named as window-combination and downweighting-rate papers [mac3-drift-li-adaptive-window-selection]{3304}; complete H2.
- Pesaran and Pick 2011 (average window), named in [mac3-drift-hannikainen-window-recent-break]{3302}; completes H2.
- Ibrahim and Chen 2000 (power prior), named in [mac3-drift-weru-robust-mixture-tuning]{3311} and [mac3-drift-vanrosmalen-historical-data]{3314}; completes H5 definitions.

## Revisit if

- A comparison of a time-varying paired-comparison model against a fixed-length window or hard cut on tournament data appears or is run by the data owner.
- The owner's pairing counts per period fall outside the hundreds-to-low-thousands range assumed here.
- A source applies scoped transfer or reweighting to paired comparisons.
- Hobbs 2011 or Glickman 2001 becomes readable and changes the H5 or H4 findings.

## Corrections

- 2026-12-22, after the adversarial read of the campaign synthesis: "all six scenarios" was not in the record (three are recorded) and was corrected. The longest span in the dynamic-model comparison is 110 years (football); 72 years is basketball. The expanding window was best in 52 of 108 combinations, which is most often, not usually. Relative errors with no break were 1.014 to 1.032; 1.034 belongs to the variance-only experiment. The synthesis `../parent.md` is the current statement.
