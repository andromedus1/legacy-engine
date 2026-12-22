---
source_handle: mac1-dval-dudik-dr
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1103.4601
provenance: source-direct
substrate_confidence: source-direct
title: Doubly Robust Policy Evaluation and Learning (Dudik, Langford, Li, ICML 2011)
---

# Attestation: Doubly Robust Policy Evaluation and Learning (Dudik, Langford, Li, ICML 2011)

## Summary

Read in full text from PDF (abstract, introduction, problem definition, bias and variance analysis, experiments on classification-as-bandit benchmarks). Setting: contextual bandit logs where only the reward of the chosen action is observed. Direct method (DM) fits a reward model; inverse propensity score (IPS) reweights by the estimated logging probabilities; doubly robust (DR) combines both so that the estimate is accurate if either the reward model or the logging-policy model is good. Theorems 1 and 2 give bias and variance; variance of IPS grows as the logging probability of the evaluated action gets small. Experiments use nine UCI classification datasets (sizes 214 to 20,000) turned into bandit data with uniformly random logging (known probability 1/k), plus a user-visit estimation task; DM shows large bias, IPS and DR are nearly unbiased with DR lower RMSE in most datasets.

## Key passages

- Abstract: 'The former [reward-model approaches] are plagued by a large bias whereas the latter [logging-policy approaches] have a large variance.' DR yields accurate estimates 'when we have either a good (but not necessarily consistent) model of rewards or a good ... model of past policy'.
- Section 2.1: 'IPS typically has a much larger variance, due to the range of the random variable increasing. The issue becomes more severe when p(a | x, h) gets smaller.'
- Section 2: 'Note that neither the distribution D nor the policy p is known.' Only the chosen action's reward is revealed; other rewards are not observed.
- Theorem 1: DR bias is the expectation of the product of the reward-model error and the propensity-model error; DM bias depends on the reward-model error alone, IPS bias on the propensity error alone.
- Section 4: DR variance has an 'importance weighting penalty' term proportional to (1-p)/p; the DM variance 'does not have terms depending either on the past policy or the randomness in the rewards' but its bias is 'typically much larger'.
- Section 5.1.2 / Table 2: bias (DM) 0.063-0.281 across nine datasets versus at most 0.007 for IPS and DR; RMSE for the 214-example glass dataset: IPS 0.194, DR 0.142, DM 0.147; for ecoli (336 examples): IPS 0.137, DR 0.101, DM 0.129.
- Section 5.1.1: logging policy in the benchmark experiments is uniform random, 'p(a | x) = 1/k and is assumed to be known'.
