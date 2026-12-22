---
source_handle: msa-estimation-hier-variant-nowcast
fetched: 2026-12-19
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10705624.4
provenance: source-direct
substrate_confidence: search-summary
---
# Hierarchical pooling for SARS-CoV-2 variant frequency forecasts under sparse sequencing

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Multinomial logistic regression (MLR) on clade sequence counts gives each variant a fixed growth advantage. The hierarchical version fits several countries jointly, drawing each country's variant fitness from Normal(shared mean, sigma) (Methods, "Frequency dynamics and transmission advantages"); sigma controls partial pooling so data-rich countries stay near own estimates and sparse ones borrow strength.
## Inputs
Clade-level sequence counts per country and analysis date from GISAID/Nextstrain metadata; records filtered by submission date to mimic real-time availability; 90-day window; eight countries; analysis dates on 1st and 15th of 2022 months (Methods).
## Results
Hierarchical MLR matches or beats single-country MLR at every location and lag; similar in US/UK where data abundant; large gains in Trinidad and Tobago and Vietnam, where single-country MLR +30-day mean errors were about 12.0% and 11.6% (Table 1; Fig. 7). Coverage was lower in US/UK, suggesting overdispersion relative to multinomial sampling.
## Limitations
Gains reported qualitatively; purely statistical, cannot anticipate future mutations; pooling depends on cross-country similarity of fitness, not directly tested; paper does not test whether pooling corrects within-country sampling bias; submission backfill/delay leaves recent data incomplete (Results, Discussion).
