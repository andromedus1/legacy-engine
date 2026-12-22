---
source_handle: mac3-memb-gao-zhou-dawid-skene
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1310.5764
provenance: source-direct
substrate_confidence: source-direct
title: Minimax Optimal Convergence Rates for Estimating Ground Truth from Crowdsourced Labels (Gao and Zhou; arXiv 1310.5764v6, 30 May 2016)
---

# Attestation: Gao and Zhou — Dawid-Skene estimator against majority voting

## Summary

Read from the PDF text: abstract, introduction, problem set-up (Sec 2.1), the comparison with majority voting (Sec 4, all of 4.1 and 4.2 setup). The convergence-rate theorems (Sec 3) and the appendix proofs were not read; only their headline statements as quoted in Sec 4. Setting: m items with binary true labels, n workers each labelling every item, Dawid-Skene "one-coin" model (each worker has a single accuracy p_i, independent of the item). Theoretical examples, not empirical measurements.

## Key passages

- Abstract: the paper proves convergence rates of a projected EM algorithm for the Dawid-Skene estimator, shows the exponent is optimal, and gives "a comparative study with majority voting illustrates both advantages and pitfalls of the Dawid-Skene estimator."
- Sec 4 (p11): "A significant feature of majority voting is that it is not derived from a specific model, while Dawid-Skene estimator is derived from a particular model assumption. We expect that majority voting is more robust to model misspecification, but is inferior to Dawid-Skene estimator when the model is well-specified."
- Sec 4.1 (pp11-12), well-specified: only ceil(n*delta) of n workers are experts (ability 1), the rest spammers (ability 1/2). Theorem 4.1: majority-vote expected error rate goes to 0 when delta is in (1/2, 1), equals Phi(-1) + o(1) at delta = 1/2, and is 1/2 + o(1) when delta is in (0, 1/2): "majority voting is consistent if and only if delta > 1/2. When delta < 1/2, majority voting behaves like random guess." The Dawid-Skene error is bounded by exp(-C n delta) with high probability for large n and m.
- Sec 4.2 (p12), misspecified: two item types and two worker groups, each group expert on one item type (probability of a correct label 4/5) and at chance (1/2) on the other. The text states majority voting "is quite robust to the model assumption" and Dawid-Skene "is inferior because it puts most weights on workers who are experts only in one type of the item and thus fails to correctly labels the other type."
