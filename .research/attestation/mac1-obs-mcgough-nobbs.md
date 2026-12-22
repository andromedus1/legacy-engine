---
source_handle: mac1-obs-mcgough-nobbs
fetched: 2026-12-20
source_url: https://journals.plos.org/ploscompbiol/article/file?id=10.1371%2Fjournal.pcbi.1007735&type=printable
provenance: source-direct
substrate_confidence: source-direct
---
# McGough, Johansson, Lipsitch & Menzies 2020 — Nowcasting by Bayesian Smoothing: A flexible, generalizable model for real-time epidemic tracking (PLOS Computational Biology 16(4):e1007735)

Read from extracted text: abstract, results opening and comparison with the Höhle-an der Heiden method, the discussion, and parts of the methods (moving windows, metrics). The time-varying-delay simulation subsection and supplementary material were read only through the discussion's description of them.

## Summary
A Bayesian nowcasting model adding a first-order random-walk dependence between successive case counts to a delay-distribution model, tested on weekly dengue (Puerto Rico, 989 weeks) and influenza-like illness (US, 170 weeks) nowcasts scored against later data, and compared with the Höhle-an der Heiden "HH" method under stable and time-varying reporting delays.

## Key passages
- Abstract: "introducing a temporal relationship between cases considerably improves performance when the reporting delay distribution is time-varying, and we identify trade-offs in the role of moving windows to accurately capture changes in the delay."
- Evaluation (Results): logarithmic score (reported exponentiated), MAE, RMSE, relative RMSE and 95% prediction-interval coverage; 104-week and 27-week moving windows; windows of 5, 12 and 27 weeks were also applied.
- Comparison (Results): the HH approach "made predictions in only 55% of weeks in the dengue time series" because it makes no nowcast when no cases are initially reported; in the weeks both could predict, NobBS had rRMSE 0.464, mean score 0.274 and 95% interval coverage 0.85, versus HH rRMSE 1.24, score 0.161, coverage 0.90; "the HH approach led to more biased estimates and systematically overpredicted the number of cases".
- Discussion: for ILI in weeks both could forecast NobBS was "slightly less accurate" on point error (rRMSE worse by 19%) while its probabilistic score was more than ten times higher.
- Time-varying delays (Discussion): "when reporting delays are time-varying ... the NobBS approach is less accurate compared to its performance in a stable delay distribution, but still shows improvement over the HH approach"; the HH software's time-varying option "requires specifying the time at which the delay distribution is expected to change (the change-point), which is generally not known in real-time"; "empirical identification of a change point in real-time may be challenging or impossible in the context of nowcasting".
- Window trade-off (Discussion): "short windows improve the real-time characterization of the delay distribution but are susceptible to over-estimating that variability, potentially decreasing nowcast accuracy"; "the combination of shorter moving windows with rapid changes in cases reported produced large estimated variances, which often decreased the accuracy of nowcasts"; window size "is ultimately a choice by the modeler".
- Unresolved (Discussion): "The challenge that remains in all described approaches is the ability of the model to pick up on changes in the delay distribution that occur quickly".
- Software (abstract): "We present software implementing this new approach (R package 'NobBS') for widespread application and provide practical guidance on implementation."
