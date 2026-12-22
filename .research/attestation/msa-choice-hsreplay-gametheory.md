---
source_handle: msa-choice-hsreplay-gametheory
fetched: 2026-12-19
source_url: https://articles.hsreplay.net/2020/05/22/game-theory-and-deck-choice/
provenance: source-direct
substrate_confidence: search-summary
---
# HSReplay.net, "Game Theory and Deck Choice" (22 May 2020)

Substrate note: read through a tool-processed extract of the web page, not raw page text.

## Summary
Applies mixed-strategy Nash equilibrium to archetype selection in a card game, treating the archetype win-rate crosstable as the payoff matrix of a symmetric game. The equilibrium mix is the set of usage probabilities at which no archetype does better against the field. Compared with actual usage to label archetypes over- or under-played.

## Key passages
- Inputs: ladder data 20 Apr–1 May 2020, Diamond and Legendary ranks, US and EU pooled, "over 4.8 million matches"; head-to-head crosstable of top 15 archetypes plus an "Other" column (~30% of decks).
- Assumption: usage read as probability of choosing each archetype; a population interpretation is also offered (the mix describes the field even if no individual plays it).
- Uncertainty: no confidence intervals or standard errors discussed; relies on sample size. Footnote 4: omitting the "Other" column changed the top recommendation (Egg Warrior became the most-played recommendation) — i.e., the result is sensitive to specification.
- Author caveats: results are averages over all players regardless of skill with a deck; win-rate differences among top decks are small; "the Nash equilibrium usage rates are certain to change significantly over time"; tournament use "would apply the same method with a limited deck pool"; the optimisation calculation is described as still being worked on.
- Equilibrium vs actual play: Murloc Paladin, Egg Warrior, Token Druid underplayed; Tempo Demon Hunter, Galakrond Secret Rogue, Highlander Mage overplayed. The high Murloc Paladin recommendation may come from strong win rate against "Other".
