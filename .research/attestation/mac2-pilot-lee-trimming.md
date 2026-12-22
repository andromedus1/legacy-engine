---
source_handle: mac2-pilot-lee-trimming
fetched: 2026-12-20
source_url: https://www.princeton.edu/~davidlee/wp/resrevision8.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Lee — Training, Wages, and Sample Selection: Estimating Sharp Bounds on Treatment Effects (working paper, August 2008; published Review of Economic Studies 76(3), 2009)

Read from extracted text: abstract, the assumptions of Section 2-3 (independence, monotonicity), the discussion of the trimming proportion, and the estimator definition (Section 4.1). The Job Corps application and proofs were not read.

## Summary
Bounds a treatment effect on an outcome observed only for selected units, by trimming the treated group's outcome distribution by the proportion of units induced into selection, without exclusion restrictions or bounded support.

## Key passages
- Abstract: "develops an intuitive trimming procedure for bounding average treatment effects in the presence of sample selection. In contrast to existing methods, the procedure requires neither exclusion restrictions nor a bounded support for the outcome."
- Assumption 1 (Independence): potential outcomes and potential selection are independent of treatment; "In the context of experiments, random assignment will ensure this assumption will hold."
- Assumption 2a (Monotonicity): S1 >= S0 with probability 1 — treatment can affect selection in one direction only.
- Trimming proportion: p = (Pr[selected | D=1] - Pr[selected | D=0]) / Pr[selected | D=1], identified from the data; the observed treated outcome distribution is a mixture of units who would be selected anyway and units selected because of treatment; bounds come from trimming the top or bottom p share.
- Estimator (Section 4.1): bounds are sample analogues; asymptotic variance has three components (trimmed distribution, estimated trimming threshold, estimated trimming proportion).
