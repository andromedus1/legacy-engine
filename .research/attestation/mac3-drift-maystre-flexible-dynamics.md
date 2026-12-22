---
source_handle: mac3-drift-maystre-flexible-dynamics
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1903.07746
provenance: source-direct
substrate_confidence: source-direct
title: Maystre, Kristof, Grossglauser, Pairwise Comparisons with Flexible Time-Dynamics (KDD 2019; arXiv 1903.07746)
---

# Attestation: Maystre et al. — Gaussian-process time dynamics for paired comparisons

## Summary

Read from PDF text: abstract, introduction, sections 4 to 4.3 (datasets, methodology, Tables 2 to 5, Figures 4 and 5 captions); the inference algorithm (section 3) and appendices were not read except the hyperparameter table headers. The model replaces each competitor's static score with a continuous-time Gaussian process whose covariance function sets the dynamics; it is compared with a constant-score version of the same model, Elo and TrueSkill on four timestamped sports datasets.

## Key passages

- Abstract: "We apply our model to several historical databases of sports outcomes and find that our approach a) outperforms competing approaches in terms of predictive performance".
- Sec 4 methodology: "we partition every dataset into a training set containing the first 70% of the observations and a test set containing the remaining 30%, in chronological order"; hyperparameters (covariance functions and parameters, learning rates) selected "based on the training data only, by maximizing the log-marginal likelihood of Bayesian models and by minimizing the average leave-one-out log loss otherwise"; "In order to predict the outcome of an observation at time t*, we use all the data (in both training and test sets) up to the day preceding t*."
- Sec 4.1 definitions of the compared models: "Constant. The model of Section 2 with a constant covariance function. This model assumes that the scores do not vary over time." "Elo. The system used by the World Chess Federation. Time dynamics are a by-product of the update rule." "TrueSkill. ... Time dynamics are assumed to follow Brownian motion (akin to our Wiener kernel) and inference is done in a single pass over the data." "Ours ... We try multiple covariance functions and report the one that maximizes the log-marginal likelihood." The constant model uses all history to date; no fixed-length window or hard-cut baseline is included.
- Table 2 (datasets; columns printed "M, N"): ATP tennis 20,046 and 618,934 (1991-2017); NBA basketball 102 and 67,642 (1946-2018); World football 235 and 19,158 (1908-2018); ChessBase small 19,788 and 306,764 (1950-1980). The text of 4.3.1 calls a basketball subset "N = 6382, M = 32" for matches and teams, which indicates M is the number of competitors and N the number of matches {inferred: column meaning}.
- Table 3 (average log loss; accuracy): ATP tennis Constant 0.581 (0.689), Elo 0.563 (0.705), TrueSkill 0.563 (0.705), Ours 0.552 (0.714); NBA Constant 0.692 (0.536), Elo 0.634 (0.644), TrueSkill 0.634 (0.644), Ours 0.630 (0.645); World football Constant 0.929 (0.558), Elo 0.950 (0.551), TrueSkill 0.937 (0.554), Ours 0.926 (0.558); ChessBase small Constant 1.030 (0.478), Elo 1.035 (0.447), TrueSkill 1.030 (0.467), Ours 1.026 (0.474). Random baseline log loss 0.693 for two outcomes, 1.099 for three. Covariance chosen for "Ours": tennis Affine + Wiener; NBA and football Constant + Matern 1/2; chess Constant + Wiener.
- Text after Table 3: "Our model matches or outperforms other approaches in almost all cases"; "different datasets are best modeled by using different covariance functions". Sec 4.1 (Table 8 reference): fitted characteristic timescale of the dynamic component "1.75 and 7.47 years for basketball and tennis, respectively".
- Observed from the table: in World football and ChessBase small the gap between the constant model and the dynamic model is 0.003 and 0.004 in log loss, and the constant model's loss is lower than Elo's in both {inferred: from Table 3}.
- Sec 4.2.3: a model with a pair-specific interaction term beat Bradley-Terry, a "naive" per-pair estimator and the Blade-Chest model on two StarCraft datasets (no timestamps).
