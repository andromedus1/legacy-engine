---
source_handle: mac1-hyg-bailey-pbo
fetched: 2026-12-20
source_url: https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-bailey-pbo

## Summary

Sections read: Abstract, Sections 1-3 (framework, CSCV algorithm 2.3, overfit statistics), Section 5 (limitations and misuse), Section 6 (practical application on random-walk and seasonal-effect series), Section 7 (conclusions). Full PDF text extracted with pypdf (Bailey, Borwein, Lopez de Prado, Zhu, revised February 2015).

Defines backtest overfitting as a strategy-selection process whose in-sample best configuration has expected out-of-sample rank at or below the median, and the probability of backtest overfitting (PBO) as the probability that the in-sample-best of N tried configurations ranks below the out-of-sample median. The estimator, combinatorially symmetric cross-validation (CSCV), takes a T-by-N matrix of performance series for all N tried configurations, splits the rows into S equal blocks, forms every combination of S/2 blocks as in-sample (complement out-of-sample), and records the logit of the out-of-sample relative rank of the in-sample winner; PBO is the share of logits at or below zero. The paper states that it needs complete disclosure of all trials and warns against using PBO as an optimisation target.

## Key passages

- **Definition 2.2 (PBO).** PBO = sum over n of Prob[r_n < N/2 | r in Omega*_n] Prob[r in Omega*_n]; 'we refer to overfitting in relation to the strategy selection process, not a strategy's model calibration'.
- **Algorithm 2.3 (CSCV) conditions.** 'M is a true matrix, i.e. with the same number of rows for each column, where observations are synchronous for every row across the N trials'; the metric must be estimable on subsamples of each column; S = 16 gives 12,780 combinations.
- **Section 5.1 limitation in design.** 'if the performance measure as a time series has a strong autocorrelation, then such a division may obscure the characterization especially when S is large'; the estimate gives equal weight to all sub-sample statistics.
- **Section 5.2 limitation in application.** 'Hiding trials will lead to an underestimation of the overfit'; 'this procedure does nothing to evaluate the correctness of a backtest. If the backtest is flawed due to bad assumptions ... or using data not available at the moment of making a decision, our approach will be making an assessment based on flawed information'; a structural break outside the dataset is not accounted for; a high PBO can occur among many skilful strategies with similar performance.
- **Section 5.2 fifth point.** 'we must warn the reader against applying CSCV to guide the search for an optimal strategy. That would constitute a gross misuse'; PBO should not be the objective function on which selection relies.
- **Section 6.** Random-walk series with 8,800 parameter combinations: best in-sample annualized Sharpe 1.27 yet PBO about 55% and about 53% of out-of-sample Sharpe ratios negative; a series with an injected monthly effect gave PBO about 13%. Synthetic demonstrations only; no tournament or sports data.
- **Section 7.** Accuracy of CSCV as an approximation of PBO was assessed by Monte Carlo and by extreme-value derivations; 'CSCV provides reasonable estimates of PBO, with relatively small errors'.
