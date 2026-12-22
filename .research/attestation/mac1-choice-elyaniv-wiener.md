---
source_handle: mac1-choice-elyaniv-wiener
fetched: 2026-12-20
source_url: https://jmlr.org/papers/volume11/el-yaniv10a/el-yaniv10a.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# El-Yaniv and Wiener, On the Foundations of Noise-free Selective Classification (JMLR 11:1605-1641, 2010)

Sections read: abstract, 1 Introduction, 2 Preliminary definitions (definitions 1-2 and the learner-adversary game), 11 Concluding remarks. The technical sections (perfect learning, consistent selective strategy, bounds) were not read.

## Summary
Formalises classification with a reject option ("selective classification") and the trade-off between coverage (fraction of cases on which the classifier answers) and risk (error rate on the answered cases). Analysis is restricted to the noise-free "realizable" case in which a perfect hypothesis exists. Reject mechanisms in practice are mostly based on ambiguity or lack of confidence.

## Key passages
- Abstract: "The essence in selective classification is to trade-off classifier coverage for higher accuracy. We term this trade-off the risk-coverage (RC) trade-off."
- Definition 1: coverage is E[g(X)] for a selection function g; Definition 2: risk is the average loss on the accepted samples, E[loss * g(X)] / coverage.
- Intro: most prior work endowed a specific learner with a reject mechanism based on "ambiguity" or "(lack of) confidence" principles ("when confused or when in doubt, refuse to classify"); the authors are "not familiar with a thorough or conclusive discussions on the relative power of the numerous rejection mechanisms".
- Intro: roots in Chow (1957, 1970) for the case where distributions are fully known; applications named include medical diagnosis and bioinformatics.
- Section 2: positive results are pairs of bounds on risk and coverage that hold with probability 1 - delta; the guarantees are on a learner facing a distribution over a domain and a hypothesis class.
- Section 11: "not enough is known about selective classification in order to harness its power in a controlled, optimal way"; the analogue of perfect learning in the noisy (agnostic) setting is listed as an open question.
