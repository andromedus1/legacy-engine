---
source_handle: msa-temporal-fpp3-tscv
fetched: 2026-12-19
source_url: https://otexts.com/fpp3/tscv.html
provenance: source-direct
substrate_confidence: search-summary
---
# Hyndman & Athanasopoulos — Forecasting: Principles and Practice (3rd ed.), Time series cross-validation.

## Summary (paraphrase)
Tool-processed extract. Evaluation on a rolling forecasting origin: a series of test sets each a single observation; each training set contains only earlier observations; accuracy averaged across test sets; multi-step variant exists; worked example uses an expanding window (stretch_tsibble). Earliest observations are not test sets because forecasts from a small training set are unreliable. Residual-based accuracy is smaller than true out-of-sample accuracy. Page does not discuss fixed sliding windows.

## Key passages / anchors
Passage: "a series of test sets, each consisting of a single observation"; training set only "observations that occurred prior".
