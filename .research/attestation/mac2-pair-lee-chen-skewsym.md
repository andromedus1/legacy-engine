---
source_handle: mac2-pair-lee-chen-skewsym
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2501.07437
provenance: source-direct
substrate_confidence: source-direct
---
# Lee and Chen — Pairwise Comparisons without Stochastic Transitivity: Model, Theory and Applications (JMLR; arXiv:2501.07437v3, June 2026)

Sections read in extracted text: abstract, 1 Introduction, 2 (model), 3 (Assumptions 1-2, Theorems 3-4), 6 (data, tuning, evaluation, Table 1), start of 7 Discussion, Appendix A.1-A.2 (Assumptions 9-10, Theorems 11-12, Algorithm 4). Proofs not read.

## Summary
Pair probabilities pi_ij = g(m_ij) with M a skew-symmetric matrix of low (nuclear-norm bounded) complexity; estimated by constrained maximum likelihood (convex). Bradley-Terry is the special case m_ij = u_i - u_j. Evaluated on StarCraft II and ATP tennis against Bradley-Terry.

## Key passages
- Intro: earlier non-transitive models (Chen and Joachims 2016; Spearing et al. 2023) have non-convex objectives or heavy MCMC and "no theoretical results are established" for their estimators.
- Sec 3, Assumption 2: counts n_ij are independent Binomial(T, p_ij,n) with comparison rates between p_n and q_n, "p_n comparable to q_n" (roughly equal observation probability for all pairs) and p_n >= log(n)/n; the log(n)/n floor is where the comparison graph stays connected.
- Theorem 3: with probability at least 1 - kappa_1/n, (1/(n^2-n)) ||Pi-hat - Pi*||_F^2 <= kappa_2 C_n sqrt(1/(p_n n)); Theorem 4 gives a matching lower bound "for any algorithm", so the rate is minimax in this model.
- Sec 6.1: StarCraft II (Heart of the Swarm) training set 1,958 players, 1.9% of player pairs observed at least once, at most 30 matches per pair; ATP 2000-2018, 723 players, 6.4% of pairs observed, at most 23 matches per pair.
- Sec 6.2: 30% of matches held out for test; of the remaining 70%, 50% train and 20% validation; nuclear-norm bound tuned on validation over 20 grid values.
- Table 1: StarCraft II test log-likelihood -1,897,946 (proposed) vs -2,137,115 (Bradley-Terry), accuracy 0.766 vs 0.713; tennis log-likelihood -333,076 vs -322,483 and accuracy 0.652 vs 0.658, i.e. Bradley-Terry "marginally better" on tennis; authors attribute this to BT's smaller parameter space when transitivity largely holds. About 70% of triplets in the StarCraft fit violate stochastic transitivity.
- Appendix A.1: entrywise (max-norm) convergence needs a stronger set of conditions: Assumption 9 (exact rank 2K, an incoherence bound on the factor rows, singular values of order n with multiplicity two) and Assumption 10 (p_n of order at least n^{-1/3} log n). Theorem 11: with probability converging to 1, max-norm error of the refined estimate is at most kappa_7 n^{-1/4} p_n^{-3/4}, with absolute constants not given numerically. This is a bound on the largest entry error, not a per-entry interval.
- Appendix A.2, Theorem 12: the top-k set among a subset S of subjects, ranked by the average win probability against a uniformly drawn opponent from S, is consistently recovered when the separation between the k-th and (k+1)-th scores is at least 2 kappa_8 n^{-1/4} p_n^{-3/4}; S can be "the set of players participating in a particular competition".
