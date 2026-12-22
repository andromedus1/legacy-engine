---
source_handle: mac3-memb-hammerton-latent-class
fetched: 2026-12-21
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11286213/
provenance: source-direct
substrate_confidence: source-direct
title: Counterfactual Mediation Analysis with a Latent Class Exposure (Hammerton, Heron, Lewis, Tilling, Vansteelandt; Multivariate Behavioral Research 2024; PMC11286213)
---

# Attestation: Hammerton et al. — latent class membership as an exposure: modal assignment, pseudo-class draws, bias-adjusted three-step, one-step

## Summary

Read from the Europe PMC full-text XML (extracted to text): abstract, introduction, simulation design (ADEMP), descriptions of the six methods, results Tables 3-5 and the surrounding text, and the discussion's first paragraphs. The application on a UK birth cohort (ALSPAC) and supplements were not read. The latent class is the **exposure** in the analysis model; the outcome and a mediator are binary; the classes are discovered from indicators, not named by experts. The paper proposes a new method (updated pseudo-class draws, uPCD) and benchmarks existing ones.

## Key passages

- Abstract: methods compared: "one-step," "bias-adjusted three-step," "modal class assignment," "non-inclusive pseudo class draws," and "inclusive pseudo class draws" and uPCD; "uPCD shows minimal bias ... across all levels of entropy. UPCD performs similarly to recommended methods (one-step and bias-adjusted three-step)".
- Definitions (methods section): modal class assignment ("classify-analyze, standard three-step") assigns each person to the class with the highest probability from an unconditional latent class analysis and uses it as an observed exposure ignoring misclassification; bias-adjusted three-step (modified BCH) "uses a weighted multiple group analysis" with weights from the classification-error probabilities P(W=w|X=x); non-inclusive pseudo-class draws (nPCD) draw class membership at random 40 times from the unconditional model's assignment probabilities; inclusive pseudo-class draws (incPCD) draw from a conditional model that includes the analysis variables (outcome and mediator) as covariates; uPCD uses 80 imputed datasets; results pooled by Rubin's rules.
- Design: four-class exposure, nobs = 5,000 ("the approximate sample size in commonly-used cohort studies") with a sensitivity analysis at nobs = 2,000; entropy about 0.90 (good), 0.80 (medium), 0.70 (poor); about 500 simulated datasets per setting (N = 457, 434, 424 retained at good, medium, poor entropy for Tables 4-5).
- Table 5, pure natural direct effect, true value 0.300: percent bias at poor entropy: one-step 0.1%, BCH 3.5%, modal class assignment 22.5%, nPCD 29.9%, incPCD 2.0%, uPCD 2.7%; at medium entropy modal 14.8%, nPCD 18.8%; at good entropy modal 8.0%, nPCD 8.9%. Coverage at poor entropy for the same effect: one-step 95.8%, BCH 95.3%, modal 80.9%, nPCD 84.9%, incPCD 90.8%, uPCD 95.9%.
- Table 4, total natural indirect effect, true value 0.057: percent bias at poor entropy: modal 13.1%, nPCD 21.0%, BCH 2.9%, incPCD 5.3%, uPCD 0.9%; coverage at poor entropy modal 88.0%, nPCD 92.0%, BCH 92.9%.
- Text on the total effect (Table 3, not reproduced here): "modal class assignment and nPCD have the largest percentage bias across all entropy levels (21% and 29% respectively, for the poor entropy model)"; modal and nPCD "are overly precise at all entropy levels and also fail to capture the increasing uncertainty"; "bias-adjusted three-step is slightly less efficient compared with other methods".
- Discussion: "Our findings for the methods that are no longer recommended (modal class assignment and nPCD) were consistent with previous simulation studies (Bakk et al., 2013; Bray et al., 2015; Vermunt, 2010). The greatest bias was found for nPCD, followed by modal class assignment, with bias toward the null, particularly when the entropy was poor". Also: "it is only the one-step and uPCD methods that account for the uncertainty in the parameters in the measurement (class derivation) model".
