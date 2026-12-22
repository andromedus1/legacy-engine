---
source_handle: msa-gapchoice-kallus-zhou-cr
fetched: 2026-12-20
source_url: https://arxiv.org/abs/2002.04518
provenance: source-direct
substrate_confidence: search-summary
title: Confounding-Robust Policy Evaluation in Infinite-Horizon Reinforcement Learning
---

# Attestation: Confounding-Robust Policy Evaluation in Infinite-Horizon Reinforcement Learning

## Summary

Kallus & Zhou (arXiv 2002.04518; NeurIPS 2020), 'Confounding-Robust Policy Evaluation in Infinite-Horizon Reinforcement Learning'. Read only the arXiv abstract page via WebFetch (paraphrase). Offline evaluation of a policy's value from logged data when unobserved confounding makes the value non-identified; computes bounds under a sensitivity model.

## Key passages

- Extract: 'the value of a new policy cannot be determined exactly' when unobserved variables influence both actions and outcomes; authors compute sharp bounds on policy value using data from a confounded behaviour policy under a sensitivity model.
- Extract: bounds proven to converge to the sharp bounds as confounded data grows; set membership is a linear program but the support function is a hard nonconvex problem approximated by projected gradient descent; demonstrated empirically (gridworld per search summary).
- Extract: confounding assumed stationary or baseline.
