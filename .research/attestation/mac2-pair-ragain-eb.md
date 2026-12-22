---
source_handle: mac2-pair-ragain-eb
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1807.09236
provenance: source-direct
substrate_confidence: source-direct
---
# Ragain, Peysakhovich, Ugander — Improving pairwise comparison models using Empirical Bayes shrinkage (arXiv:1807.09236)

Sections read in extracted text: abstract, 1 Introduction, 4.3 (which bootstrap), 5.1-5.2 (simulation and NFL/NBA out-of-sample), Figure 1 table. Sections on survey data (5.3 on) skimmed.

## Summary
Shrinks the parameters of a one-strength-per-unit conditional multinomial logit (Bradley-Terry-type) model toward a common value in a James-Stein manner, with a covariance matrix of the estimates (Fisher information or bootstrap) that reflects pairwise uncertainty and how pairs get compared.

## Key passages
- Abstract: "standard comparison models such as the conditional multinomial logit model are only models of conditional outcomes (who wins) and not of comparisons themselves (who competes). As such, different models of the comparison process lead to different shrinkage estimators."
- Intro: in the NFL "we can be relatively sure how to rank two teams within one conference because we have seen many games within that conference. However, we may at the same time be quite uncertain about the outcome when the two teams are in different conferences".
- Sec 5.2: NFL 2016 (256 games, 32 teams) and NBA 2016 (1,260 games, 30 teams); 2-fold cross-validation, predicting win percentage of one half from the other. MSE improvement over MLE with the parametric block bootstrap: 16.8% (NFL), 8.8% (NBA); Fisher-information versions 11.1% and 15.5% (NFL), 5.2% (NBA). Non-blocked non-parametric bootstraps give only 0.9% on NFL because they "[are] unable to find the variance when the data is as sparse as the NFL2016 dataset".
- Sec 5.2 on matchups: shrinkage helps on pairs played once; for NBA with 42 games per team in training "gains of less than 1% on matchup MSE".
- The model shrunk is a one-strength model; the paper does not fit a pair-interaction model.
