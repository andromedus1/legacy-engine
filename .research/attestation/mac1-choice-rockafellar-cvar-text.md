---
source_handle: mac1-choice-rockafellar-cvar-text
fetched: 2026-12-20
source_url: https://sites.math.washington.edu/~rtr/papers/rtr179-CVaR1.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Rockafellar and Uryasev, Optimization of Conditional Value-at-Risk (Journal of Risk, 1999 manuscript, full-text PDF)

Sections read: abstract, 1 Introduction, opening of 2 Description of the approach. The proofs, the numerical case studies and the later sections were not read.

## Summary
Defines value-at-risk (VaR) and conditional value-at-risk (CVaR) at a probability level beta, argues CVaR has better mathematical properties, and gives a technique to optimize CVaR while calculating VaR; with a finite set of scenarios the problem can reduce to linear programming.

## Key passages
- "the beta-VaR of a portfolio is the lowest amount alpha such that, with probability beta, the loss will not exceed alpha, whereas the beta-CVaR is the conditional expectation of losses above that amount alpha." Common beta values 0.90, 0.95, 0.99. VaR is never more than CVaR.
- VaR "has undesirable mathematical characteristics such as a lack of subadditivity and convexity", is difficult to optimize from scenarios and can have multiple local extrema; CVaR is coherent (convex, positively homogeneous, monotonic).
- "In cases where the uncertainty is modeled by scenarios and a finite family of scenarios is selected as an approximation, the problem to be solved can even reduce to linear programming."
- The inputs are a loss function f(x, y) of decision x and random vector y with a distribution (or scenario sample); the tail fraction 1 - beta is chosen by the user. The paper says the methodology "can be applied also to the optimization of percentiles in contexts outside of finance."
