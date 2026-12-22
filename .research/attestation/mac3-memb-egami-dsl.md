---
source_handle: mac3-memb-egami-dsl
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2306.04746
provenance: source-direct
substrate_confidence: source-direct
title: Using Imperfect Surrogates for Downstream Inference: Design-based Supervised Learning for Social Science Applications of Large Language Models (Egami, Hinck, Stewart, Wei; NeurIPS 2023; arXiv 2306.04746v3)
---

# Attestation: Egami et al. — design-based supervised learning (DSL)

## Summary

Full main text read from the PDF (abstract, sections 1-6, Figures 1-3, Table 3). The supplement (proofs, simulation details, other datasets, the comparison to Wang et al. 2020) was not read. The paper concerns a surrogate label (for example from a language model or other classifier) used as the **outcome** of a downstream regression, and a correction using a small gold-standard sample drawn with a known probability. It is about outcome labels, not about a membership label used as a covariate or as the identity of a unit; transfer to the latter is an extension.

## Key passages

- Abstract (p1): "direct use of surrogate labels in downstream statistical analyses leads to substantial bias and invalid confidence intervals, even with high surrogate accuracy of 80-90%."
- Intro (p2): in a simulated example (Figure 1a, data-generating process "similar to" a logistic regression in Vansteelandt and Dukes 2022, described in the supplement), "even with surrogate accuracy of 90%, the bias is substantial and the coverage of a 95% confidence interval is only 40% in downstream regression."
- Definitions of the four estimators compared (Sec 3, pp5-6): Surrogate Only (SO) replaces Y by the surrogate Q and regresses, "consistent with valid confidence intervals only when measurement errors are random and mean-zero conditional on X"; Gold-Standard Only (GSO) uses only the expert-labelled documents with weights 1/pi; Supervised Learning (SL) fits a model of Y on (Q, W, X) from the gold-standard data, predicts for all documents and uses the predictions as the outcome ("consistent only when g ... is correctly specified"); DSL builds the pseudo-outcome Y~ = g_k(Q,W,X) + (R/pi)(Y - g_k(Q,W,X)) with K-fold cross-fitting (eq. 4; five splits in experiments, p8) and regresses it on X.
- Assumption 1 (p4): the gold-standard sampling probability pi(Q,W,X) is known and bounded away from zero, which "holds when the researcher directly controls the sampling design." Proposition 1 (p7): under Assumption 1 DSL coefficients are consistent and asymptotically normal "even when g is arbitrarily misspecified".
- Table 1 (p3): SO is marked not consistent and without coverage; GSO consistent, coverage, but not low RMSE; DSL consistent, coverage, RMSE marked "?" because "the relative order between SO, SL, and DSL depends on the amount of bias specific to applications."
- Sec 5 Congressional Bills experiment (p8, Fig 2-3): 10K documents, binary outcome (Macroeconomy topic) regressed on three legislator traits, 500 simulations per point, gold-standard size 100 to 1000; surrogate GPT-3 zero-shot accuracy 68% (balanced classes) and 90% (imbalanced). "only GSO and DSL perform well on bias and achieve nominal coverage. While SL is able to achieve better RMSE at these sample sizes, DSL achieves a 14% gain in RMSE over GSO (balanced condition) ... This increases to 31% in the five-shot results."
- Table 3 (p10), class prevalence on nine of the 17 datasets of Ziems et al., n = 100 gold labels, surrogate flan-ul2: for example Misinfo (2 categories, accuracy 77.6) bias x100 SO 9.0, GSO 0.0, SL 0.2, DSL 0.0, coverage SO 0.6%, DSL 96.2% (columns as printed: SO 0.6, GSO 94.8, SL 95.2, DSL 96.2); Toxicity (accuracy 56.6) SO bias 34.8, coverage SO 0.0; Emotion (6 categories, accuracy 70.3) SO bias 2.0, SO coverage 67.2, RMSE x100 SO 2.9 vs GSO 3.7 vs DSL 3.2. The Emotion row shows the surrogate-only RMSE lower than gold-only (2.9 vs 3.7) while its coverage is 67.2%.
- Discussion limitations (p10): "DSL is focused on a very specific setting: outcome variables used in a regression"; "we might use text as a predictor ... require individual document classifications, or have domain shift"; "DSL can be sensitive to the gold-standard being accurate"; "As SL explicitly targets RMSE, it may be the better option if that is the primary consideration. We often find that the RMSE tradeoff is small".
