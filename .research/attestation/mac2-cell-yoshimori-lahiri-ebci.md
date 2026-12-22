---
source_handle: mac2-cell-yoshimori-lahiri-ebci
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1407.0158
provenance: source-direct
substrate_confidence: source-direct
---
# Yoshimori and Lahiri, A Second-Order Efficient Empirical Bayes Confidence Interval (Annals of Statistics 42(4):1233-1261, 2014; arXiv:1407.0158v2)

Sections read: the introduction (history of empirical-Bayes interval proposals), the setup of the simulation study (section 4) with Tables 1 and 2, and the concluding discussion of the parametric bootstrap. The asymptotic theory and proofs were skimmed only. Normal Fay-Herriot (area-level) model with known sampling variances; the proposed interval is the authors' own.

## Summary
Reviews and compares empirical-Bayes confidence intervals for small-area means in the Fay-Herriot model, whose "coverage" is the joint distribution of data and area effects with fixed hyperparameters. Documents that the plain Cox-type interval, which plugs an estimate of the between-area variance A into the Bayesian credible interval, has coverage error of order 1/m, and compares corrections (Morris's variance adjustment, parametric bootstrap, higher-order calibration, the authors' adjusted-likelihood method) in a simulation with m = 15 areas.

## Key passages
- Introduction: the Bayesian credible interval with known hyperparameters "cuts down the length of the direct confidence interval ... while maintaining the exact coverage" under the joint distribution; "The maximum benefit ... is achieved when B_i is close to 1, that is, when the prior variance A is much smaller than the sampling variances D_i."
- Introduction: the Cox (1975) interval, which plugs in the estimated hyper-parameters, "introduces a coverage error of the order O(m^-1), not accurate enough in most small area applications"; one may argue it undercovers "because it does not incorporate uncertainty due to estimation of the regression coefficients beta and prior variance A".
- Introduction: Morris (1983a) added uncertainty from estimating the model parameters, but Basu, Ghosh and Mukerjee (2003) "showed that the coverage error of the empirical Bayes confidence interval proposed by Morris (1983a) remains O(m^-1)"; Diao et al. (2014) showed the same order for intervals centred on an EB estimator with a second-order-unbiased MSE estimate; "Yoshimori (2014) observed poor finite sample performance of such empirical Bayes confidence intervals."
- Introduction: Laird and Louis (1987) proposed a parametric-bootstrap prediction interval for the Cox model, but "the order of their coverage error has not been studied analytically"; Carlin and Louis (1996, p. 98) proposed another prediction interval whose coverage error was calibrated by Basu et al.
- Section 4.1, Table 1 (m = 15 areas in five groups, A = 1, nominal 95%): Cox-type intervals covered 88.3%-93.8% with the Wang-Fuller estimator of A, 88.1%-93.1% with REML, and 93.7%-94.8% with the Li-Lahiri estimator (the text notes that the Wang-Fuller and Li-Lahiri estimators are strictly positive, unlike REML); the parametric bootstrap interval (B = 6000) covered 94.6%-95.1%; the authors' intervals covered 95.0%-95.9%; the direct interval 94.8%-95.2% but with lengths up to 7.8 (versus 3.3-4.3) in the group with sampling variance 4.0. The EB intervals were shorter than the direct ones.
- Section 4.2, Table 2: for a single area with high leverage and large sampling variance (D1 = 10), the Cox-type intervals covered only 78.1% (WF), 85.3% (REML) and 88.0%; the parametric bootstrap 94.7%; the authors' intervals 98.0%-98.3% at lengths 6.9-8.1 versus 12.4 for the direct interval.
- Conclusion: "choices of the estimator of A and the bootstrap replication B appear to be important"; the authors had to limit the simulation to m = 15 "to limit the computing time"; a large-scale evaluation of the parametric-bootstrap interval needs "an efficient computer program". Results are for the Fay-Herriot model; "It is not clear at this time how the results will extend to a general class of small area models".
