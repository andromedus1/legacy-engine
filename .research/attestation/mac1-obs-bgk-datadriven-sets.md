---
source_handle: mac1-obs-bgk-datadriven-sets
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1401.0212
provenance: source-direct
substrate_confidence: source-direct
---
# Bertsimas, Gupta & Kallus — Data-Driven Robust Optimization (arXiv:1401.0212v2, Operations Research submission)

Read: abstract, introduction and contribution list (pp.1-6), the set-selection and tuning section (s10, pp.29-30) and the start of the portfolio application (s11.1, pp.30-32). The constructions in sections 4-8, the queueing application and the electronic companion were read only by headings and remark titles.

## Summary
Builds the "uncertainty set" of possible values of an uncertain quantity from observed data as the confidence region of a statistical hypothesis test, so that a decision that is feasible for every member of the set meets a stated probability guarantee; compares several test-derived sets in a portfolio and a queueing experiment with known ground truth.

## Key passages
- Abstract: "we propose a novel schema for utilizing data to design uncertainty sets for robust optimization using statistical hypothesis tests ... optimal solutions to these problems enjoy a strong, finite-sample probabilistic guarantee."
- Set idea (s1): "define an uncertainty set of possible realizations of the uncertain parameters and then optimize against worst-case realizations within this set"; "With poorly chosen sets, however, robust models may be overly-conservative or computationally intractable. Choosing a good set is crucial."
- Property P2 (s1): if a decision is feasible for every member of the set at level epsilon, "then P*(f(u~,x*) <= 0) >= 1 - epsilon" for the unknown true distribution.
- Data assumption (s1): "we assume that we have data S drawn i.i.d. according to P*" — the construction takes an independent random sample as given; it does not model a filter on which observations are available.
- Construction (s1): three ingredients — "the a priori assumptions on P*, the data, and a hypothesis test"; cases covered are known finite discrete support (chi-squared test), independent components with continuous support, asynchronously drawn marginals ("models the case of missing values"), and the general joint case.
- Set size (s1 and s10): the sets "shrink in size as N -> infinity"; level parameters alpha (sampling probability) and epsilon are chosen by the user or tuned: "selecting a grid of potential values for alpha and/or epsilon and then selecting the best value either using a hold-out set or cross-validation".
- Choosing among sets (s10): "the intersection of two sets which imply a probabilistic guarantee at level epsilon need not imply a probabilistic guarantee at level epsilon"; choosing the best-looking set on the same data "will suffer from an in-sample bias"; the proposed remedy is a training/hold-out split, with 5-fold cross-validation used in experiments although "we cannot prove that the set chosen by k-fold cross-validation satisfies the appropriate guarantee".
- Application (s11.1): synthetic 10-asset market with a known return model; "our data-driven sets outperform traditional, non-data driven uncertainty sets"; "different sets may be better suited to different applications, and the right choice of set may depend on N".
