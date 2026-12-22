---
source_handle: mac2-cell-gu-koenker-invidious
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2012.12550
provenance: source-direct
substrate_confidence: source-direct
---
# Gu and Koenker, Invidious Comparisons: Ranking and Selection as Compound Decisions (Econometrica 91(1):1-41, 2023; arXiv:2012.12550v3, 15 Sept 2021)

Sections read: abstract, 1 Introduction (full), 2 (opening and the posterior-mean formula), 3 and 3.1 (opening: ranking by posterior tail probability versus posterior mean), and the closing passages of the simulation and the dialysis-centre application where selection error rates are discussed. The NPMLE computation, the heterogeneous-variance sections and the appendices were not read. Gaussian measurements with known variances.

## Summary
Frames "select the best k of n units from noisy measurements" as a compound decision problem. Compares ranking by raw estimates, by linear (James-Stein) shrinkage, by posterior means under a nonparametric prior, and by posterior tail probabilities, with controls on the number selected and the false-discovery proportion among those selected.

## Key passages
- Introduction: "there is something inherently futile about many ranking and selection problems as intimated by our title"; for the top ten percent of Gaussian latent quality, "even oracle decision rules that incorporate complete knowledge of the precise distributional features of the problem may not be able [to] achieve better than about even odds that selected individuals have latent ability above the selection thresholds when measurement error is comparable in magnitude to Gaussian variability in latent ability". Linear shrinkage "can improve performance considerably over naive maximum likelihood (fixed effects) procedures, and some further improvement is possible by carefully tailoring the decision rules for tail probability loss".
- Introduction: Bahadur (1950) showed that, among rules treating units alike, among "impartial decision rules" (permutation-equivariant rules), selecting only the population with the largest sample mean was uniformly optimal for choosing the best of several Gaussian populations with common variance under a weighted-regret loss.
- Introduction: the compound-decision approach differs from confidence-set approaches for rankings (Mogstad et al. 2020) and from interval constructions for the top-ranked (Andrews, Kitagawa, McCloskey; Guo and He); the paper focuses on decision rules that control expected selected count and false-discovery proportion.
- Section 2: the Bayes posterior-mean rule is Tweedie's formula, delta(y) = y + f'(y)/f(y); with a Gaussian prior it reduces to linear Stein-type shrinkage.
- Section 3: "A second natural inclination might be to compute posterior means ... rank them and select the alpha best, but we will see that this too may be questionable"; ranking by posterior tail probability P(theta >= theta_alpha | y) is the natural alternative and is interpretable as a local false-discovery rate.
- Section 7: in a teacher value-added simulation of 10,000 units, "When FDR is constrained to 5%, even the Oracle is only able to select about half of the deserving individuals"; tail-probability ranking is preferred to posterior-mean ranking at the oracle level; only the oracle rules reliably meet the capacity and FDR constraints, so power comparisons of feasible rules need caution.
- Section 8: estimating the false-discovery rate of selection rules in the dialysis application requires an estimate of the latent distribution, and "reflects the considerable uncertainty associated with the selected set".
