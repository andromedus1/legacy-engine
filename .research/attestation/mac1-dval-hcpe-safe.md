---
source_handle: mac1-dval-hcpe-safe
fetched: 2026-12-20
source_url: https://people.cs.umass.edu/~pthomas/papers/Thomas2015b.pdf
provenance: source-direct
substrate_confidence: source-direct
title: High Confidence Policy Improvement (Thomas, Theocharous, Ghavamzadeh, ICML 2015)
---

# Attestation: High Confidence Policy Improvement (Thomas, Theocharous, Ghavamzadeh, ICML 2015)

## Summary

Read the abstract, introduction, section 2 on high-confidence off-policy evaluation (concentration-inequality, Student t and BCa-bootstrap lower bounds), problem formulation and the start of the case studies. A batch method that returns a changed policy only when an importance-sampling-based lower bound on its performance exceeds a user-set baseline with confidence 1-delta; otherwise the baseline policy is kept. Data needs are the stated cost: the guarantees 'tend to require more data'. In Mountain Car the concentration-inequality version needed about 900 trajectories to change the policy, fewer with k-fold, and the bootstrap version as few as 50.

## Key passages

- Abstract: 'The user may select any performance lower-bound, rho-, and confidence level, delta, and our algorithm will ensure that the probability that it returns a policy with performance below rho- is at most delta.'
- Section 1: 'The primary drawbacks of our algorithms are their high computational complexity and that, in order to provide their guarantees, they tend to require more data to produce a policy improvement than ordinary RL algorithms.'
- Section 2.3: the concentration-inequality approach 'introduces no false assumptions' but 'tends to be overly conservative'; the Student t approach assumes normality, yet 'the importance weighted returns often come from distributions with heavy upper tails ... which can make the t-test overly conservative even for seemingly large data sets'.
- Section 2.5: the BCa bootstrap bound 'can correct for the heavy tails' but 'for some distributions the lower-bounds produced by BCa may have error rates larger than delta'.
- Section 6 (Mountain Car): the CI approach 'is able to produce safe policy improvement using 900 trajectories'; using k-fold 'reduces this to only 400 trajectories'; BCa approaches 'are able to provide high-confidence guarantees of improvement with as few as 50 trajectories.'
- Section 6: the baseline bound rho- was set to an empirical estimate of the initial policy's performance with delta = 0.05; the paper notes that reusing test data to pick candidates can bias the safety test (the DAEDALUS variants).
