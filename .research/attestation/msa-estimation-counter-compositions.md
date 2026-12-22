---
source_handle: msa-estimation-counter-compositions
fetched: 2026-12-19
source_url: https://arxiv.org/html/2408.17180v1
provenance: source-direct
substrate_confidence: search-summary
---
# Identifying and clustering counter relationships of team compositions in PvP games (arXiv 2408.17180)

Tool-processed extract (WebFetch summary) or search result text, not full-text read, unless noted in the confidence field.

## Summary
Neural Bradley-Terry rating table assigns each composition a positive rating (win probability = ratio); a smaller MxM counter table learned by vector quantization captures residual cyclic effects a scalar misses. Data: simulated games and public logs from Age of Empires II (1.26M matches, 45 civilizations), Hearthstone (10.2M matches, 91 decks, filtered to 58 with at least 100 records), Brawl Stars, League of Legends. With M=81 test accuracy close to full PairWin table (AoE2 97.7% vs 97.3% training; Brawl Stars 83.4% vs 82.4% testing). League of Legends test accuracy stayed near 51%, overfitting with large composition space and ban/pick effects.
## Limitations stated
Scalar ratings plus counter table only approximate intransitivity; only pre-built compositions; two-team zero-sum symmetric games; learned tables not stable across runs; no dedicated sparsity technique; unseen-composition predictions unreliable in sparse data.
