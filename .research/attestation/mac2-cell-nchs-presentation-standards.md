---
source_handle: mac2-cell-nchs-presentation-standards
fetched: 2026-12-20
source_url: https://www.cdc.gov/nchs/data/series/sr_02/sr02_175.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Parker, Talih, Malec et al., National Center for Health Statistics Data Presentation Standards for Proportions (Vital and Health Statistics Series 2 No. 175, August 2017; revised 2018 and 2021)

Sections read: front matter and revision note, introduction, the summary Table of standards, the text on sample size, confidence-interval method and relative/absolute width (including the note on relative standard error), the scope limits, and the start of the appendix examples (comparison with the RSE > 30% rule). The worked appendix tables were skimmed only.

## Summary
An agency standard that decides, by an automated multistep rule, whether an estimated proportion is stable enough to present, flag for review, or suppress. It replaces an earlier practice of a relative-standard-error cut-off with rules on denominator size and on the absolute and relative width of an exact confidence interval. Applies to proportions known to meet confidentiality requirements; it is a reliability standard, separate from disclosure control.

## Key passages
- Table (standards): estimates with a denominator sample size, or effective denominator size where applicable, "less than 30 should be suppressed". Otherwise compute a 95% Clopper-Pearson interval (Korn-Graubard for complex surveys). If the absolute width is 0.30 or more, suppress. If the absolute width is above 0.05 and below 0.30 and the relative width exceeds 130%, suppress; if within 130%, present subject to a degrees-of-freedom check. If the absolute width is 0.05 or less, present if events > 0 and the degrees-of-freedom criterion is met. An estimate based on 0 events (or its complement) is "flagged for statistical review", with the interval based on the denominator size.
- Table, complementary proportions: if a proportion meets the criteria but its complement does not, the proportion is shown with a footnote that the complement may be unreliable.
- Introduction and body text: estimates "identified as unreliable will be suppressed"; others "flagged for statistical review by the clearance official", with an option to automate by suppressing all flagged estimates; a footnote giving the reason must accompany a flagged or suppressed estimate; departures "should be justified", and in reports where estimates are evaluated individually an estimate not meeting the standards could be identified as unreliable but not suppressed.
- Introduction: standards "change over time, due to changes in ... the feasibility of users carefully reviewing published estimates, the ability to provide explanatory text ..., and advances in statistical methodology"; "an automated rule is needed" for many reports.
- Footnote on RSE: "when dividing the SE by very small proportions, the RSE can be too conservative, and when dividing the SE by very large proportions, the RSE can be too liberal"; hence the standard uses both relative and absolute widths.
- Methods note: "the commonly used Wald CI ... is known to perform poorly for proportions"; "the Wald CI does not always produce adequate coverage"; published simulations show the true proportion within a nominal 95% Wald interval in less than 95% of cases, with true coverage under 95% and "greater undercoverage for smaller and larger proportions" (citing published simulation studies).
- Scope: the standards were not developed for rates or other estimators; "no specific thresholds for these estimators are provided"; rates from vital statistics continue to require 20 or more events in the numerator.
- Appendix II examples compare the new decisions with decisions under the earlier "RSE > 30%" criterion for survey estimates.
