---
source_handle: mac2-cell-efron-tweedie-selection
fetched: 2026-12-20
source_url: https://efron.ckirby.su.domains/papers/2011TweediesFormula.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Efron, Tweedie's Formula and Selection Bias (Stanford technical report; published in JASA 106(496), 2011)

Sections read: abstract, 1 Introduction, 3 (simulation, Figure 4, link to James-Stein), 4 Empirical Bayes Information (with Table 1 and surrounding text), 5 Relevance (opening and closing remarks). Sections 6-7 (false discovery rates, remarks) were not read in detail. Normal observations with known variance; the paper does not treat binomial data.

## Summary
Treats the case where attention is on the extremes of many noisy estimates (the m largest z_i out of N). Raw extremes overestimate their own means ("selection bias", "winner's curse"). Tweedie's formula E{mu | z} = z + sigma^2 * l'(z), with the marginal density estimated from all N observations, gives an empirical-Bayes correction. Examines its efficiency by simulation and via "empirical Bayes information".

## Key passages
- Abstract and Section 1: "The largest few of the z_i's are likely to substantially overestimate their corresponding mu_i's"; the corrected estimates are exact-Bayes in the oracle case, since "Bayes rule is immune to selection bias" (citing Senn 2008, Dawid 1994); the proposal is to treat the estimated version as cured of selection bias, with "Evidence both pro and con, but more pro".
- Section 3 simulation (N = 1000, exponential prior, 20 largest and 20 smallest z in each of 100 datasets): the empirical-Bayes bias correction "was quite effective in both groups, the corrected differences being much more closely centered around zero", and was not more variable.
- Section 3: with a normal prior the estimator reduces almost to James-Stein, in which 1/V is replaced by (N-2)/sum z^2.
- Section 4: the correction term is itself estimated from the other N-1 observations; "As N increases ... taking us from the MLE at N = 1 to the true Bayes estimate at N = infinity." Table 1 (root mean square regret relative to the true Bayes estimator): at the 0.9 quantile of z even N = 125 gives rms regret 0.24 against posterior sd 0.92; at the 0.999 quantile (z0 = 7.23) regret is 4.89 at N = 125, 3.53 at N = 500 and 1.48 at N = 1000 against a posterior sd of 1.01, "instabilities in the natural spline estimates of l'(z) at the extreme right, where data is sparse".
- Section 4: the empirical-Bayes information per other observation is low near the tails (I = 0.092 at z0 = 4 versus 0.22 for James-Stein with a normal-theory prior).
- Section 5: the method assumes one knows which other cases are relevant to each mu_i; relevance adjustments help, but "The choice of rho(x0, x) ... is more likely to be exploratory than principled".
