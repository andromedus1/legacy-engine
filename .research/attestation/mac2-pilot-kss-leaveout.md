---
source_handle: mac2-pilot-kss-leaveout
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1806.01494
provenance: source-direct
substrate_confidence: source-direct
---
# Kline, Saggio, Sølvsten — Leave-out estimation of variance components (arXiv:1806.01494v2, 26 Aug 2019; published Econometrica 88(5))

Read from extracted full text: abstract, introduction (pp.2-4), Section 8 application opening, sample construction, variance decompositions and multiple-period discussion (pp.30-35). The theory sections and appendices were not read.

## Summary
Proposes a leave-out estimator of variance components (quadratic forms) in linear models with many regressors and unrestricted heteroscedasticity, and applies it to the two-way fixed-effects worker-and-firm wage model (AKM) on Italian social security records, contrasting it with the plug-in estimator and a homoscedasticity-only correction.

## Key passages
- Abstract: plug-in methods "exhibit first-order biases"; in the Italian records the leave-out estimates of the variance decomposition "yield substantially different conclusions regarding the relative contribution of workers, firms, and worker-firm sorting to wage inequality than conventional methods"; Monte Carlo shows "clear evidence of non-normality emerging when worker mobility between blocks of firms is limited."
- Introduction (p.3): non-normal limiting distribution arises in a two-way fixed effects model "when there are 'bottlenecks' in the mobility network", for example when mobility follows "a stochastic block model with limited mobility between blocks"; the proposed confidence interval inverts a minimum-distance test and is valid uniformly in the weakly identified nuisance parameters.
- Section 8 opening (p.30): plug-in AKM decompositions "typically attribute 15%-25% of overall wage variance to variability in firm fixed effects" (attributed to Card et al. 2018).
- Section 8.3 (pp.32-34), pooled leave-one-out connected set: plug-in firm-effect variance about 20% of total wage variance; homoscedastic correction reduces it about 18%; leave-out estimate about 13% (homoscedastic correction 16%). Person-effect variance, plug-in 66%-88% of total wage variance depending on sample; leave-out 50% to 80%.
- Section 8.3: plug-in worker-firm covariance is negative in both age-restricted samples; leave-out gives correlations 0.21 (younger), 0.27 (older), 0.28 (pooled) — a sign reversal from mild negative assortative matching to positive.
- Section 8.3: plug-in suggested firm-effect variance greater among older than younger workers; leave-out finds the opposite pattern.
- Section 8.3: leave-one-out versus leave-two-out connected sets: negligible differences in firm-effect variance for pooled and younger samples; among older workers about 11% lower in the leave-two-out sample, with the text noting this may be sampling variation. Correlation among older workers 0.27 vs 0.18.
- Section 8.4 (pp.34-35): extending to longer panels adds observations that "will tend to reduce the bias in the plug-in estimator", but serial correlation and drifting effects complicate the target.
- Data (Section 8.1): Veneto Worker History, 1984-2001, publicly available.
