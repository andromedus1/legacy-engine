---
source_handle: mac1-dval-walsh-betting
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2303.06021
provenance: source-direct
substrate_confidence: source-direct
title: Machine learning for sports betting: should model selection be based on accuracy or calibration? (Walsh & Joshi, arXiv v4)
---

# Attestation: Machine learning for sports betting: should model selection be based on accuracy or calibration? (Walsh & Joshi, arXiv v4)

## Summary

Read in full text from PDF (abstract, introduction, central hypothesis, experiment design, feature/model selection, betting experiments, results sections 8.1-8.3, discussion). Two betting systems share one strategy (bet every game where the model probability exceeds the bookmaker-implied probability) and differ only in how the SVM model was selected: lowest classwise expected calibration error (with a rule that at least 80% of probability bins be non-empty) versus highest accuracy. Trained on NBA seasons 2014/15-2017/18, evaluated by simulated betting over the single 2018/19 season using published Westgate closing moneyline odds. Calibration-selected system returned +32.45% (fixed $100 stakes) and +36.93% (eighth-Kelly); accuracy-selected +5.56% and -75.9%. The accuracy-selected model was marginally the more accurate (64.62% vs 64.27% over the season) and the calibration-selected the better calibrated (classwise-ECE 4.46% vs 5.03%). The authors state one season is the most obvious critique and that the 80% bin constraint was arbitrary.

## Key passages

- Abstract: 'using calibration, rather than accuracy, as the basis for model selection leads to greater returns, on average (return on investment of +34.69% versus -35.17%) and in the best case (+36.93% versus +5.56%).'
- Section 8 (data): training 2014/15-2015/16, validation 2016/17, test 2017/18, betting simulation on 2018/19 using 'publicly available closing moneyline odds ... published by Las Vegas sportsbook Westgate'.
- Table 4 (fixed betting): calibration-driven SVM final bankroll $13,244.51, ROI 32.45%; accuracy-driven SVM $10,556.29, ROI 5.56%. Table 5 (Kelly): $13,692.86, ROI 36.93% versus $2,409.66, ROI -75.9%.
- Section 8.3 / Table 6: both bet on about 88-90% of games (87.55% vs 89.89%); bets won 38.8% vs 38.46%; accuracy 64.27% (calibration-driven) vs 64.62% (accuracy-driven); classwise-ECE 4.46% vs 5.03%.
- Section 8.1: 'By the halfway-point of the season, the calibration-driven system was in the money ... while its accuracy-driven counterpart was down approximately 25%'; 'This difference disappeared in the second half of the season, when the systems appeared to consistently place almost identical bets.'
- Section 9 (critique): 'The most obvious is the use of a single season for the betting experiments, as no guarantee can be made that systems which were successful in this particular season would have been similarly profitable over other seasons.' Also: the 80%-non-empty-bins constraint 'was somewhat arbitrary'.
- Section 7: simplest possible strategy used so differences in ROI are not attributed to other factors such as strategy; rules were fixed $100 stakes and eighth-Kelly.
