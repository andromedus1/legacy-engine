---
source_handle: msa-estimation-ridge-paired
fetched: 2026-12-19
source_url: https://arxiv.org/html/2406.09597
provenance: source-direct
substrate_confidence: search-summary
---
# Tractable ridge regression for paired comparisons (Varin & Firth, arXiv 2406.09597)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Ridge penalty on strengths in Thurstone-Mosteller (probit) and by analogy Bradley-Terry models; equals posterior mode under normal priors with precision lambda (Sec. 2). Lambda tuned by "pairwise empirical Bayes" (composite likelihood over pairs of comparisons sharing an item), which under Thurstone-Mosteller reduces to Kendall's tau from concordant/discordant pairs with a small-sample "rule of succession" style adjustment (Sec. 3.1). Ties and order effect via cumulative probit link (Sec. 3.2).
## Results
Compared with MLE, bias-reduced MLE and cross-validated ridge: PEB about equal to CV without refitting; MLE poor with small training sets; BRMLE could underperform the naive forecast with sparse training data (Sec. 4.1). Robust to Student-t strengths tested (Sec. 4.2). English Premier League 1995-2023: PEB beat MLE and BRMLE, largest gains early in season (Sec. 5).
## Limitations
Normality of strengths is working assumption; closed form developed for Thurstone-Mosteller; main simulations have no ties; static strengths (dynamic models better for sequential prediction); real-data validation in one sport (Sec. 4.2, 5, 6). Ridge needs more shrinkage than BRMLE with small training sets (Sec. 6).
