---
source_handle: mac3-grain-masarotto-ranklasso
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1301.2954
provenance: source-direct
substrate_confidence: source-direct
title: The Ranking Lasso and its Application to Sport Tournaments (Masarotto and Varin; Annals of Applied Statistics 2012, 6(4); arXiv 1301.2954v1)
---

# Attestation: Masarotto and Varin — fused-lasso Bradley-Terry that groups teams of similar ability

## Summary

Text extracted from the PDF; read: abstract, introduction, NFL data description, section 4.1 (predictive performance), Table 3, section 5.1 (hockey) and its predictive paragraph. Algorithm and numerical sections not read in full. A lasso-type penalty on differences between team abilities forces teams with similar abilities into one group; compared with the unpenalised maximum-likelihood Bradley-Terry fit.

## Key passages

- Abstract: lasso-type procedure "that forces contestants with similar abilities to be classified into the same group. Benefits of the proposed method are easier interpretation of rankings and a significant improvement of the quality of predictions with respect to the standard maximum likelihood fitting."
- Data: NFL 2010-2011 regular season, 32 teams, 256 matches, 143 won by the home team (55.8%); NCAA College Hockey Men's Division I 2009-2010, 58 teams in six conferences, 1083 matches of which 125 ties (11.5%).
- Sec 4.1 protocol: repeated 100 times, "form the training set by random sampling without replacing half the matches in the season", fit on the training half, score the negative log-likelihood on the remaining matches. The split is random within one season, not forward in time.
- Sec 4.1 result (NFL): "the AIC selection improves on maximum likelihood of about 15% in mean and 19% in median, while BIC selection does slightly better with an improvement of 16% in mean and 20% in median." Table 3 (negative cross-validated log-likelihood): mean MLE 139.90, lasso-AIC 119.10, lasso-BIC 117.20, hybrid-AIC 135.20, hybrid-BIC 131.60; median 137.30, 111.70, 109.30, 131.90, 127.30; share of matches predicted better than a coin toss 0.59, 0.60, 0.58, 0.60, 0.60.
- "Predictions based on the hybrid ranking lasso, instead, are comparable to those based on maximum likelihood estimates with a very limited improvement." (the hybrid refits maximum likelihood within the groups found; the baseline "MLE" is the ordinary unpenalised Bradley-Terry fit with a home-field term.)
- Sec 4.1: "the percentage of matches which are predicted better than coin tossing is about 60% for all methods."
- Sec 5.1 (hockey): "The figure illustrates the outstanding predictive performance of the adaptive ranking lasso which largely outperforms predictions based on maximum likelihood. Different from the previously analyzed NFL example, the larger number of teams and the strong irregularity of the tournament makes more evident the usefulness of the grouping effect induced by the lasso." Shown in boxplots only; no table of numbers read.
