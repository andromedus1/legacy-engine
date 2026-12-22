---
source_handle: msa-temporal-vandenburg-cpd
fetched: 2026-12-19
source_url: https://ar5iv.labs.arxiv.org/html/2003.06222
provenance: source-direct
substrate_confidence: search-summary
---
# van den Burg & Williams — An Evaluation of Change Point Detection Algorithms (arXiv 2003.06222).

## Summary (paraphrase)
Tool-processed extract of the ar5iv HTML (first 100k of 120k chars). Benchmark of 14 change point detection methods on 37 real time series, each annotated by five humans. Default settings: binseg best on average (univariate), amoc/pelt close. Oracle (grid-searched) settings: bocpd best on F1, but several methods not significantly different; authors say the oracle is an upper bound and 'not necessarily a realistic measure of practical algorithm performance' because a practitioner lacks ground truth. The trivial 'zero' method (no change points) was competitive: it 'outperforms many of the other methods, especially in the Default experiment', and no method performed significantly better than zero on the Default experiment. Annotator agreement was high on average (median one-vs-rest about 0.8 covering, 0.9 F1), with the short 'centralia' series the main exception on F1.

## Key passages / anchors
Sections 4.4 (annotator agreement), 5.1 (oracle caveat), 5.2/Table 2 (results), 6 (discussion).
