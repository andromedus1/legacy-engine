---
source_handle: mac3-drift-vanrosmalen-historical-data
fetched: 2026-12-21
source_url: https://repub.eur.nl/pub/105305/REPUB_105305-OA.pdf
provenance: source-direct
substrate_confidence: source-direct
title: van Rosmalen, Dejardin, van Norden, Lowenberg, Lesaffre, Including historical data in the analysis of clinical trials: Is it worth the effort? (Stat. Methods Med. Res. 27(10):3167-3182, 2018; open-access author version)
---

# Attestation: van Rosmalen et al. — independent comparison of borrowing methods

## Summary

Read from PDF text: abstract, introduction, section 3.2 (power prior), the application summary, section 5 (simulation design and results, Tables 4 and 5), section 6 (discussion), section 7 (conclusions); the supplementary tables S1 to S5 are not in the fetched file. An independent comparison of Pocock's method, the power prior with fixed weight, the modified power prior (MPP), the meta-analytic-predictive (MAP) prior, its robust version, a test-then-pool method and the method of Murray et al. against "Current data" (no borrowing) and "Pooled data" analyses, on acute myeloid leukaemia trial data and in simulation.

## Key passages

- Abstract: "Methods that estimate parameters for the between-trial heterogeneity generally offer the best trade-off of power, precision and type I error rate, with the meta-analytic-predictive prior being the most promising method."
- Sec 5.1 design: Weibull survival data; 3 historical trials plus 1 current trial; 150 patients per arm per trial; 500 simulated data sets per scenario; six scenarios (Table 4): 1 no time trend, trial-effect SD 0.1; 2 time trend (hazard ratio 0.95 per trial), no adjustment; 3 same with trial number as a covariate; 4 no heterogeneity (SD 0); 5 moderate (SD 0.2); 6 large (SD 0.4). Outcomes: bias, posterior SD, RMSD, power and type I error from the 95% interval. A one-historical-trial variant was also run.
- Sec 5.2 / Table 5 (power, type I error): Scenario 1: Current data 0.690, 0.042; Pooled 0.842, 0.096; power prior with weight 0.5 0.836, 0.068; MAP 0.756, 0.030; robust MAP 0.744, 0.030. Scenario 5: Current 0.668, 0.040; Pooled 0.734, 0.254; power prior 0.742, 0.156; MPP 0.734, 0.076; MAP 0.714, 0.040. Scenario 6: Current 0.670, 0.048; Pooled 0.650, 0.542; power prior 0.646, 0.428; MPP 0.668, 0.102; MAP 0.682, 0.048; robust MAP 0.682, 0.048; test-then-pool 0.660, 0.050. The authors note the binomial interval half-width is about 2 to 3 percent for type I error and 4 percent for power.
- Sec 5.2: "in Scenarios 5 and 6 (with a moderate or large heterogeneity), only the MAP approach and the robust MAP approach outperform the 'Current data' analysis" (on RMSD). "all borrowing methods, except the TTP approach, yield a biased estimate of the treatment effect" in Scenario 2 (time trend); adjusting for the trend (Scenario 3) "eliminates most of this bias".
- Sec 6: "none of the methods showed adaptive borrowing in case of a time trend in the survival, suggesting that the methods are not robust to such biases in the historical data." The power prior and Pocock's method "do not provide adequate safeguards against large differences between trials" and have no adaptive borrowing because their discount parameter is set in advance.
- Sec 6: the MAP power gain "from 0.69 to 0.76 in Scenario 1 and from 0.67 to 0.71 in Scenario 5 corresponds with approximate reductions of the sample size of 14% and 10%, respectively. ... such sample size reductions are useful, they are not spectacular." A further caution: with fewer current controls it becomes harder "to detect whether the current data are in conflict with the historical data".
- Sec 6: older historical data are dangerous "in situations where the outcome improves over time"; "We therefore recommend to carefully check the data for any time trends in the outcome, especially when the historical data are not recent."
- Limits stated: one application; priors and settings taken from earlier literature without tuning; power prior, MPP and Murray et al. used the pooled historical trials; commensurate power prior not evaluated.
