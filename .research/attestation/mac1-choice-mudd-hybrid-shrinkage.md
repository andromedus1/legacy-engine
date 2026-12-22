---
source_handle: mac1-choice-mudd-hybrid-shrinkage
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2603.12867
provenance: source-direct
substrate_confidence: source-direct
---
# Mudd et al. (Meta Platforms), Breaking the Winner's Curse with Bayesian Hybrid Shrinkage (arXiv 2603.12867v1, March 2026)

Sections read: abstract, 1 Introduction, 2 Related Work, 4 Simulation studies (design and 4.1), 5 real-world evaluation (setup, Table 1, Figures 4-5 and text). Sections 3 (method derivation, theorems) and 6 not read. The authors are the developers of the proposed method; the real-data comparison is therefore not independent.

## Summary
Online experiments selected for launch tend to have upward-biased estimates. The paper proposes an empirical-Bayes estimator that adds an experiment-specific "local" shrinkage factor to global shrinkage, to be robust to a misspecified prior. Simulations vary prior misspecification (wrong mean, heavy tails, hidden selection); a real data set has paired replications.

## Key passages
- Intro: "The size of this selection bias typically scales directly with the magnitude of sampling variability and the decision threshold, and inversely with the true effect"; a pervasive problem "particularly in low-power regimes".
- Related work: "a common Bayesian view on the Winner's Curse ... is that no special adjustment for selection is needed since the posterior already reflects the observed data"; later research cited by the authors shows this "only holds under certain" assumptions. Global-shrinkage EB assumes exchangeability and can be "overly aggressive when heterogeneity exists".
- 4.1 (correct prior): face-value estimator is biased upward conditional on selection; the Bayesian global-shrinkage estimator "remains unbiased in expectation even when conditioning on selection"; the bias of face value grows as experiment power falls.
- Section 4 design: three misspecifications tested: wrong prior mean, heavy-tailed true effects, hidden selection on a correlated variable.
- Section 5: 167 experiments with about 940 units each and paired replication studies (the same treatment re-tested on a later sample) used as a "ground truth" proxy. Mean absolute error against the replication (x1000): face value 1.280, global shrinkage 1.121, hybrid shrinkage 1.012.
- Section 5 text: global shrinkage "shrinks 'winners' too strongly toward the global mean since it fails to account for experiment-level heterogeneity (i.e. heavy tails)".
