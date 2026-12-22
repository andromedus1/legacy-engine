---
source_handle: msa-gappilot-lu-importance-weighting
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/2112.10157
provenance: source-direct
substrate_confidence: source-direct
---
# Lu, Zhang, Fang, Teshima, Sugiyama — Rethinking Importance Weighting for Transfer Learning (review)

Read in part: abstract, Sec 2 setting definitions, Sec 3-4 (importance weighting, adaptive weighting) and Sec 7 (causal mechanism transfer).

## Summary
Review of transfer learning under distribution shift built on importance weighting (test-over-training density ratio), with recent advances and a causal-mechanism-transfer method for shifts where the full joint distribution changes.

## Key passages
- Sec 2: covariate shift is the setting where the input distribution differs between training and test, p_tr(x) != p_te(x), while the conditional p(y|x) is unchanged; output noise is the opposite setting.
- Sec 4: importance-weighted empirical risk minimisation is consistent but "can also produce an unstable predictor due to high variance of the importance weights", so adaptive stabilisation is preferred in finite samples.
- Sec 7: when the whole joint distribution shifts, a plausible transfer basis is a shared causal mechanism: "if we have different domains with the same causal mechanism that generates the data, it is plausible to think that one can exploit such a commonality". Setting is multi-source few-shot regression with independent component shift; example given is a common pathological mechanism across regions with different lifestyles.
