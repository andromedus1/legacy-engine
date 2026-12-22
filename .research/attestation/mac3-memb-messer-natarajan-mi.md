---
source_handle: mac3-memb-messer-natarajan-mi
fetched: 2026-12-21
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2630183/
provenance: source-direct
substrate_confidence: source-direct
title: Maximum likelihood, multiple imputation and regression calibration for measurement error adjustment (Messer and Natarajan; Statistics in Medicine 2008; 27(30):6332-6350; author manuscript PMC2630183)
---

# Attestation: Messer and Natarajan — ML, multiple imputation and regression calibration for a mismeasured exposure

## Summary

Read from the PMC author-manuscript HTML (extracted to text): summary, introduction, simulation set-up, Tables I-III (relative RMSE, internal and external design bias and SD), and the discussion of results. Not read: the derivations of the likelihood approximations and the later application sections. The exposure is a continuous variable measured with normal error in a logistic regression (main study plus validation sub-study), so this is not a categorical-label setting; it is recorded here because it compares three correction families on the same simulated data, with measured bias and RMSE.
## Key passages

- Summary: "with large measurement error or large enough sample sizes, ML performs as well or better than MI and RC. However, for smaller measurement error and small sample sizes, either ML or RC may have the advantage. Interestingly, in most cases the relative advantage of RC versus ML was determined by the relative variance rather than bias of the estimators."
- Design (Sec 3): "1000 datasets, each of size 500" from a logistic model with two mismeasured exposures and one error-free covariate; "The size of the validation set was always 250, i.e., 50% of the entire sample"; 5 parameter settings (Table I) varying the measurement-error SD (1 or 3), the correlation among covariates and the effect size (beta1 = 1 or 3); m = 5 imputations.
- Table I (relative RMSE of RC and MI to ML, internal design, beta1): Model 1 MI 0.99, RC 1.01; Model 2 0.99, 1.01; Model 3 1.02, 1.10; Model 4 1.00, 1.11; Model 5 (extreme: beta1 = 3, error SD 3, covariate correlation 0.7) MI 1.15, RC 1.28. External design RC relative RMSE: 1.03, 1.48, 0.72, 0.71, 3.89 for Models 1-5.
- Text on Model 5, internal design: "the downward bias in MI for estimating the true beta1 = 3 was 8% (100*0.241/3) compared to 3% for ML (100*0.096/3), leading to a 15% increase in MSE for MI compared to ML". In the internal design for Models 1-4 "MI and ML estimators had similar MSEs".
- External design (Table III): a naive imputation that draws the missing exposure from the conditional distribution given only the surrogate "is easily programmed but as expected performs poorly" and is "biased towards zero" (bias on beta1 for Models 1-5: -0.948, -0.91, -0.667, -0.571, -2.861 as printed); the authors explain "the missing X's should be imputed from X|Y~, W; by using X|W extra noise has been introduced which is independent of Y. Rather than adjusting for measurement error, further measurement error has been introduced". External-design ML and RC have large SDs (for example beta1 SD 1.37 and 1.43 in Model 1 against 0.184 for complete data).
