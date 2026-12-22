---
source_handle: mac2-pilot-hamilton-swiss-bt
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2405.12694
provenance: source-direct
substrate_confidence: source-direct
---
# Hamilton & Tawn — Parameter estimation methods in Comparative Judgement (arXiv:2405.12694v1, 21 May 2024)

Read from extracted text: abstract, background (pp.1-4), the simulation design and results passages on random versus Swiss scheduling, and the real-data comparison paragraphs. The theoretical explanation section was read only at the level of its stated intuition.

## Summary
Examines Bradley-Terry strength estimation when pairwise comparisons are scheduled adaptively (including Swiss-system scheduling), compares penalised-likelihood methods, and proposes a bootstrap-based bias correction.

## Key passages
- Abstract: "the most commonly used penalty is not the best-performing penalty under adaptive scheduling and can lead to substantial bias in parameter estimates"; the authors "propose a superior approach based on bootstrapping."
- Background (p.4): "It is under-appreciated that adaptive scheduling schemes such as ACJ and Swiss tournaments can dramatically accentuate the bias... Bias in the strength parameters may effect the ordering of items and will bias standard measures of reliability to higher values."
- Simulation design: 100 items, log-strength standard deviation 2, normal, bimodal and skew-normal strength distributions; rounds in which each item is compared once; random pairing versus Swiss pairing (first round random, later rounds pair items with similar numbers of preferences so far).
- Results text: under the Swiss schedule for all methods "the lower strength item estimates have a negative bias and the higher strength item estimates have a positive bias" (estimates are more spread than the truth); the alpha-adjustment penalty gives "notably lower absolute error and bias than the other methods"; the authors caution the finding comes from simulated data and Swiss rather than more sophisticated adaptive schedules.
- Real-data check: standard deviation of log-strength estimates from the adaptive study alone was compared with the combined-data value, 1.24-1.45 logits across methods; a previously reported analysis that appears unpenalised shows signs of bias, "especially in the case of the adaptive scheme."
- Context: concerns about inflated reliability under adaptive scheduling led some assessment platforms to reduce adaptivity.
- The paper concerns items judged by judges, not strategies chosen by players; the bias discussed arises in penalised estimation under adaptive pairing with a few comparisons per item.
- Results (Section 3.2): "For the randomly generated schedule... all four estimation methods do an effective job in constraining the bias and reducing error"; under the Swiss scheme "there is an extremising tendency" in the estimates for all methods, with only the alpha-adjustment recovering the true standard deviation of 2 (Figure 4 caption).
