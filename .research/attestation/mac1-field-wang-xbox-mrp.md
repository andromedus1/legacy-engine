---
source_handle: mac1-field-wang-xbox-mrp
fetched: 2026-12-20
source_url: https://5harad.com/papers/forecasting-with-nonrepresentative-polls.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Wang, Rothschild, Goel, Gelman (2015) — Forecasting elections with non-representative polls (International Journal of Forecasting 31:980-991)

Read: abstract, introduction, section 2 (Xbox data), section 3.1 (MRP, poststratification) and 3.2 start, the group-level estimates passage, the electoral-vote projections and the conclusion (PDF pp.1-4, 7-11). The multilevel model specification details and the calibration of vote shares in section 4 were read only in part. PDF text extraction dropped most spaces; quoted passages below are respaced.

## Summary
A 45-day opt-in daily voter-intent poll on a gaming platform, very unrepresentative of the electorate, is turned into election forecasts by multilevel regression of cell-level intent and poststratification of the cell estimates to the electorate's demographic composition, taken from earlier exit-poll tables.

## Key passages
- Data: "In total, 750,148 interviews were conducted, with 345,858 unique respondents - over 30,000 of whom completed five or more polls"; respondents gave sex, race, age, education, state, party ID, ideology and 2008 vote at first participation.
- Selection: "18-to-29-year-olds comprise 65% of the Xbox dataset, compared to 19% in the exit poll; and men make up 93% of the Xbox sample but only 47% of the electorate."
- Raw estimate fails: "the uncorrected Xbox sample suggests a landslide victory for Mitt Romney, reminiscent of the infamous Literary Digest error" (the true outcome favoured the other candidate, who took 52% of the two-party vote).
- MRP: "The central idea of MRP is to partition the data into thousands of demographic cells, estimate voter intent at the cell level using a multilevel regression model, and finally aggregate the cell-level estimates in accordance with the target population's demographic composition." Poststratification "is a popular method for correcting for known differences between sample and target populations".
- Target-population data: 2008 exit-poll tables were used rather than 2012, "because this means that, in theory, the method we describe here could have been used to generate real-time predictions during the 2012 election campaign. Admittedly, this approach puts our prediction at a disadvantage, since we cannot capture the demographic shifts of the intervening four years." The exit polls surveyed 101,638 respondents.
- Result: on the day before the election, "our estimate of voter intent is off from the actual outcome ... by a mere 0.6 percentage points"; group-level estimates had "median absolute differences of 1.5 percentage points" from exit-poll numbers; the electoral-vote distribution had "a higher variance than one might expect", with "extreme outcomes" given "unrealistically high likelihoods".
- Windowing: cell-level estimates used "a four-day moving window, aggregating the data collected on that day and the previous three days".
- Conditions stated: "Our approach did require detailed data. In the face of insufficient demographic information on respondents, inadequate population-level statistics, or a lack of historical election poll results, it would have been difficult to generate accurate forecasts from non-representative data"; the regression estimates were "stable after only a few key demographic variables (sex, age, state, race and party identification) have been included".
- Scope: one election; the benchmark is the realised vote and aggregated traditional polls; the adjustment variables are covariates that exist for each respondent and for the target population.
