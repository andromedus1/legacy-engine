---
source_handle: mac1-dval-trps
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1912.07364
provenance: source-direct
substrate_confidence: source-direct
title: Evaluating one-shot tournament predictions (Ekstrom, Van Eetvelde, Ley, Brefeld, arXiv v1)
---

# Attestation: Evaluating one-shot tournament predictions (Ekstrom, Van Eetvelde, Ley, Brefeld, arXiv v1)

## Summary

Read in full text from PDF (abstract, introduction, definition and examples of the Tournament Rank Probability Score, weighted version, simulations, ensemble use, 2018 FIFA World Cup application, discussion). A one-shot tournament prediction is a matrix of probabilities that each team ends in each rank, fixed before the event; the TRPS is the rank probability score computed on the cumulative rank distribution per team, averaged over teams. It handles partial rankings (rank classes such as 5th-8th), gives credit to near misses, and can be weighted to emphasise the top ranks. Simulations under a Bradley-Terry model across knockout, single and double round-robin formats with 8, 16 and 32 teams give the mean and standard deviation of TRPS for true-strength, flat and confident predictions and the probability the true-strength prediction beats each. Application: five predictions of the 2018 World Cup (one tournament).

## Key passages

- Abstract: 'The TRPS handles partial ranking of teams, gives credit to predictions that are only slightly wrong, and can be modified with weights to stress the importance of particular features of the tournament prediction.'
- Section 1: earlier evaluation by 'how well was the actual tournament winner ranked' is called overly simplistic; a prediction giving Germany 13.5% to win 'also reflects that Germany was predicted not to win the tournament with probability 86.5%'.
- Section 2.1 (eq. 2): TRPS = mean over teams of the mean over ranks r=1..R-1 of squared differences between the observed and predicted cumulative rank distributions; 'A perfect prediction will result in a TRPS of 0'. For flat predictions the TRPS 'converges to a level around 0.17' with unique ranks.
- Section 2.2, Example 1: confident prediction X1 scores 0 if right and 0.25 if teams 1 and 2 swap, 'so poor ... that it is worse than just random guessing' (flat = 0.219); X2, less confident, scores 0.213 in the swapped case.
- Section 2.2 Example 2: log loss 'obtained the same log loss as the completely flat prediction' for a prediction that put teams 1 and 2 at the top, because log loss is local.
- Section 3 / Table 1: knockout, 8 teams, sigma=1: true-strength TRPS 0.129 +/- 0.048 versus flat 0.18; P(true-strength beats flat) 0.85, and P(true-strength beats confident prediction)=1.00; 32 teams, sigma=1: 0.089 +/- 0.019, probability 0.96. 'The larger the number of rounds/ranks/teams, the better the TRPS is able to distinguish good predictions ... from flat predictions.'
- Section 3: 'the confident predictions based on ranks fare remarkably bad in knockout tournaments when the variance of the team strengths is low ... Making confident (but wrong) predictions has a price!' and 'the primary purpose of the TRPS is to compare different predictions for one tournament rather than compare a single prediction across different tournaments.'
- Section 5 / Table 2 (2018 World Cup, 32 teams, one tournament): TRPS flat 0.120, Ekstrom Skellam 0.086, Ekstrom Elo 0.101, Groll 2018 0.089, Groll 2019 0.090; 'the log loss swaps the order of the two best predictions'; the updated 2019 model scored 'slightly worse than the original ... although the differences are negligible'.
- Section 4: ensemble weights fitted on one earlier tournament 'may be overfitted'; using several prior tournaments 'will reduce the risk of overfitting since the number of weights will remain constant'.
