---
source_handle: mac1-dval-augrc-full
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2407.01032
provenance: source-direct
substrate_confidence: source-direct
title: Overcoming Common Flaws in the Evaluation of Selective Classification Systems (Traub et al., NeurIPS 2024) - deeper read
---

# Attestation: Overcoming Common Flaws in the Evaluation of Selective Classification Systems (Traub et al., NeurIPS 2024) - deeper read

## Summary

Read sections 1-5 in full text from PDF, including the requirements R1-R5, the critique of AURC, e-AURC, NLL/Brier, AUROC-f and other multi-threshold metrics, the definition of generalized risk and AUGRC, the identity linking AUGRC to accuracy and AUROC-f, and the benchmark method (500 bootstrap samples, Wilcoxon signed-rank tests with Holm correction). Distinguishes working-point evaluation (selective risk at a chosen coverage) from multi-threshold evaluation (area under the risk-coverage curve). Argues AURC over-weights high-confidence failures and can improve when accuracy and ranking quality both worsen. All evidence is from image and medical classification benchmarks with a fixed test set; the paper notes the benchmark is limited.

## Key passages

- Abstract: 'we define 5 requirements for multi-threshold metrics in selective classification regarding task alignment, interpretability, and flexibility, and show how current approaches fail to meet them ... AUGRC ... can be directly interpreted as the average risk of undetected failures.'
- Section 2.1: selective risk (risk among accepted predictions) 'communicates the risk of a silent failure for a specific prediction ... that has been accepted' at a pre-defined threshold; section 2.2: generalized risk is the joint probability P(failure, accept), averaged over all N, so rejected cases count as non-failures.
- Section 2.4: for AURC 'the Selective Risk is not suitable for aggregation over rejection thresholds ... leading to an excessive over-weighting of high-confidence failures in AURC and in return to breaching the requirements of monotonicity (R2) and ranking interpretability (R3).'
- Section 2.4: proper scoring rules (NLL, Brier) 'jointly assess ranking and calibration of scores, which dilutes the focus on ranking quality in the context of SC' and 'are not applicable to CSFs beyond those that are directly based on the classifier output'.
- Figure 2 toy example (20 predictions): CSF-3 has lower accuracy (0.8 vs 0.9) and lower AUROC-f (0.44 vs 0.5) than CSF-1 yet a better AURC (169 vs 205, x1000 scale) while AUGRC orders them correctly (110 vs 50).
- Section 3 eq. 7: AUGRC = (1 - AUROC_f) * acc * (1 - acc) + 0.5 * (1 - acc)^2, bounded to [0, 1/2]; a random confidence score gives AUROC_f = 1/2.
- Section 4.1: 'AUGRC induces changes in the top-3 methods (out of 13) on 5 out of 6 datasets'; stability checked with 500 bootstrap samples of the test set and one-sided Wilcoxon tests with Holm correction at a 5% family-wise level.
- Figure 4 (CIFAR-10): the AURC favours a method with lower accuracy (0.946 vs 0.950); the cause is a handful of high-confidence failures whose images 'exhibit high label ambiguity or are incorrectly labeled'. Section 5: for specific applications 'a partial AUGRC may be considered'; the relation between confidence ranking and calibration is left as future work.
