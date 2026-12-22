---
source_handle: mac1-field-chiba-brand-transitions
fetched: 2026-12-20
source_url: https://tsukuba.repo.nii.ac.jp/record/40366/files/PO_12-1-e0169981.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Chiba, Hino, Akaho, Murata (2017) — Time-Varying Transition Probability Matrix Estimation and Its Application to Brand Share Analysis (PLOS ONE 12(1):e0169981)

Read: abstract, introduction (PDF pp.1-3), the start of Materials and Methods, the Results and Discussion on estimated transition matrices (pp.7-10) and the conclusion. The linear-programming formulation (Eq. 1-7) was skimmed, not checked.

## Summary
Estimates, for each quarter, a matrix of switching probabilities among automobile manufacturers from quarterly sales-share vectors alone, by treating each share vector as the stationary distribution of a Markov chain and choosing, by linear programming, transition matrices that change little from one quarter to the next.

## Key passages
- Assumptions (Introduction): the normalised share vector at time t "is assumed to be the stationary distribution of the consumers on nodes", "p_t' G_t = p_t'"; "the transition probability varies at a slow pace"; and "the transition speed of the Markov chain induced by G_t is sufficiently fast". Total consumers are constant across the transition.
- Non-identifiability (Introduction): "Although it is impossible to uniquely determine the transition matrix from sales share data only, by making some natural assumptions on the transition matrix, we propose a method to estimate all of the transition matrices for every observation."
- Data: quarterly unit sales of automobile manufacturers, 2007-1Q to 2015-4Q (Materials).
- Solution: "The optimization problem (7) is solved by the simplex method using the solver for linear programming GLPK."
- Output handling: "we set elements of the estimated transition matrices below certain threshold to zero to remove minor edges for visualization purpose. The threshold used ... is 0.24."
- Validation by narrative: results are checked against known events, e.g. "In 2009, TOYOTA Group launched a massive recall and decreased its share to a large extent ... there is an arrow from TOYOTA Group to Others, which indicates the defection of customers"; conclusion: "we obtained reasonable and socially explainable results."
- Not in the paper (sections read): a comparison with an alternative or naive method, a held-out forecast of shares, any measure of error against true individual switching, or any application to games.
