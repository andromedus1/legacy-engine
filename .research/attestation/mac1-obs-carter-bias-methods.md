---
source_handle: mac1-obs-carter-bias-methods
fetched: 2026-12-20
source_url: https://osf.io/9h3nu/download
provenance: source-direct
substrate_confidence: source-direct
---
# Carter, Schönbrodt, Gervais & Hilgard — Correcting for bias in psychology: A comparison of meta-analytic methods (PsyArXiv preprint text, 2017 version; the journal version appeared in Advances in Methods and Practices in Psychological Science 2019 and may differ)

Read from extracted text: abstract, simulation design (Table 1 and surrounding text), the 3PSM description, the QRP-effects discussion and the Discussion with recommendations. Results figures and the per-condition supplementary tables were not read.

## Summary
Simulation with known truth of seven bias-handling methods (random-effects meta-analysis, trim-and-fill, WAAP-WLS, PET-PEESE, p-curve, p-uniform and the three-parameter selection model 3PSM) across 432 crossed conditions of true effect, heterogeneity, number of studies, publication bias and questionable research practices.

## Key passages
- Abstract: "Our results clearly indicated that no single meta-analytic method consistently outperformed all others. Therefore, we recommend that meta-analysts in psychology focus on sensitivity analyses—that is, report on a variety of methods, consider the conditions under which these methods fail ... and then report how conclusions might change".
- Design (Table 1 and text): true effect 0, 0.2, 0.5, 0.8; heterogeneity tau 0, 0.2, 0.4; k = 10, 30, 60, 100 studies; publication bias none, medium, strong; QRP environment none, medium, high; "432 unique combinations", 1,000 simulated meta-analyses each.
- 3PSM description: parameters are the average effect, heterogeneity, and "the probability p1 that a non-significant effect enters the literature", a step function with one cutpoint at one-tailed p = .025; maximum likelihood; "If no p-value is present in one of the bins, the probability p1 cannot be estimated"; the package then uses a plug-in value of .01.
- Convergence: "3PSM returned an estimate in 91.5% of all simulated data-sets. Estimation mostly failed at k = 100, δ = 0.2 and at least medium publication bias and/or QRPs." Trim-and-fill returned a valid estimate in 95%.
- Naive estimator under selection (Discussion): random-effects meta-analysis, trim-and-fill and WAAP-WLS "showed alarmingly high false-positive rates ... and overestimation ... in the face of publication bias in combination with a zero or small true effect size"; under moderate publication bias adding QRPs raised random-effects bias from 0.14 to 0.31.
- Corrections can overcorrect: "3PSM could underestimate δ = 0.5 as being as little as d = 0.31, and loss of power could reach 32 percentage points" under QRPs; PET-PEESE "frequently mistake[s] null effects for significant negative effects (up to 62% ...)".
- 3PSM versus PET-PEESE: "3PSM almost always outperformed PET-PEESE"; both "suffered from low power at smaller sample sizes, higher heterogeneity".
- Recommendation 3: adjustments such as PET-PEESE, p-curve/p-uniform and 3PSM "are often inefficient and individual estimates may be poor, even if they are unbiased in the long run."
- Recommendation 4: "Take steps to ensure the completeness and transparency of the original literature. An ounce of registered report is worth a pound of p-curve."
- Generalisation limit: results "specific to the way we simulated QRPs".
