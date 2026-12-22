---
source_handle: mac2-cell-bda3-hierarchical-binomial
fetched: 2026-12-20
source_url: https://sites.stat.columbia.edu/gelman/book/BDA3.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Gelman, Carlin, Stern, Dunson, Vehtari, Rubin, Bayesian Data Analysis, third edition (electronic edition, errors fixed as of 20 February 2025), chapter 5 "Hierarchical models" sections 5.1-5.3 (book pages 101-113)

Sections read: 5.1 Constructing a parameterized prior distribution (rat-tumor example, estimating the prior from historical data, the problems with that approach), 5.2 Exchangeability and hierarchical models (including the hyperprior discussion), 5.3 Bayesian analysis of conjugate hierarchical models (beta-binomial full analysis, hyperprior choice, posterior simulation, Figure 5.4 and its commentary). Section 5.4 onward (normal model) was read only in its opening. A textbook treatment, not an evaluation study; the numbers are those of one example.

## Summary
Develops the binomial-with-beta-prior hierarchy in which many binomial proportions share a population distribution Beta(alpha, beta). Contrasts a point estimate of (alpha, beta) from the data (called "empirical Bayes" in the text) with a full Bayesian analysis that gives (alpha, beta) a hyperprior and averages over its posterior.

## Key passages
- Section 5.1: moment-matching the observed mean and standard deviation of 70 historical tumor rates (mean 0.136, sd 0.103) gives (alpha, beta) = (1.4, 8.6) and, for a new experiment with 4 of 14, a Beta(5.4, 18.6) posterior with mean 0.223 against the crude 4/14 = 0.286. The text calls this "not a Bayesian calculation" and "simply a starting point".
- Section 5.1: "a simple, although arbitrary, way of accounting for differences between the current and historical data is to inflate the historical variance. For the beta model, inflating the historical variance means decreasing (alpha + beta) while holding alpha/beta constant."
- Section 5.1, problems with estimating the prior from the same data: "the data would be used twice ... This would seem to cause us to overestimate our precision"; "using any point estimate for alpha and beta necessarily ignores some posterior uncertainty"; and the converse conceptual question of whether alpha and beta should be "estimated" at all.
- Section 5.1: the text prefers to avoid the term "empirical Bayes"; the point-estimate analysis "can be viewed as an approximation to the complete hierarchical Bayesian analysis". It also notes that two experiments with identical data (2 of 20) should be dependent in the posterior if a known value is learned for one: "omega26 and omega27 should be dependent in the posterior distribution, and they should not be analyzed separately".
- Section 5.2: hyperprior guidance: with an improper prior "we must be careful ... to check that the resulting posterior distribution is proper, and we should assess whether our conclusions are sensitive to this simplifying assumption"; one should "start with a simple, relatively noninformative, prior distribution on phi and seek to add more prior information if there remains too much variation in the posterior".
- Section 5.3: parameterise as the logit of the prior mean and log(alpha + beta), the "sample size" of the beta population distribution; a uniform prior on those transformed parameters gives an improper posterior; the diffuse choice p(alpha, beta) proportional to (alpha + beta)^(-5/2) is used; a vague but finite uniform range on a far-off scale "would not be an acceptable solution" because nearly all posterior mass would sit where alpha and beta are near infinity, i.e. a Beta with variance zero, "meaning that all the omega_j parameters would be essentially equal in the posterior distribution".
- Section 5.3 (J = 71 rat experiments): the crude estimate (1.4, 8.6) differs from the posterior mode (about (2.4, 14.0)); averaging over the grid accounts "for the posterior uncertainty in (alpha, beta), which is not captured in the point estimate".
- Section 5.3, Figure 5.4 text: "experiments with fewer observations are shrunk more and have higher posterior variances. The results are superficially similar to what would be obtained based on a point estimate of the hyperparameters, which makes sense in this example, because of the fairly large number of experiments. But key differences remain, notably that posterior variability is higher in the full Bayesian analysis, reflecting posterior uncertainty in the hyperparameters."
