---
source_handle: mac1-obs-carhart-survivorship
fetched: 2026-12-20
source_url: https://pages.stern.nyu.edu/~jcarpen0/pdfs/CarhartCarpenterLynchMusto.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Carhart, Carpenter, Lynch & Musto 2002 — Mutual Fund Survivorship (Review of Financial Studies 15(5):1439-1463)

Read from extracted text: abstract, introduction, data summary (attrition and survivor/non-survivor performance), the conclusion and the Heckit-correction section (4.2) with the survival probit table. The theoretical propositions (section 2) and the persistence tests were read only at the level of their stated conclusions.

## Summary
Theory and empirical measurement of how conditioning on survival (only funds still operating are in the data) biases estimates of average fund performance, with the full disappearing-fund history available so the bias can be measured directly; also tests whether the Heckman selection correction repairs the survivor-only cross-sectional regressions.

## Key passages
- Abstract: "when survival depends on multiperiod performance, the survivorship bias in average performance typically increases with the sample length ... In the data we find the annual bias increases from 0.07% for 1-year samples to 1% for samples longer than 15 years."
- Context: "Many commercial datasets include only funds currently in operation. Test methodologies often require funds to survive a minimum time period to be included in the analysis."
- Data (s1.5): average annual attrition 3.6% (sd 2.4%) over 1962-1995; 2.2% a year by merger, 1.0% by liquidation; "nonsurviving funds underperform survivors by about 4% per year"; attrition rate in aggressive growth funds 4.5%.
- Why bias depends on the rule: "the effects of survivor conditioning depend critically on the nature of the survival rule"; with a single-period rule the bias is a constant per year, with a multiperiod rule it grows with sample length.
- Correction test (s4.2): the Heckit two-step correction "generally moves both the point estimates and significance levels toward those for the full sample in the multiple regression, but not in the simple regressions"; the selection-term loading was positive in the multiple regression but "negative in all but one of the simple regressions" (expected positive); the authors attribute this to an omitted-variable problem and conclude "such misspecification may be a serious concern when attempting to use the Heckit procedure to control for survivor biases in cross-sectional regressions."
- Survival model used (Table 6 and text): probit of survival over the next five years on size, lagged returns, flows, expense ratio and load, estimated on 10,704 fund-years.
