---
source_handle: mac1-strat-metabreaker-faq
fetched: 2026-12-20
source_url: https://metabreaker-live.pages.dev/faq.html
provenance: source-direct
substrate_confidence: source-direct
---
# Meta Breaker Live, FAQ: How does the Monte Carlo simulation work? (project documentation page)

Read (raw page text, whole page). Operator documentation for a live tournament tracker; no evaluation reported.

## Summary
During a trading-card-game event, the tool estimates each player's chance of finishing in a given position by simulating the remaining Swiss rounds and top cut thousands of times from the current standings.

## Key passages
- "The simulator starts from the tournament's current state: every completed round is taken as given" and plays out the remaining Swiss rounds and the whole top cut; published probabilities "are simply the fraction of simulations in which each event occurred".
- Two randomness sources: match outcomes, and "Archetype strength - how favored each archetype actually is against each other, sampled once at the start of every simulation".
- Win probability uses only the matchup history inside this tournament ("No external tournament data is considered and no player-specific considerations are made"); the game win rate of archetype X over Y is sampled from Beta(8 + x, 8 + y) where x and y are the games each side has won; if no archetype data exist the game win probability is 50%; matches are played to two game wins.
- "Usually 5,000" simulations; "even with 5,000 simulation rounds there can still be meaningful noise in the output; especially for rare outcomes."
- Intentional draws are simulated only in the last round before the cut and assume tie-breaker order does not change; other intentional draws are not modeled.
- Deck labels come from the data source, or from a language model for open-decklist events lacking labels.
