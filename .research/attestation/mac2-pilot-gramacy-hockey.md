---
source_handle: mac2-pilot-gramacy-hockey
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1209.5026
provenance: source-direct
substrate_confidence: source-direct
---
# Gramacy, Jensen, Taddy — Estimating Player Contribution in Hockey with Regularized Logistic Regression (arXiv:1209.5026v2, 2013; JQAS)

Read from extracted text: abstract, introduction, the design-matrix and regularisation sections (pages 1-8 in the extract), and search of the remaining text for the cross-validation and salary passages. Appendices and the full-Bayes section were not read in detail.

## Summary
A logistic regression in which each goal is an observation, the response is home-versus-away scorer, and the covariates are indicators for the (about 1,500) players on the ice plus team terms; regularisation (ridge or lasso-type priors) makes the estimation feasible and gives conditional player effects rather than the marginal plus-minus.

## Key passages
- Abstract: plus-minus "measure[s] only the marginal effect of players, do[es] not account for sample size, and provide[s] a very noisy estimate"; the model asks "what does each player on the ice contribute, beyond aggregate team performance and other factors"; "Our results show that most players do not stand out as measurably strong (positive or negative) contributors."
- Introduction: plus-minus is "a marginal effect... an aggregate measure that averages over the contributions of opponents and teammates"; "players with limited ice-time will have high variance scores that soar or sink depending on a few chance plays."
- Design (Section 2): design matrix of dimension 18,154 goals by 1,497 columns, "more than 99% sparsity"; "only about 27K of the greater than one million possible player pairs" ever appear together; the design is "highly imbalanced"; less than 2% of shifts have a goal.
- Problems named: overfit and "multicollinearity, where groups of covariates are correlated with each other making it difficult to identify individual effects."
- Regularisation (Section 2.2): a prior with its mode at zero adds a penalty and shrinks coefficients; the authors favour an L1 (Laplace) prior so that effects are exactly zero absent strong evidence.
- Tuning: "CV works poorly in our setting of large, sparse, and imbalanced" design "where... there is often little overlap between nonzero covariates in the training and validation sets", so the penalty is chosen by other means (Section 3 on MAP estimation and prior sensitivity, Section 3.3).
