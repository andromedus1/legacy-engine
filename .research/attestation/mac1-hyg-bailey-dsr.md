---
source_handle: mac1-hyg-bailey-dsr
fetched: 2026-12-20
source_url: https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-bailey-dsr

## Summary

Sections read: Abstract; sections on multiple testing and selection bias; the Deflated Sharpe Ratio definition (equation 2) and the numerical example; 'When should we stop testing?'. Full PDF text extracted with pypdf (Bailey and Lopez de Prado, Deflated Sharpe Ratio). Mathematical symbols were garbled in extraction, so formulas were read from the surrounding prose.

Proposes the Deflated Sharpe Ratio: a probabilistic Sharpe ratio whose rejection threshold is raised to the expected maximum Sharpe ratio under a null of zero true skill after N independent trials, using the variance of the trials' estimated Sharpe ratios, the sample length, and the skewness and kurtosis of the selected strategy's returns. Selection bias is described as multiple testing combined with partial reporting. The disclosures needed are the number of independent trials, the variance across trials, the sample length and the higher moments.

## Key passages

- **DSR definition.** 'DSR is a PSR where the rejection threshold is adjusted to reflect the multiplicity of trials'; the threshold increases 'as more independent trials are attempted (N), or the trials involve a greater variance'.
- **Disclosure requirement (numerical example).** An investor asks the strategist to disclose 'the number of independent trials carried out (N); the variance of the backtest results; the sample length; and the skewness and kurtosis of the returns'. With an annualized Sharpe of 2.5 over 5 years of daily data, the investor finds only about a 90% chance the true Sharpe exceeds zero; with N=46 trials it would have passed the 95% level.
- **Independence assumption.** The expected-maximum derivation is stated for 'a set of N independent backtests'; the text also discusses the average correlation among trials, which bounds how many independent trials a set of correlated trials is equivalent to.
- **Planning of trials.** 'Multiple testing exercises should be carefully planned in advance, so as to avoid running an unnecessarily large number of trials'.
