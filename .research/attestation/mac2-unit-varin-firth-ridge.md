---
source_handle: mac2-unit-varin-firth-ridge
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2406.09597
provenance: source-direct
substrate_confidence: source-direct
title: Tractable Ridge Regression for Paired Comparisons (Varin and Firth; arXiv 2406.09597v2)
---

# Attestation: Varin and Firth — pairwise empirical Bayes ridge for paired comparisons

## Summary

Full text read from PDF (abstract, sections 1–6, simulation design and results, Premier League application). The model is Pr(i beats j) = F(mu_i - mu_j) with a logistic F (Bradley-Terry) or normal F (Thurstone-Mosteller). The ridge penalty lambda on the strengths is tuned by a "pairwise empirical Bayes" method: a composite likelihood over pairs of comparisons that share one item, giving a closed-form estimate through a Kendall-tau-type count of concordant versus discordant couples, with a Laplace-style small-sample adjustment. It is compared with maximum likelihood (MLE), bias-reduced MLE (Firth) and cross-validated ridge, in simulation and on 28 seasons of English Premier League football.

## Key passages

- Sec 1 (p1-2): the MLE of mu_i "diverges if item i wins all of its comparisons or loses them all"; bias-reduced MLE gives finite estimates; ridge/Bayesian penalties are other routes.
- Sec 2 (p2): ridge penalty equals a zero-mean normal prior on strengths, "purely a working assumption"; cross-validation for lambda needs splits that respect balancing structure (e.g. whole rounds), which "can often be difficult to identify" without such structure.
- Sec 3.1 (p3-4): lambda is estimated from the count c of concordant and d of discordant couples of comparisons sharing an item: tau-hat = (c - d)/(c + d), adjusted to (c - d)/(c + d + 2p) in sparse data (one imaginary concordant and one discordant couple per item); no model refitting is needed.
- Sec 4.1 (p5-7): 120 simulation scenarios (20, 40, 60 items; incomplete double round-robins with 20%, 30%, 40%, 50% or 80% of comparisons for training); "The predictive performance of maximum likelihood estimation is completely unsatisfactory when the training set is small and the number of items is 20, with its average logarithmic skill scores being worse than the naive forecast"; bias-reduced MLE is better but still below the naive forecast with small training sets and small lambda; pairwise empirical Bayes "uniformly" best; cross-validated ridge results "almost everywhere visually indistinguishable" from the adjusted pairwise empirical Bayes. An extreme setting with 20 items and about 4 comparisons per item (about 10% of the tournament) is described as one where pairwise empirical Bayes still did relatively well and MLE fell far below zero skill.
- Sec 4.2 (p8): heavier-tailed (Student t, 3 and 8 degrees of freedom) true strengths made little difference.
- Sec 5 (p8-9): 10,640 Premier League matches over 28 seasons, models trained on the first 10 to 30 match-weeks; the model with draws and a home effect; pairwise empirical Bayes better than bias-reduced MLE better than MLE in every comparison, MLE "very often" worse than the naive forecast at weeks 10 and 15. The authors state that dynamic models (state-space, exponential smoothing, time-weighted likelihood, kernel smoothing) would be more appropriate for sequential next-week prediction.
- The reference "naive forecast" in both settings is a forecast using only the marginal rate of home wins/draws/away wins (no team information).
