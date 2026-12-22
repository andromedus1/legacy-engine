---
source_handle: mac1-field-arletti-online-polls
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2503.15395
provenance: source-direct
substrate_confidence: source-direct
---
# Arletti, Tanturri, Paccagnella (2025) — Making Online Polls More Accurate: Statistical Methods Explained (arXiv:2503.15395v1)

Read: abstract, introduction (selection bias), section 3 intro and 3.1 raking and 3.2 start of propensity-score adjustment (PDF pp.1-3, 6-8), section 6 limits and the start of section 7 (pp.13-15). Sections on propensity scoring detail, matching, modelling approaches (MRP) and code were not read.

## Summary
A tutorial review of adjustment methods for non-probability online samples, with election polling as the example: weighting (raking, propensity scores, matching), modelling (including multilevel regression and poststratification) and others, with a closing section on the assumptions all of them share.

## Key passages
- Weighting rationale: in probability sampling "observations in the sample are weighted by the inverse of their inclusion probability, which is known"; for non-random samples "the inclusion probabilities are not known, and are to be estimated", so weighting by raking, propensity scoring and matching is "resembling" that practice (Sec 3).
- Raking (Sec 3.1): "Iterative Proportional Fitting, or Raking (Deming and Stephan, 1940) is a weighting method which is used to weight a dataframe so that the X variables marginals match the corresponding population marginals." The goal: weights so "the weighted sums match known population totals from the census", sum_j w_j x_jp = T(X_p).
- Inputs: it "only requires the marginal distributions", "especially useful in the case where marginals totals only are available ... or in cases where the number of observations in each cell is small."
- Uncertainty: "a common practice is to use a bootstrap or similar resampling approaches (Kolenikov, 2010)."
- Limitations (Sec 3.1): raking "does not take into account possible higher level interactions between the raking variables"; "if the raking variables do not fully account for the inclusion probability, the method becomes inconsistent"; "the weights produced by raking can have very high (or very low) values, making the practice unreliable", with trimming offered as a remedy.
- Shared assumption (Sec 6): "All the models presented ... assume that the selection mechanism [is] entirely explained by the X covariates alone"; "there is abundant evidence that non-probability samples might suffer from non-ignorable selection, or in other words, that S is not only influenced by X alone but by the target variable Y as well", e.g. "respondents who vote for a candidate who is doing well might be more likely to answer a survey"; "there is lack of methods able to take into account such issue."
- Conclusion (Sec 7): "some selection mechanisms cannot be completely undone without stronger assumptions or knowledge on the sampling mechanism."
- Scope: election and opinion polling; no tournament, game or sport data.
