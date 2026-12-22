---
source_handle: mac3-grain-poli-origami
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2303.17062
provenance: source-direct
substrate_confidence: source-direct
title: Ideal Abstractions for Decision-Focused Learning (Poli, Massaroli, Ermon, Wilder, Horvitz; AISTATS 2023; arXiv 2303.17062)
---

# Attestation: Poli et al. — fold the outcome space by decision loss (ORIGAMI)

## Summary

Text extracted from the PDF; read: abstract, introduction, section 3-4 (folding, H-entropy, Propositions), section 5.1 wildfire experiment with Table 5.1, the start of 5.2. Appendix proofs skimmed. A method that merges outcome classes whose merging loses least decision-relevant information, then trains the predictor on the merged outcome space.

## Key passages

- Abstract: "a coarser output would often suffice for downstream decision-making"; "Developers often hand-engineer abstractions of the output space ... it is unclear how the choice of output space for a model impacts its usefulness in downstream decision-making"; "learning in the abstracted outcome space requires less data, leading to a net improvement in decision quality".
- Proposition 1 (p6): "partitioning the support of p raises the optimal lower bound decision loss"; with a weighted-sum set extension "prop. 1 holds with equality: H-entropy is preserved" (as stated in the remark).
- Sec 5.1: wildfire task: 1600 locations (40 by 40 grid), three management strategies, decision loss crafted "based on insights provided by (Group, 1996)"; footnote: the loss "serves as a proxy for expert decision losses and is not meant to be optimal".
- Table 5.1: decision loss (lower better): random action 0.820; direct policy 0.731; location predict 0.723 (prediction accuracy 0); ORIGAMI with 5 sets 0.707 (set accuracy 67.4); ORIGAMI with 10 sets 0.701 (54.2). Text: "Location predict fails to correctly predict any wildfire location during testing, suggesting generalization at the fine-grained scale with the amount of data available is not possible."
- Sec 5.2: active learning on CIFAR100, ViT ensemble of 3; acquisition by sampling from the top ORIGAMI set against random and "worst-n class" acquisition (results table not read).
