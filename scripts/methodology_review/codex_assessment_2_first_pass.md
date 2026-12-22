## Errors found

- **Simulation prior fidelity — `simulate.py:70–84`.** The approximation fits the 4,258 direct cells well (90th-percentile prior error 0.000441). It replaces 1,497 window-specific marginals and 1,470 pre-disturbance priors with a common row estimate. Replaying actual page wins through this approximation changes 25/85 worst opponents, replaces the floor leader, and raises Necro Storm from 0.57498 to 0.60282. This materially weakens both simulated conclusions about the served method.
- **Undisclosed eligibility restriction — `simulate.py:140–150`.** Evidence rules additionally require qualifying cells to cover 50% of nonmirror field mass. The 5- and 10-match thresholds alone leave 77 and 67 candidates, respectively. The reported 40 and 27 incorporate this extra restriction. In H, applying the coverage restriction alone to the current floor gives regrets **0.071 and 0.045**, slightly better than the reported combined rules’ 0.075 and 0.047. The conclusion attributing improvement to evidence in the deciding cell is unsupported.
- **Tie-breaking — `simulate.py:158–159`, `scripts/refresh_best_call_ranking.py:2112`.** The simulation chooses the first maximum. Publication breaks floor ties by performance, then name. H has tied maxima in 44% of replicates. Correcting this changes 22.5% of selections and reduces regret from 0.1647 to 0.1610. The worse-than-random ordering survives.
- **“Ignoring the opponent entirely” — `expanded_eval.py:107–112`.** The baseline uses opponent-specific leave-cell-out and historical pairing priors. Pre-disturbance values account for 99 confirmation weight. An independently computed, genuinely opponent-independent pooled row baseline scores 0.68941 development and 0.69051 confirmation. The broad similarity survives, but the claimed isolation of pairing information does not.
- **Coverage and lower bounds — `simulate.py:128,177,187`.** These are normal approximations using fixed field shares. Publication uses posterior draws and Dirichlet field uncertainty (`deck_ranking.py:301–310,377–389`). The reported coverage measures the approximation.
- **Rank correlation — `expanded_eval.py:246–249`.** Ties receive arbitrary successive ranks. Standard midranks give 0.2710 development and 0.4321 confirmation, versus 0.2843 and 0.4309 reported.

## Numbers reproduced

Independently rescored all six origins and reran the essential H and G arithmetic for 2,000 replicates each.

| Quantity | Reproduced | Assessment |
|---|---:|---|
| Development decisive matches / weight | 693 / 599.5 | Match |
| Confirmation decisive matches / weight | 1,325 / 1,163.5 | Match |
| Served log loss, development / confirmation | 0.696730 / 0.689650 | Match |
| Scale 2 confirmation | 0.688519 | Match |
| Host marginal confirmation | 0.690774 | Match |
| H floor regret / random regret | 0.164656 / 0.136075 | Match |
| H performance optimism / regret | 0.055292 / 0.047801 | Match |
| H optimism, 100–199 matches | 0.078180 | Match |
| G median leader / fraction ≤0.575 | 0.602279 / 10.4% | Match |

All six performance follow-ups and the six of 48 floor pairings with nine matches reproduce. The frozen 14 confirmation events rescored with current labels reproduce sealed scale-1 and scale-2 losses exactly. All 196 frozen player appearances are top-eight finishers.

The half-weight scoring, common forecast grids, paired-event bootstrap and pooled bootstrap are sound for their stated estimands. Independent 20,000-draw pooled confirmation intervals reproduce the reported conclusions.

Candidate-pair sample counts and observed wins are reciprocal. Shared simulation samples, mirror treatment, missing Beta(1,1) cells, strength 15, the 85-candidate base eligibility, and full-candidate regret calculations check out. No rule directly accesses simulated truth.

## Overstatements and missing caveats

- **Constant 50%.** Both served comparison intervals include zero. That establishes inconclusive evidence, not equivalence. Only 1,231 of 1,325 confirmation matches receive any score. The pooled weights imply approximately 7.2 equally weighted events’ worth of concentration across 36 events.
- **Marginal and support strata.** Similar pooled scores are descriptive. “At most 0.002” is a point-estimate observation, with no uncertainty bound. The genuine pooled-row baseline above narrowly beats 50% in my exploratory pooled bootstrap in both phases, although confirmation’s equal-event interval crosses zero.
- **Scale choice and challenger.** Confirmation remains unresolved. Scale 2 beats the constant under pooled weighting only. The challenger’s losses exceed the constant in both phases, but both event-equal difference intervals include zero.
- **Population.** Paper and online served scores reproduce. Scale 2 beats scale 1 on paper and loses online. The claim that selection hid no different result is too strong. Current labels, changed coverage, source composition and retrospective availability can affect methods differently.
- **Follow-up.** The named floor is unobserved in these records. Among forecast-covered matches, Aluren won 75/127, and top-eight decks won 229/430 confirmation and 119/214 development. These are the appropriate comparisons with predicted means. The correlations pool changing forecasts and opponent mixes.
- **Scenario H.** Fitting a popularity gradient is legitimate sensitivity analysis. It builds a strong advantage for volume-based selection into truth, then uses the same page to justify that assumption. The twelve thin decks supply just 315 matches. Moreover, the emulated page leader is 0.60282, approximately the 87th percentile of H and the median of G. The reported calibration comparison mixes estimators.
- **Floor readings.** Worse-than-random in H is robust within that generator. The corrected paired regret difference is 0.0249, Monte Carlo SE 0.0016. Other scenarios establish sensitivity to the gradient. Common-opponent restriction changes regret modestly. The reported optimism also compares restricted minima against broader truth sets, conflating omitted opponents with estimation error.
- **Performance readings.** The optimism figures and threshold ordering reproduce conditionally. They combine selection, prior approximation and model misspecification. The 100–199 subgroup does not identify Necro Storm’s bias. G illustrates selection risk, without establishing the real leader’s lack of advantage.

## Omitted analyses

- **001/002:** Faithful historical-prior generation, separate coverage and cell-threshold effects, matched-estimator calibration, independently estimated popularity gradients, selection versus fixed-deck bias, and actual published-interval coverage.
- **005:** Dependence-aware resolving power, meaningful equivalence margins, genuine row-only comparisons and uncertainty by support stratum.
- **006:** Decision-level comparisons across methods on identical covered cases, with origin-specific forecasts, opponent mix, pilot/event concentration and unavailable outcomes accounted for.
- **008:** Frozen-versus-current label crosswalk, matched-event and additional-event decomposition, source-specific uncertainty and sensitivity to missing classifications.

## Finding statuses

| Finding | Status | Severity | Reason |
|---|---|---|---|
| METH-001 | Supported | Major | Sparse-evidence preference is established. Its actual harm and the mechanism behind alternative rules remain uncertain. |
| METH-002 | Supported in part | Major | Substantial selection risk appears across generators. The served leader’s actual optimism remains unidentified. |
| METH-005 | Supported in part | Major | Confirmation remains inconclusive and the standing comparison lacks simple baselines. Development distinguishes some methods. |
| METH-006 | Supported | Major | Cell scores and sparse follow-up cannot establish the two calls’ decision quality. |
| METH-008 | Supported | Major | The sealed population is demonstrably selected. Expanded retrospective evidence does not establish transportability. |

No repository changes remain. Two logs generated by the older `peeragent inbox` executable were moved into the authorized scratch directory. Verification completed without substantive blockers. The local operations status remains stale, with legality unavailable and nine pending release candidates.