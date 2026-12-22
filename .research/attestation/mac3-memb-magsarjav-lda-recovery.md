---
source_handle: mac3-memb-magsarjav-lda-recovery
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2511.12850
provenance: source-direct
substrate_confidence: source-direct
title: Repeatability is not recovery: Quantifying algorithmic stability and topic recovery in Latent Dirichlet Allocation (Magsarjav, Mitchell, Tuke, Humphries; arXiv 2511.12850v2, 19 Aug 2026)
---

# Attestation: Magsarjav et al. — LDA repeatability against recovery of known topics

## Summary

Read from the PDF text: abstract, introduction, the simulation set-up (Sec 2.3-2.4) and the conclusion. The numerical results tables and the real-corpus section on 20 Newsgroups were not read; only what the abstract and conclusion state is recorded. Setting: synthetic corpora generated from the LDA generative process with known topics.

## Key passages

- Abstract: "50 simulated corpora using the Latent Dirichlet Allocation generative process. Each corpus used the same ground-truth distributions but contained separately sampled documents and was fitted 50 times using fixed random seeds." "LDA generally returned topics that were more similar across repeated fits than they were to the true generating topics." The instability measures "generally provided a signal near K = 10, the true topic count, although the strength of this signal depended on the generating distribution and similarity measure." A coherence measure (NPMI) "generally favoured smaller topic counts for the overlapping distributions."
- Sec 2.3: "The actual experiments used 1,000 unique terms and 10 topics"; "the number of documents was set to 1000, and the number of unique terms was set to 1000"; document-topic Dirichlet parameter 0.01; fitted with the tomotopy Gibbs sampler for 1,000 iterations with 100 burn-in.
- Conclusion: "Repeatability is not the same as recovery ... topic model can repeatedly return similar topics without accurately recovering the 'true' underlying distribution." "If only one fit is reported, it is not possible to determine whether the resulting topics are representative of the model's general behaviour or specific to the selected random seed." The minimum instability "should not automatically be interpreted as the true number of topics."
