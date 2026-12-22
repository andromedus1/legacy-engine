---
source_handle: mac1-obs-wolffram-nowcast-hub
fetched: 2026-12-20
source_url: https://researchonline.lshtm.ac.uk/id/eprint/4680348/1/Wolffram-etal-2023-Collaborative-nowcasting-of-covid-19.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Wolffram et al. 2023 — Collaborative nowcasting of COVID-19 hospitalization incidences in Germany (PLOS Computational Biology 19(8):e1011394)

Read from extracted full text: abstract; the methods passage defining the baseline and scores; results passages on pooled relative scores, coverage, interpretation (section 3.4), retrospective model changes (3.6) and sensitivity to the final-data definition (3.7). The remaining results figures and the full discussion were read only through targeted passages and a tool extract of the web version; treat statements below as limited to the passages quoted.

## Summary
A preregistered real-time comparison of eight nowcasting approaches (plus mean and median ensembles) for German 7-day COVID-19 hospitalisation incidence, scored against a later "final" data version, with a no-correction baseline.

## Key passages
- Abstract: "we present a preregistered real-time assessment of eight nowcasting approaches, applied by independent research teams" from 22 Nov 2021 to 29 Apr 2022, nowcasts each day "for the current and 28 preceding days". "Most participating teams underestimated the importance of very long delays, though, resulting in nowcasts with a slight downward bias. The accompanying prediction intervals were also too narrow for almost all methods."
- Baseline (methods): "the simplistic baseline model FrozenBaseline which applies no correction and just issues the current data version as its deterministic nowcast"; relative WIS below 1 means the nowcast "reduce[s] the error of the uncorrected time series". The protocol required a baseline but its definition "was only agreed upon later"; the KIT model was first conceived as the baseline.
- Truth definition (3.7): the protocol fixed the target as the series available on 8 Aug 2022, 100 days after the study period; the authors later examined sensitivity to this because of ongoing data revisions.
- Pooled result (3.1): "most models were able to reduce the error of the uncorrected time series (FrozenBaseline) by roughly 80% (relative WIS of 0.2), while the ILM model achieved a reduction of about 90% (relative WIS 0.1)"; ILM's improvement was "almost constant ... across horizons, while the improvements achieved by the other models were quite modest for horizons further into the past".
- Coverage (3.2): "All other models were overconfident and did not reach the respective nominal coverage levels"; for some models "only a few observations were covered at -28 days". Mean ensemble reliably above average, "almost never ranking in the bottom".
- Interpretation (3.4): most models found "the small number of late additions" harder than the bulk of early additions; "the values of around 40 days as chosen by most teams may have been too low and led models to ignore a non-negligible fraction of hospitalizations still to be added".
- Retrospective changes (3.6): the KIT model rerun with a maximum delay of 80 days instead of 40 improved across levels and horizons; the ILM model rerun with 42 instead of 84 days "slightly reduced the overall performance on the national level"; the updated KIT model "leaning towards over-coverage (too wide intervals)"; the LMU and RKI models remained overconfident.
- Reporting disruptions (section 4 discussion of Fig 10): "In mid-November 2021, hospitals in Saxony were overwhelmed, leading to disruptions in the reporting system. As a consequence, initial reporting completeness dropped rather suddenly. This led the majority of models to underpredict"; in Bremen "a relevant number of reported hospitalizations got removed from the record on 12 and 13 January", so nowcasts up to 11 January "were thus considerably above the final data version"; after the Easter weekend of 2022 initial reporting was "considerably lower than usual", giving ensemble nowcasts that were too low.
- Reporting completeness (section 3): about 85% of eventual hospitalisations were reached after 14 days, "even after 70 days, there were upward corrections of more than 3%"; same-day completeness exceeded 75% in Bremen and was below 50% in Saxony and Hamburg.
