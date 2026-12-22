---
source_handle: msa-gapchoice-cms-partial-id
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2204.11748
provenance: source-direct
substrate_confidence: source-direct
title: Optimal Decision Rules when Payoffs are Partially Identified
---

# Attestation: Optimal Decision Rules when Payoffs are Partially Identified

## Summary

Christensen, Moon, Schorfheide (arXiv 2204.11748v4, Dec 2025): optimal statistical decision rules for discrete choice when payoffs depend on a partially identified parameter theta and a point-identified mu restricts theta. Read abstract, introduction and early framing; applications and proofs not read. Combines minimax over the identified set with average (bootstrap / posterior) risk over mu; notes plug-in rules can be sub-optimal; records the standard criticism of Bayes decisions (prior must be elicited, prior for theta is not updated by data).

## Key passages

- Abstract: 'Our notion of optimality combines a minimax approach to handle the ambiguity from partial identification of theta given mu with an average risk minimization approach for mu.'
- Intro: 'The decision maker therefore confronts both ambiguity (the payoff distribution is not point-identified) and statistical uncertainty (mu must be estimated from the data).'
- Intro: 'our optimal decision is then simply to choose whatever choice has smallest average maximum risk' (bootstrap decision / Bayes decision / quasi-Bayes decision).
- Intro: 'plug-in rules, which plug an efficient estimator of mu into the oracle decision rule if mu were known, can perform sub-optimally.' Manski (2021, 2023) 'shows in numerical experiments that plug-in rules may perform poorly under finite-sample minimax regret criteria.'
- Intro: 'A common criticism of Bayes decisions ... is that they are only justified if one can elicit a credible subjective prior ... the problem is more severe under the latter because the prior for theta is not updated by the data ... even asymptotically, the decision will depend on the prior for theta.'
- Intro: empirical application to job-training adoption 'produces different treatment recommendations than the plug-in rule for some sub-populations.'
