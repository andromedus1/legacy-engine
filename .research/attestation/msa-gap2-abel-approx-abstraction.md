---
source_handle: msa-gap2-abel-approx-abstraction
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1701.04113
provenance: source-direct
substrate_confidence: source-direct
---

Abel, Hershkowitz, Littman, 'Near Optimal Behavior via Approximate State Abstraction' (arXiv 1701.04113; earlier version ICML 2016). Sections read: Abstract, 1 Introduction, 5.1 Main Result (Theorem 1), 8 Conclusion.

## Key passages

- Abstract: 'exact abstractions, which treat only fully-identical situations as equivalent, fail to present opportunities for abstraction in environments where no two situations are exactly alike'; approximate abstractions 'treat nearly-identical situations as equivalent'; guarantees for four types.
- Intro: exact abstractions 'aggregate states with equal values of particular quantities, for example, optimal Q-values'; four approximate types aggregate on similar optimal Q-values, similarity of rewards and transitions (model), Boltzmann distribution over optimal Q-values, multinomial distribution over optimal Q-values.
- Theorem 1: suboptimality of the abstract MDP's optimal policy applied to the ground MDP is bounded polynomially in epsilon (2*epsilon*eta); the bound is 'meaningless' once it exceeds the maximum possible value.
- Intro: exact abstractions 'often require solving for optimal behavior, thereby defeating the purpose of abstraction'.
- Conclusion: sufficient, not proven necessary, conditions; empirical demonstration on MDPs. No competitive-game metagame application.
