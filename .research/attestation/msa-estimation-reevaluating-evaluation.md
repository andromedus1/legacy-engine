---
source_handle: msa-estimation-reevaluating-evaluation
fetched: 2026-12-19
source_url: https://ar5iv.labs.arxiv.org/html/1806.02643
provenance: source-direct
substrate_confidence: search-summary
---
# Re-evaluating Evaluation (Balduzzi et al., arXiv 1806.02643)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Elo assumes transitive skill; in rock-paper-scissors all three get the same Elo rating and Elo predicts 50% for every pair (Sec. 1, 2.1). Win-loss data stored as antisymmetric logit matrix; Hodge decomposition splits it into transitive (gradient; potentials = ratings) and cyclic (rotation) parts (Sec. 2.2, 3.1). Proposition 3: Elo is essentially a uniform average in logit space, correct only if the cyclic component is zero. Proposes multidimensional Elo (mElo2k, low-rank cyclic term) and Nash averaging (rank by payoff against maximum-entropy Nash equilibrium of the meta-game; invariant to redundant copies of agents; Sec. 4.1, Prop 4, Example 1).
## Inputs / uncertainty
Input: matrix of pairwise win probabilities estimated from match frequencies, converted to logits. The paper does not model sampling uncertainty or give confidence intervals; Theorem 1 (P2) bounds Nash error by max-norm error of the matrix; Nash equilibria can jump discontinuously under small perturbations (Example 2, Sec. 4.1).
## Limitations stated (Sec. 5, 4.1)
Garbage in/garbage out; removes user control over weighting; Nash is adversarial; mElo2 evaluated on only eight Go algorithms (Sec. 3.2).
