---
source_handle: mac2-unit-kiraly-bt-elo
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1701.08055
provenance: source-direct
substrate_confidence: source-direct
title: Modelling Competitive Sports — Bradley-Terry-Elo Models for Supervised and On-Line Learning of Paired Competition Outcomes (Kiraly and Qian; arXiv 1701.08055v1)
---

# Attestation: Kiraly and Qian — Bradley-Terry-Elo models and structured log-odds on Premier League data

## Summary

Read from PDF: abstract, section 3.1 (Bradley-Terry-Elo limitations), section 5.2 (experimental protocol, tests of structured log-odds models against the Bradley-Terry-Elo model, batch learners with a head-to-head "VS" feature) and the findings summary start. Sections 4 (model derivation) and the appendices were not read in detail. Data: English Premier League 1993-94 to 2014-15, 8,524 matches; a test set of 2,048 matches; benchmark Bet365 odds.

## Key passages

- Abstract (p1): "the seminal Elo update still remains, after more than 50 years, a valuable baseline which is difficult to improve upon, though in its original form it is a heuristic".
- Sec 5.2.5 (p40-41): models compared: Bradley-Terry-Elo, a two-factor and a rank-four structured log-odds model (extra latent dimensions per team), a score-difference model, and a model with two promotion covariates. "The result also shows that adding more factors in the model does not significantly improve the performance. Neither two-factor model nor rank-four model outperforms the original Bradley-Terry-Elo model on the testing data set." One-sided p-values for the extra-factor models against Bradley-Terry-Elo are about 1; for the score-difference model 0.235; the promotion covariates helped significantly (p = 0.002).
- Table 4 (p42): mean out-of-sample log-likelihood: Bradley-Terry-Elo (two-stage training) -0.9854; two-factor -1.0058; rank-four -1.0295; Bet365 benchmark -0.9669; accuracy Bradley-Terry-Elo 52.40% (95% interval 50.23-54.56) versus Bet365 54.13%.
- Sec 5.2.6 (p43-45): batch learners given "VS" (the percentage of the last 3, 6 and 9 meetings between the same two teams that the home team won) as a feature alongside team identity: Table 8 accuracy 51.25% (GLM1) / 51.92% (GLM2) versus 50.05% / 50.67% with team identity only and 52.69% / 52.93% with a moving-average feature set; Table 9 mean log-loss -0.9969 (VS, GLM1) versus -1.0123 (team identity only) and -0.9797 (moving averages); Table 6: moving-average features beat the VS features at p = 0.044 (GLM1) and 0.004 (GLM2). "no model seems to outperform the state-of-the-art benchmark (betting odds)".
- Sec 3.1.4 (p16-17): limitations of the original models: no draws, binary outcome only (final scores ignored), few features.
