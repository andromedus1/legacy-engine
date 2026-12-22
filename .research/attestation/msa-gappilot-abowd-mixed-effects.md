---
source_handle: msa-gappilot-abowd-mixed-effects
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/2308.15445
provenance: source-direct
substrate_confidence: source-direct
---
# Abowd & McKinney — Mixed-effects methods for search and matching research (2023)

Read in full for abstract, introduction, identification and connected-group sections (text extracted from PDF).

## Summary
Reviews estimation of additive person and firm effects in wage data (the AKM model) by fixed-effects and mixed-effects methods. Notes the same structure is an analysis-of-covariance with two high-dimensional effects used by statisticians for decades, with origins in animal husbandry (cow effect and sire/ancestry effect).

## Key passages
- Introduction: AKM decomposes log earnings into additive effects of employee, employer and controls; "Statisticians have used similar methods for seven decades" and original applications included milk yield predicted by cow and by the cow's genetic ancestry.
- Introduction: identification of person effects is problematic "when there is limited mobility in the estimation sample" (noted in AKM; studied by Andrews, Schank and Upward 2008). Kline, Saggio and Solvsten (2020) propose leave-one-out estimators.
- Section on mixed effects: Bonhomme et al. (2022) conclude "limited mobility bias is severe, and that bias correction is important"; the authors agree, and state well-implemented mixed-effects methods do not suffer from limited mobility bias.
- Appendix on connected groups: analysts use the largest connected group of persons and firms; within it, limited-mobility bias arises from jobs connected to the rest of the group by only a single edge (one person or firm in common); such edges cause singularities in the fixed-effects algorithms.
- Movers (people observed at more than one firm) are what link firm effects to person effects.
