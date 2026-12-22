---
source_handle: mac1-hyg-coroneo-iacone
fetched: 2026-12-20
source_url: https://www.york.ac.uk/media/economics/documents/discussionpapers/2015/1515.pdf
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-coroneo-iacone

## Summary

Sections read: Abstract, Section 1 (introduction), Section 2.1-2.2 (DM test and fixed-b asymptotics), Section 3 (Monte Carlo size and power, Tables 1-2, Figure 1 description). Text extracted with pypdf (Coroneo and Iacone, University of York Discussion Paper 15/15, September 2015).

Examines the Diebold-Mariano test in small samples (T = 40 and 120 simulated forecast-error series with moving-average structure) and proposes fixed-b and fixed-m asymptotics for its long-run variance, which restores close to correct size. Notes the original test can have large size distortions that can be misread as superior predictive ability.

## Key passages

- **Section 1.** 'the test can be subject to large size distortions in small samples, which can be spuriously interpreted as superior predictive ability for one forecast'; Harvey, Leybourne and Newbold (1997) proposed a modified statistic that 'alleviates the size distortion of the original test, even in presence of weak autocorrelation'.
- **Table 1 (standard asymptotics, nominal 5%, T = 40).** Empirical size with the original Diebold-Mariano long-run variance estimate: 0.077 (MA(1)), 0.099 (MA(2)), 0.124 (MA(3)), 0.157 (MA(4)), 0.196 (MA(5)); frequency of a negative variance estimate up to 0.037. At T = 120 the corresponding sizes run from 0.059 to 0.086.
- **Section 3.1 conclusion.** 'predictive accuracy tests with fixed-b and fixed-m asymptotics are overall correctly sized, although a slight size distortion is still present when the smaller bandwidth ... is used'.
- **Size-power trade-off.** 'while the empirical size improves ... as b is closer to 1, the power of the test worsens, implying that there is a size-power trade off.' Power loss from estimating sigma is 'minimal' under the setup studied (independent standard normal series, T = 40 and 120).
- **Application.** Applied to Survey of Professional Forecasters output-growth forecasts against a random walk; 'the predictive ability of the SPF was partially spurious, especially in the last decade'.
