---
source_handle: msa-gapchoice-augrc-eval
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2407.01032
provenance: source-direct
substrate_confidence: source-direct
title: Overcoming Common Flaws in the Evaluation of Selective Classification Systems
---

# Attestation: Overcoming Common Flaws in the Evaluation of Selective Classification Systems

## Summary

Traub et al., NeurIPS 2024 (arXiv 2407.01032): 'Overcoming Common Flaws in the Evaluation of Selective Classification Systems'. Read abstract, introduction and Figure 1 text; later sections not read in detail. Defines selective-classification components (classifier, confidence scoring function, rejection threshold), risk and coverage; argues AURC (area under risk-coverage curve) fails to aggregate working-point risk meaningfully; proposes AUGRC (generalized risk) and a benchmark of 6 datasets and 13 confidence scoring functions where metric rankings change on 5 of 6 datasets.

## Key passages

- Abstract: 'We propose the Area under the Generalized Risk Coverage curve (AUGRC) ... can be directly interpreted as the average risk of undetected failures.'
- Abstract: 'substantially changes metric rankings on 5 out of the 6 data sets.'
- Intro: 'Risk expresses the classifier's error potential and is typically measured by its misclassification rate. Coverage, on the other hand, indicates the proportion of instances where the model makes a prediction rather than rejecting it.'
- Intro: AURC 'is the most prevalent' multi-threshold metric 'However, we demonstrate in this work that AURC has significant limitations as it fails to adequately translate the risk from specific working points into a meaningful aggregated evaluation score.'
- Intro: SC is 'typically achieved through three key components: a classifier ..., a confidence scoring function (CSF) ..., and a rejection threshold tau'
