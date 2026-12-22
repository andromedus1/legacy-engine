---
source_handle: mac1-choice-cms-plugin
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2204.11748
provenance: source-direct
substrate_confidence: source-direct
---
# Christensen, Moon, Schorfheide, Optimal Decision Rules when Payoffs are Partially Identified (arXiv 2204.11748v4, 18 Dec 2025)

Sections read: abstract, 1 Introduction (with footnotes 1-3), 2.2 oracle decision (linear social-welfare loss), the statement of the optimality results and Corollary 1 and the Jensen's-inequality treatment-assignment example in section 4 (located by text search, read in context), 8 Conclusion. Proofs, the empirical applications in sections 2.4 and 6, and appendices were not read.

## Summary
A decision maker chooses from a discrete set when payoffs depend on a partially identified parameter theta and a point-identified parameter mu that must be estimated. The proposed rule takes the maximum risk (or regret) of each choice over the identified set, averages it over a bootstrap distribution of the estimate of mu (or a posterior, or quasi-posterior), and picks the choice with smallest average maximum risk. The authors prove this is asymptotically optimal and that decision rules not asymptotically equivalent to it are sub-optimal. A "plug-in" rule, which inserts the estimate of mu into the rule that would be optimal if mu were known, is optimal when risk is a fully differentiable (smooth) function of mu, and can be sub-optimal when the risk is only directionally differentiable (non-smooth, as with bounds involving maxima or minima).

## Key passages
- Intro: "Our optimal decision is then simply to choose whatever choice has smallest average maximum risk." Called a bootstrap decision when averaged over a bootstrap distribution, a Bayes decision over a posterior, a quasi-Bayes decision over a quasi-posterior. Footnote 1: "These are not Bayes decision rules in the usual sense, but rather hybrid Bayes-minimax rules".
- Intro: usual Bayes rules need a credible subjective prior and the decision depends on it; with partial identification the prior for theta is not updated by the data, so the dependence persists asymptotically. The proposed rules need only a prior for mu, and the bootstrap version needs none. Minimax rules are often not computable except under strong assumptions.
- Intro: "It follows that 'plug-in' rules, which plug an efficient estimator mu-hat into the oracle decision rule if mu were known, can perform sub-optimally." Footnote 2: Manski calls plug-in "as-if" optimization; Manski (2021, 2023) "shows in numerical experiments that plug-in rules may perform poorly under finite-sample minimax regret criteria."
- Footnote 3: bounds are non-smooth functions of mu, which breaks the delta-method equivalence "between plug-in rules, which depend on b(mu-hat), and optimal rules, which depend on the average of b(.) across a bootstrap or posterior distribution."
- Section 2.2: for treatment choice, "it is common to derive treatment rules under a utilitarian social welfare function that is linear in the target population's ATE", written as loss l(d, theta) = -d*theta; minimized by treating when theta >= 0.
- Section 4.3 and Corollary 1: if R(d, mu) is fully differentiable at mu0 for all d, directional derivatives are linear and E*[R-dot(Z* + Z)|Z] = R-dot(Z); "the plug-in and Bayes rules are asymptotically equivalent, and therefore optimal"; consistent with Hirano and Porter (2009) for smooth welfare contrasts and a regularly estimable point-identified parameter. "If R(d, mu) is only directionally differentiable at mu0, then R-dot is not linear and the above reasoning no longer applies"; if equivalence fails, plug-in is sub-optimal.
- Section 4 example (treatment assignment): by Jensen's inequality the probability that the averaged rule recommends treatment exceeds the probability that the plug-in rule does (E*[max(Z1*+Z1, Z2*+Z2)|Z] + Z3 >= 0 versus max(Z1,Z2) + Z3 >= 0), so "the Bayes rule recommends treatment more aggressively" and asymptotic equivalence fails.
- Intro: in the empirical illustration (a job-training adoption decision) "our optimal decision produces different treatment recommendations than the plug-in rule for some sub-populations."
- The results are asymptotic and for a decision with parameters of fixed dimension; the paper says finite-sample optimal rules are intractable in realistic settings.
