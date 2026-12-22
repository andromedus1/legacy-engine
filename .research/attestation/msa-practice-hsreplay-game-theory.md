---
source_handle: msa-practice-hsreplay-game-theory
fetched: 2026-12-19
source_url: https://articles.hsreplay.net/2020/05/22/game-theory-and-deck-choice/
provenance: source-direct
substrate_confidence: search-summary
---
# HSReplay: Game Theory and Deck Choice (2020)

Read via a tool-processed extract (WebFetch), not the raw page; hence search-summary confidence.

## Summary
- Data: twelve days of Standard ladder games (Apr 20-May 1, 2020), Diamond and Legendary players, US and EU, "over 4.8 million matches in all."
- 15x15 head-to-head crosstable of the 15 archetypes with highest overall win rates plus an "Other" column (~30% of decks). Pooled across rank and region ("treat the data set as a single set of results").
- Treats matrix as symmetric game; computes mixed-strategy Nash equilibrium giving each archetype an "ideal" usage share; compares to actual usage rescaled to top 15; labels decks "overused"/"underused".
- Caveats: "these are average results over all players"; players much stronger with one deck may do better staying; win-rate differences among top decks are small so equilibrium is sensitive; including "Other" changed results (without it Egg Warrior appeared as most-played in equilibrium); "the Nash equilibrium usage rates are certain to change significantly over time"; optimization details in a technical appendix not on the page and author says calculation still needs improving.
