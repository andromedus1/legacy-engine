---
provenance: agent-synthesis
updated: 2026-12-19
facet: temporal-validity-validation
campaign: metagame-strategy-advice-domain-map
jobs: [4, 6]
note: Neutral landscape. No ranking, no recommendation. All substrate is abstract-level or tool-processed extract (substrate_confidence search-summary or snippet); no source was read in full text.
---

# Temporal validity of evidence (job 4) and validation of advice (job 6): approach families

## Scope and reading note

Every source behind this brief was read at abstract level, as a tool-processed extract, or as a search snippet. Claims therefore carry the depth of those reads. Where only a search summary stands behind a claim, it is marked `{confidence: search-summary}`. Marker absence means the attestation itself carries the claim. Gaps are "unknown", not "absent".

## Jobs and outcomes (in the field's terms)

| Field | Job-4 question in native terms | Job-6 question in native terms |
|---|---|---|
| ML streaming | Has the data distribution drifted? Which instances should the learner keep or forget? [msa-temporal-lu-drift-review]{400} | Prequential / rolling evaluation of a learner on a stream |
| Time-series statistics | Is there a structural break, and what estimation window minimises forecast error? [msa-temporal-pesaran-window]{405} | Rolling-origin evaluation of forecast accuracy [msa-temporal-fpp3-tscv]{410} |
| Paired-comparison / rating | Do merit parameters move gradually or jump? [msa-temporal-glickman-dynamic-pc]{403} | Predictive scoring of the next games |
| Clinical trials | How much should historical-control information be borrowed given conflict with current data? [msa-temporal-hobbs-commensurate]{404} | Type I error and power under borrowing |
| Game analytics practice | Is data from before this patch still representative? [msa-temporal-riot-balance-framework]{408} | Compare predicted post-patch win-rate change with actual [msa-temporal-riot-balance-framework]{408} |
| Forecast science | — | Proper scoring, calibration, resolution [msa-temporal-gneiting-scoring]{409} [msa-temporal-tetlock-mellers-judging]{418} |
| Quant finance / ML | — | Backtest overfitting, holdout reuse [msa-temporal-bailey-pbo]{412} [msa-temporal-dwork-reusable-holdout]{413} |
| Meta-science | — | Prediction versus postdiction; preregistration [msa-temporal-nosek-prereg]{414} |
| Bandits / OPE | — | Value of a policy from logs [msa-temporal-dudik-doubly-robust]{416} |

## Decision dimensions with values (reusable across families)

Job 4 (what still counts):
- **Boundary source**: expert/institution-declared event; data-detected; none (continuous forgetting).
- **Boundary form**: hard cut (drop/keep); soft weight (fractional down-weighting); parameter evolution (state moves under a transition model); adaptive borrowing (weight depends on agreement with new data).
- **Scope of boundary**: global (all entities); per-entity (each unit has its own break/weight); hierarchical.
- **Timing of decision**: retrospective segmentation; online/sequential.
- **Treatment of uncertainty about the break**: single chosen break/window; averaged over windows or run lengths; ignored.
- **Choice of window/weight parameter**: fixed by convention; tuned by cross-validation; estimated from data; marginalised.
- **Sample demands**: needs long series per segment; works with a single historical source; needs ground truth for tuning.

Job 6 (does it hold on later data):
- **Object scored**: probability forecast; point forecast; chosen action/policy; ranking.
- **Score type**: proper scoring rule; calibration diagnostics; economic/decision value; hit rate.
- **Data-use protocol**: rolling origin with refit; blocked/combinatorial cross-validation; single sealed holdout; preregistered future sample; continuous monitoring.
- **Comparison**: absolute score; versus a named baseline; paired test of two forecasts; tournament ranking.
- **Overfitting control**: count of configurations tried; holdout-reuse accounting; none stated.
- **Inference at small n**: formal test; descriptive only; power analysis.

## Approach families described natively

### Job 4

**A. Concept-drift detection and adaptation (ML streams).** Concepts: drift = unforeseeable change in the data distribution; framework of detection, understanding, adaptation [msa-temporal-lu-drift-review]{400}. Detectors typically compare windows and flag drift when they differ [msa-temporal-window-dilemma]{406}. Inputs: labelled or unlabelled stream. Assumes some detectable, verifiable change. Representative instances: the review's catalogue of detectors and benchmarks (details not read) {confidence: search-summary}.

**B. Windowing and time-decay (fixed, sliding, expanding, weighted).** Concepts: window length trades reactivity (small windows) against stability (large windows) [msa-temporal-window-dilemma]{406}. In econometrics the same trade-off appears as bias from pre-break data versus variance from short windows [msa-temporal-pesaran-window]{405} {confidence: search-summary}. Window choice by cross-validation, or averaging forecasts across windows of different lengths, are named variants [msa-temporal-pesaran-window]{405} {confidence: search-summary}. Inputs: a single series and a window/decay parameter. Assumes recent data is more relevant than old data and that the relevant horizon is smooth.

**C. Change-point / regime detection (offline and Bayesian online).** Concepts: abrupt shifts in generative parameters; run-length posterior (time since last change) with message passing; independence of parameters across the change [msa-temporal-adams-mackay-bocpd]{402}. Benchmarked families include binary segmentation, PELT, AMOC, Bayesian online detectors [msa-temporal-vandenburg-cpd]{401}. Inputs: ordered series, an observation model, tuning (penalty/hazard). Assumes breaks are abrupt and the segment model is correct.

**D. State-space / dynamic-parameter models.** Concepts: latent merit or strength follows a transition model; filtering updates after each result. Glickman's extension lets the transition variance itself vary stochastically so that sudden jumps are admitted, applied to NFL and chess outcomes [msa-temporal-glickman-dynamic-pc]{403}. Inputs: paired-comparison outcomes in time order. Assumes parameters evolve under a stated process; no explicit declared boundary.

**E. Discounting or borrowing of pre-change evidence (power priors, commensurate priors).** Concepts: historical likelihood raised to a power a0 in [0,1] (0 = ignore, 1 = pool); commensurate prior centres the new parameter on the historical one with a precision measuring agreement; the combined form lets agreement set the weight [msa-temporal-hobbs-commensurate]{404}. Inputs: one or more historical datasets and a current dataset. Assumes a defined historical source comparable in design; Gaussian formulation in the cited paper.

**F. Expert-declared boundary segmentation (patch/ruleset/era-aware practice).** Concepts: the data-generating regime is partitioned by a publicly known event; data is segmented by patch and predicted-versus-actual post-patch checks are run [msa-temporal-riot-balance-framework]{408}. A study summarised only by snippet reports patches keep champion win rates near 50% and that counting patch changes does not capture impact; interpreting patch content matters [msa-temporal-lol-patch-claypool]{407} {confidence: snippet}. Inputs: a changelog or event calendar. Assumes the declared event is the relevant break.

**G. Hybrids and cross-cutting choices.** Boundary can be per-entity or global: state-space (D) and borrowing (E) can be applied unit by unit; detection (C) can run per series. This is a composition of families, not a separate principle {inferred: aggregate}.

### Job 6

**H. Proper-scoring and calibration evaluation.** Concepts: a strictly proper rule is maximised in expectation by reporting the true distribution; includes quantile and interval forecasts; links to cross-validated likelihood [msa-temporal-gneiting-scoring]{409} {confidence: search-summary}. Brier score decomposes into uncertainty, calibration and discrimination (resolution) in tournament practice [msa-temporal-tetlock-mellers-judging]{418} {confidence: search-summary}. Inputs: forecasts and realised outcomes.

**I. Rolling-origin evaluation and blocked cross-validation.** Concepts: each test set uses only earlier data; origin moves forward; accuracy averaged [msa-temporal-fpp3-tscv]{410}. A study reports ordinary CV's theoretical flaws had no practical consequence in its tests and recommends blocked CV [msa-temporal-bergmeir-cv]{411} {confidence: search-summary}. Assumes forecast origin sequence is representative.

**J. Preregistered and sealed-holdout protocols.** Concepts: prediction tests an idea on new data, postdiction explains known data; preregistration defines questions and plan before outcomes; a sealed holdout with preregistered tests is one variant [msa-temporal-nosek-prereg]{414}. The adaptive-analysis literature states standard validity guarantees assume the procedure is fixed before seeing data and that reusing a holdout leads to overfitting; a differentially private access mechanism extends reuse [msa-temporal-dwork-reusable-holdout]{413} {confidence: search-summary}.

**K. Paired forecast comparison tests.** Concepts: test equal predictive accuracy of two forecast sources; Giacomini-White conditional test assumes fixed-width rolling-window estimation [msa-temporal-zhu-timmermann]{415}. Inputs: two forecast series and a loss function.

**L. Decision-value / policy evaluation.** Concepts: score the action, not the probability. Calibration-based model selection yielded higher betting returns than accuracy-based selection in one NBA study [msa-temporal-walsh-joshi-calibration]{417}. Off-policy evaluation estimates a policy's value from logs, combining a reward model with a logging-policy correction [msa-temporal-dudik-doubly-robust]{416}. Assumes the action value is observable, or modelable, for chosen actions.

**M. Forecasting-tournament practice.** Concepts: many forecasters scored on a common question set by Brier score; difficulty and time-frame matter for comparison [msa-temporal-tetlock-mellers-judging]{418}. Inputs: a question set resolved over time.

**N. Backtest-overfitting accounting and ongoing monitoring.** Backtest-overfitting estimators (CSCV) estimate the probability that a selected configuration is overfit given how many were tried [msa-temporal-bailey-pbo]{412} {confidence: search-summary}. Ongoing monitoring is represented in practice by comparing predicted with actual post-change outcomes after each release [msa-temporal-riot-balance-framework]{408}; formal treatments of monitoring are not in my sources (unknown).

## Scenarios (including adverse and correction paths)

1. **Declared ruleset change, ample post-change data.** Segmenting at the declared event (F) and scoring forward (I, H) are the natural fit; E can borrow from pre-change data when similarity is plausible {inferred: aggregate}.
2. **Declared change, very little post-change data.** Borrowing without adaptation can fail badly under conflict: full borrowing reached Type I error near 0.8 at n=60 in the cited simulations, while adaptive borrowing reduced but did not remove the problem [msa-temporal-hobbs-commensurate]{404}.
3. **Change is undeclared or gradual.** Detection (C) is exposed to the evidence below on short series; windows (B) trade bias for variance [msa-temporal-pesaran-window]{405} {confidence: search-summary}.
4. **Adverse: window artifact.** Apparent drift may be produced by the windowing itself [msa-temporal-window-dilemma]{406}.
5. **Adverse: repeated backtesting.** The more configurations tried, the greater the probability of overfit [msa-temporal-bailey-pbo]{412} {confidence: search-summary}; holdout reuse overfits the holdout [msa-temporal-dwork-reusable-holdout]{413} {confidence: search-summary}.
6. **Correction path.** After a patch, compare estimated and actual changes and correct when the estimate overshoots [msa-temporal-riot-balance-framework]{408}; metric definitions can also change under the analyst (reported only via search summary, not attested in detail).
7. **Selection bias in outcome data.** Search summary of one vendor post notes win rates reflect who picks a hero as well as strength; not attested at source level {confidence: snippet}.

## Evidence by level per family

Levels: designed/advocated (D), documented (Doc), demonstrated (Dem), independently measured (IM). "unknown" = I found no source in this engagement.

| Family | D | Doc | Dem | IM |
|---|---|---|---|---|
| A drift detection | yes [msa-temporal-lu-drift-review]{400} | yes (survey) | benchmarks catalogued | one independent critique: batch often beats drift-aware [msa-temporal-window-dilemma]{406} |
| B windowing/decay | yes | yes | unknown (not read at result level) | window-selection comparisons exist in cited work {confidence: search-summary} [msa-temporal-pesaran-window]{405} |
| C change-point | yes [msa-temporal-adams-mackay-bocpd]{402} | yes | three real datasets | benchmark: no method significantly better than "no change points" at defaults [msa-temporal-vandenburg-cpd]{401} |
| D state-space | yes [msa-temporal-glickman-dynamic-pc]{403} | yes | NFL, chess | unknown |
| E borrowing | yes [msa-temporal-hobbs-commensurate]{404} | yes | simulation + one trial example | unknown (comparison reviews exist per search summary; not read) |
| F declared boundary | yes | vendor practice [msa-temporal-riot-balance-framework]{408} | vendor-reported | unknown |
| H scoring | yes [msa-temporal-gneiting-scoring]{409} | yes | tournaments [msa-temporal-tetlock-mellers-judging]{418} | unknown |
| I rolling/blocked CV | yes [msa-temporal-fpp3-tscv]{410} | yes | one empirical study [msa-temporal-bergmeir-cv]{411} | unknown |
| J prereg/holdout | yes [msa-temporal-nosek-prereg]{414} | yes | benefit evidence called correlational by advocates | unknown |
| K paired tests | yes | yes | simulation critiques [msa-temporal-zhu-timmermann]{415} | critiques exist |
| L decision value | yes [msa-temporal-dudik-doubly-robust]{416} | yes | one sports-betting study [msa-temporal-walsh-joshi-calibration]{417} | unknown |
| M tournaments | yes | yes | yes | comparability disputed [msa-temporal-tetlock-mellers-judging]{418} |
| N overfit accounting/monitoring | yes [msa-temporal-bailey-pbo]{412} | partly | finance examples | unknown |

## Disconfirming analysis

- **Detection can be unreliable; a no-change baseline was competitive.** In a benchmark of 14 detectors on 37 annotated real series, "no change points" was competitive and no method was significantly better than it at default settings; the best-looking oracle results require ground truth practitioners lack [msa-temporal-vandenburg-cpd]{401}. Detection in streams is argued ill-posed because drift events are hard to verify [msa-temporal-window-dilemma]{406}. Annotators agreed fairly highly on average, with the shortest series the exception [msa-temporal-vandenburg-cpd]{401}, so annotation is not uniformly noisy.
- **Simple approaches match elaborate ones.** Batch learning often outperformed drift-aware methods in one comparison [msa-temporal-window-dilemma]{406}; window averaging is reported to help without estimating breaks, and a chosen window is said to be preferable for large detectable breaks {confidence: search-summary} [msa-temporal-pesaran-window]{405}. The evidence is mixed and domain-bound; I found no head-to-head of fixed windows against state-space models.
- **Borrowing is sensitive.** Adaptive borrowing helps when data agree and hurts calibration of error rates when they conflict [msa-temporal-hobbs-commensurate]{404}.
- **Backtest and holdout pitfalls.** Hold-out testing is called unreliable for investment backtests {confidence: search-summary} [msa-temporal-bailey-pbo]{412}; holdout reuse overfits [msa-temporal-dwork-reusable-holdout]{413}. Counter-evidence: in one empirical study the flaws of ordinary CV had no practical consequence {confidence: search-summary} [msa-temporal-bergmeir-cv]{411}.
- **Small-sample validation limits.** Reported finite-sample power for predictive-ability tests rarely exceeds 70% unless the out-of-sample period is large (attributed to McCracken; search-summary) [msa-temporal-zhu-timmermann]{415}; the Giacomini-White null can fail for common processes [msa-temporal-zhu-timmermann]{415}. Brier-score comparisons are distorted by question difficulty [msa-temporal-tetlock-mellers-judging]{418}. Preregistration's benefit rests on correlational evidence by its advocates' own account [msa-temporal-nosek-prereg]{414}. The sports-betting calibration study used one betting season and its reported figures changed between preprint versions {inferred: divergence} [msa-temporal-walsh-joshi-calibration]{417}.
- **No source in this set directly measures** the minimum number of outcomes needed to distinguish strategy-choice rules; this is an evidence absence.

## Contradictions

- **Position X (windowing/averaging is useful):** pre-break data can be biased but lower-variance, and averaging windows helps {confidence: search-summary} [msa-temporal-pesaran-window]{405}. **Position Y (windowing may manufacture drift; batch often wins):** [msa-temporal-window-dilemma]{406}. Relationship: tension, partly incommensurable — one concerns regression forecasts in econometrics, the other drift detection in classification streams. Not merged.
- **Position X (calibration-based selection pays):** [msa-temporal-walsh-joshi-calibration]{417}. **Position Y (score comparisons are context-dependent and Brier equates over/under-prediction costs):** [msa-temporal-tetlock-mellers-judging]{418}. Relationship: qualifies.
- **Position X (CV flaws immaterial in practice):** {confidence: search-summary} [msa-temporal-bergmeir-cv]{411}. **Position Y (hold-out testing unreliable under repeated search):** {confidence: search-summary} [msa-temporal-bailey-pbo]{412}. Relationship: tension; they address different selection settings.

## Open questions and evidence absences

- No source read gives game-tournament-specific evidence on break detection from sparse head-to-head data. Game-patch material is a vendor post and a snippet.
- No direct comparison found of declared boundaries versus detected boundaries.
- Per-entity versus global boundaries: no source read addresses it directly (unknown).
- Power of decision-value comparisons at few events: unknown.
- Formal ongoing-monitoring methods (sequential tests, control charts): not searched beyond prediction-versus-actual practice.
- Full-text depth: nearly all sources are abstract-level.

## Vocabulary (same concept, different communities)

- Distribution change: concept drift (ML), structural break / regime change (econometrics), changepoint (statistics), non-commensurability (trials), patch/meta shift (game analytics).
- Down-weighting history: forgetting factor / decay (ML, filtering), power prior a0 (Bayesian), discount (decision theory) {inferred: aggregate}.
- Evaluation: prequential / rolling-origin / time-series cross-validation / backtest (finance); out-of-sample vs holdout vs sealed test set.
- Policy-value evaluation: off-policy evaluation (bandits), decision-based or economic evaluation (forecasting).
- Pre-registered prediction: prediction vs postdiction (meta-science) [msa-temporal-nosek-prereg]{414}.
- Calibration vs discrimination/resolution (forecast science) [msa-temporal-tetlock-mellers-judging]{418}.

## Possible categories not captured by the six jobs

- **Selection bias in who plays a strategy** (players pick strategies when favourable; raw win rates mix strength with choice) — raised in game analytics, bears on jobs 3 and 4 jointly {confidence: snippet}.
- **Measurement/definition drift of the outcome data itself** (data collection changes) {confidence: snippet}.
- **Reflexivity**: published advice can change the field it predicts (not sourced here; flagged as a gap, not a claim).
- **Cost of acting on stale history versus cost of discarding it** is a loss-function choice that sits between jobs 4 and 5.

## Revisit if

- Full-text reads show the benchmark results differ from abstract-level summaries.
- Sources specific to sparse competitive-game data on temporal validity are found.
- A head-to-head of fixed windows, state-space, and borrowing methods appears.
- The reusable-holdout or CSCV claims are checked at full-text depth.
