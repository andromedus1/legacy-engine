---
source_handle: msa-gapchoice-elyaniv-reject
fetched: 2026-12-20
source_url: https://jmlr.org/papers/volume11/el-yaniv10a/el-yaniv10a.pdf
provenance: source-direct
substrate_confidence: source-direct
title: On the Foundations of Noise-free Selective Classification
---

# Attestation: On the Foundations of Noise-free Selective Classification

## Summary

El-Yaniv & Wiener (JMLR 11, 2010) on selective classification (classification with a reject option). Read abstract, introduction and the formal definition of a selective classifier (f,g); later theorems not read. Defines the risk-coverage trade-off; notes the idea goes back to Chow (1957, 1970); noise-free setting; applications include medical diagnosis.

## Key passages

- Abstract: 'selective classification, a term we adopt here to refer to classification with a reject option. The essence in selective classification is to trade-off classifier coverage for higher accuracy. We term this trade-off the risk-coverage (RC) trade-off.'
- Intro: 'among the earliest studies are papers authored by Chow (1957, 1970), focusing on Bayesian solutions for the case where the underlying distributions are fully known.'
- Intro: most reject mechanisms 'based on ambiguity or (lack of) confidence principles: when confused or when in doubt, refuse to classify.'
- Intro: authors are 'not familiar with a thorough or conclusive discussions on the relative power of the numerous rejection mechanisms'
- Sec 2 definition: selective classifier is a pair (f,g), g a selection function; output is reject w.p. 1-g(x) else f(x).
