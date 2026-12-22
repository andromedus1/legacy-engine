---
source_handle: msa-practice-smogon-weighted-stats
fetched: 2026-12-19
source_url: https://www.smogon.com/forums/threads/weighted-stats-faq.3478570/post-4564104
provenance: source-direct
substrate_confidence: search-summary
---
# Smogon Weighted Stats FAQ (forum thread)

Read via a tool-processed extract (WebFetch), not the raw page; hence search-summary confidence.

## Summary
- Old system: count Pokemon on OU teams, combine three months with weights 5/6, 1/8, 1/24; a Pokemon was OU if combined percentage exceeded 3.406367107%; battles under six turns discarded to prevent forfeit-spamming.
- New weighting: each team counts by probability its player's true Glicko2 rating exceeds 1500: P(r>1500) = (1 + erf((rating-1500)/(sqrt(2)*deviation)))/2. Examples: new player 1500+-350 -> 0.5; 2120+-55 -> about 1.0.
- Ladder-error fallback: winner with one win 1662+-290 -> 0.71; loser 1338+-290 -> 0.29.
- Distribution: 1% of teams account for 1.76% of stats; 50% of teams account for 80.80%.
- "Checks and counters" weighted by the lower weight of the two players. "1850" and 2200 variants use probability above those ratings.
- "Raw" = unweighted usage; "Real" = unweighted counting only Pokemon that actually appear in battle.
- Rating-based weighting chosen partly because ladder pairing by rating means raw win/loss counting would not isolate skill.
- Unresolved dispute in thread: whether bottom-ladder players distort threat lists (Tassa).
