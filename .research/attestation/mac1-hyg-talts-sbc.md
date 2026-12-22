---
source_handle: mac1-hyg-talts-sbc
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1804.06788
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-talts-sbc

## Summary

Sections read: Abstract, Section 1 (introduction), Section 2 (the SBC condition), Section 3-4 (rank statistics, algorithm, cost), Section 7 (conclusion). Text extracted with pypdf (Talts, Betancourt, Simpson, Vehtari, Gelman). Experiments of Section 6 skimmed.

Simulation-based calibration draws parameters from the prior, simulates data, fits the algorithm, and checks that the rank of the true draw within the posterior sample is uniform; deviations flag implementation or algorithm errors. It requires a generative model, is expensive (many fits), and checks computation under the assumed model rather than the model's fit to real data.

## Key passages

- **Section 2.** 'SBC requires just one assumption: that we have a generative model for our data.'
- **Section 2 scope.** 'this calibration is limited exclusively to the computational aspect of our analysis. It offers no guarantee that the posterior will cover the ground truth for any single observation'; 'validating the model assumptions themselves requires a study of predictive performance, such as posterior predictive checks'.
- **Section 4 cost.** 'The downside of using SBC in practice is that it is expensive; instead of fitting a single observation we have to fit N simulated observations'; 'Even a few simulations are useful to catch gross problems'; examples used N = 10,000 or 1,000 replications and ran on clusters in at most a few hours.
- **Section 7.** Interpretation relies on visual histograms; global chi-squared uniformity tests 'did not perform particularly well'; autocorrelated MCMC draws require thinning.
