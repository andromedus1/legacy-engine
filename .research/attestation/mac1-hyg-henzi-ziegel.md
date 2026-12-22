---
source_handle: mac1-hyg-henzi-ziegel
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2103.08402
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-henzi-ziegel

## Summary

Sections read: Abstract, Section 1 (introduction, including the optional-stopping simulation claims and the power caveat), Section 3 (e-value construction, Propositions 3.x), Section 4 simulation text on optional stopping and rejection rates. Text extracted with pypdf (Henzi and Ziegel, v3 July 2022). The precipitation case study was read only in summary.

Constructs e-values for comparing two probability forecasts of binary events under a proper scoring rule (for example the Brier score), valid in finite samples without assumptions on the data-generating process and valid under optional stopping, with forecast lag h. Shows classical tests overreject under optional stopping and states that e-values pay for validity with lower power.

## Key passages

- **Abstract.** The e-values 'are valid in finite samples without any assumptions on the data generating processes. They also allow optional stopping'.
- **Section 1, size of classical tests under optional stopping.** 'commonly used tests for forecast superiority at the level of 0.05 may yield rejection rates of up to 0.15 under optional stopping'; in the simulation 'the rejection rate of the t-test amounts to 0.12 for T = 600 and optional stops at times 150, 300 and 450'.
- **Section 1, price of validity.** 'The advantages of e-values for forecast comparison ... come at a price, namely, lower power ... However, in the case study in this article, p-values from classical tests and e-values lead to qualitatively the same results.'
- **Section 1, existing tests.** Diebold-Mariano and Giacomini-White tests 'are all only asymptotically valid, and the underlying assumptions are often difficult or impossible to verify'; variance-estimator choice 'may have a dramatic impact on the test validity'.
- **Section 4.** The e-value tests the null that one forecast does not dominate; optional stopping at the threshold 1/alpha = 20 is 'always a more powerful but valid strategy compared to the e-value at the final time'; a misspecified alternative gives clearly lower power; the t-test 'generally achieves a higher power than the e-values'.
