---
source_handle: mac1-field-abousamra-variant-forecast
fetched: 2026-12-20
source_url: https://bedford.io/pdfs/papers/abousamra-ncov-forecasting-fit.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Abousamra, Figgins, Bedford 2024 — Fitness models provide accurate short-term forecasts of SARS-CoV-2 variant frequency (PLOS Comput Biol 20(9):e1012443)

Read: abstract, introduction, Results (reconstructing real-time forecasts, Table 1, error heterogeneity, surveillance and downsampling, hierarchical comparison), Discussion, start of Methods (models, naive baseline, evaluation criteria). PDF text extracted with pypdf; PDF pp.1-8, 11-15.

## Summary
Retrospective evaluation, on eight countries during 2022, of four growth-advantage ("fitness") models of variant share (multinomial logistic regression MLR; fixed growth advantage FGA; growth advantage random walk GARW; Piantham) against a naive model, at lags from -30 days (hindcast) to +30 days (forecast). Data sets are reconstructed as they were available on each analysis date using sequence submission dates. A hierarchical variant pooling growth advantages across countries is also compared.

## Key passages
- Reconstruction of vintages: "We seek to reconstruct data sets that were actually available on particular 'analysis dates', and so we use submission date to filter to sequences that were available at a specific analysis date." (Results, Reconstructing real-time forecasts, p.2)
- Naive baseline: "The naive model is implemented as a 7-day moving average on the retrospective raw frequencies using the most recent seven days for which sequencing data is available." (Results p.3); Methods: "a naive model which generates the forecast as the average of the last available frequencies."
- Error measure: absolute error is the mean across variants of |retrospective frequency - predicted frequency|, with the retrospective 7-day smoothed frequency as truth (Results p.3; Methods Evaluation criteria).
- Headline numbers (abstract): MLR "~0.6% median absolute error and ~6% mean absolute error when forecasting 30 days out for countries with robust genomic surveillance"; "1000 sequences per week is fully sufficient".
- Median vs mean: median absolute error for MLR rises from 0.1-1.4% at -30 d to 0.3-2.0% at 0 d to 0.5-1.9% at +30 d; mean absolute error from 0.4-4.2% to 2.2-8.6% to 5.8-12.0%. "models predict frequencies well most of the time, but are occasionally incorrect and the proportion of incorrect predictions increases through time." (Results p.5; error distribution skewed, Fig 3.)
- Table 1 at +30 d: naive median AE ranges 2.0% (USA) to 32.1% (Vietnam), MLR 0.5-1.9%; naive mean AE 13.1% (USA) to 38.6% (Trinidad and Tobago), MLR mean 5.8-12.0%. In the USA at +30 d naive median 2.0% vs MLR 0.7%; naive mean 13.1% vs MLR 6.3%.
- Discussion: "All four forecasting models ... provide systematic and substantial improvements in forecasting accuracy relative to a 'naive' model"; for MLR at +30 d improvement in median AE over naive "1.4-31.0%" and in mean AE "6.8-26.2%".
- Where error concentrates (Results p.7): "we hypothesized that error is largest for emerging variants that present a small window of time to observe dynamics ... Generally, we see sharp changes in estimated growth advantage in the first 1-3 weeks when a variant is emerging ... it often takes several weeks for the MLR model to 'dial in' estimated growth advantage and accuracy will tend to be poorer in early weeks".
- Data volume: error correlates with sequence quantity; "200 sequences per week is largely sufficient to curtail error"; a threshold of 50 sequences in the previous 30 days "should be roughly consistent with a ~10% forecasting error"; Trinidad and Tobago (median 30-day count 43) mean AE 12%, Vietnam (30) 11%, South Africa (170) 7% (Discussion p.12).
- Hierarchical pooling: pooling relative fitness of variants across countries (Normal prior on country-level fitness around a shared value) "improves short-term forecasts" in low-surveillance settings (Results p.8; Discussion p.12 citing Susswein et al.).
- Calibration: "coverage is generally lower than ideal with predictive coverage under 50% for countries with the most sequencing"; authors attribute it to over-dispersion relative to multinomial sampling and to growth advantages changing through time (Discussion p.12); GARW (time-varying advantage) has higher coverage than fixed-advantage models.
- Backfill: "-30 day retrospective frequency should not be taken as truth, ie it takes more time than 30 days for backfill to resolve retrospective frequency."
- Not covered: the paper does not evaluate against a longer-window count or an exponentially weighted count; the baseline is the last seven days of raw frequency only.
- Use in practice (Discussion): the result "supports the use of MLR models in live dashboards like the CDC Variant Proportions nowcast ... and the Nextstrain SARS-CoV-2 Forecasts"; the live analyses include a country only if it has enough sequences in the previous 30 days.
