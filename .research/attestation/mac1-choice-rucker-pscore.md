---
source_handle: mac1-choice-rucker-pscore
fetched: 2026-12-20
source_url: https://bmcmedresmethodol.biomedcentral.com/track/pdf/10.1186/s12874-015-0060-8
provenance: source-direct
substrate_confidence: source-direct
---
# Rucker and Schwarzer, Ranking treatments in frequentist network meta-analysis works without resampling methods (BMC Med Res Methodol 15:58, 2015)

Sections read: abstract, background, the two-treatment derivation and fictitious example, the multi-treatment example discussion (diabetes case), conclusions. The depression case study and appendix proofs only skimmed.

## Summary
Defines the P-score, a frequentist analogue of SUCRA (surface under the cumulative ranking curve; the mean of probabilities of being better than each competitor), computed from point estimates and standard errors. Shows with worked examples that rankings by probability of being better follow the point estimates, only partly adjusting for precision.

## Key passages
- Abstract: "neither SUCRA nor P-score offer a major advantage compared to looking at credible or confidence intervals"; rankings "mostly follow that of the point estimates, but take precision into account."
- Two-treatment normal case: P(mu_A > mu_B) = Phi((mu_A-hat - mu_B-hat)/sqrt(var_A + var_B)), so it exceeds 0.5 "if and only if mu_A-hat > mu_B-hat, independently of" the variances: "the treatment with the greater point estimate wins, regardless of the variances."
- Fictitious example: A has mean 0.5 and variance 4, B has mean 0 and variance 1; A's 95% credible interval (-3.42 to 4.42) covers B's (-1.96 to 1.96); A has a high probability of unfavourable effects below -2 that are unlikely under B, yet P(A better than B) = Phi(0.5/sqrt(5)) = 0.59, so A is "thought better".
- Diabetes example: pioglitazone has higher probability of being best (23%) than metformin (15%) "due to its slightly better point estimate, in spite of its clearly lower precision", but metformin has the greater probability (67% vs 64%) of being among the best three.
- Background: authors note previous work found it "not sufficient and can be misleading to solely look at the probability of being best, as it does not take uncertainty into account."
- Conclusions: simply ranking by SUCRA or P-score "has no major advantage compared to ranking treatments by their point estimates"; always present credible or confidence intervals (a forest plot).
