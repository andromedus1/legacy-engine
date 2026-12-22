---
source_handle: mac1-choice-brown-batting-text
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/0803.3697
provenance: source-direct
substrate_confidence: source-direct
---
# Brown (2008), In-season prediction of batting averages: a field test of empirical Bayes and Bayes methodologies (Annals of Applied Statistics 2(1):113-152) full text

Sections read: abstract, 1 Introduction (overview and ground rules), the error-measure definitions, Tables 2 and 3 with surrounding discussion, the limitations paragraph. The derivations of the individual predictors and the hitting-streak sections were not read.

## Summary
Uses 2005 major-league batting records for the first part of the season to predict batting averages for the rest of the season for every batter, comparing the naive predictor (the current average) with several empirical-Bayes and Bayes predictors, using a bias-corrected estimate of total squared prediction error. This is prediction for all players, not selection of a top player.

## Key passages
- Abstract: "In all situations the poorest performing choice is the naive predictor which directly uses the current average to predict the future average." A nonparametric EB procedure "performs particularly well in the basic analysis of the full data set, though less well with analyses involving more homogeneous subsets".
- Table 2 (all batters, half-season, error relative to naive = 1): group mean 0.852; EB(MM) 0.593; EB(ML) 0.902; nonparametric EB 0.508; harmonic prior 0.884; James-Stein 0.525. Text: EB(ML) and the formal-Bayes harmonic prior "mediocre".
- Table 3: nonpitchers: group mean 0.378, James-Stein 0.359; pitchers: group mean 0.127, James-Stein 0.164, nonparametric EB 0.212 (the simple group mean beats the more elaborate methods for pitchers).
- Ground rules: only the 2005 season, only monthly totals, split into pitchers and nonpitchers; the author states prior seasons could improve prediction but would add issues of whether ability is stable across seasons.
- The model of each batter as a binomial with a fixed latent ability is presented as accurate over periods of a month or longer within a season.
