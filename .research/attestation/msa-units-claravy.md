---
source_handle: msa-units-claravy
fetched: 2026-12-19
source_url: https://arxiv.org/html/2502.02759v1
provenance: source-direct
substrate_confidence: search-summary
---

# Attestation: msa-units-claravy

## Summary
ClarAVy paper: probabilistic aggregation of many antivirus labels into one family label.

## Key passages (paraphrased; tool-processed extract or search result, not full text)
- Plurality voting treats every AV product as an equal, independent voter; products differ in coverage and are correlated.
- SparseIBCC (sparse variational Dawid-Skene-style model, each product has a confusion matrix) replaces plurality voting; ablation about +4-5 points.
- Accuracy: MOTIF AVClass 51.41% (defaults) / 54.09% (with update) vs ClarAVy 64.16%; MalPedia 43.78% / 44.08% vs 56.88%.
- About 18.6% of MOTIF scan reports contain no detection with the true family name; many errors are between closely related families (e.g., Zeus variants); catch-all names exist.
- Parsing relies on 934 manually written rules over 103 AV products; authors built both tool and evaluation pipeline.
