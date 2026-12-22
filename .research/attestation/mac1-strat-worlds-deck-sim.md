---
source_handle: mac1-strat-worlds-deck-sim
fetched: 2026-12-20
source_url: https://dlf57.github.io/projects/worlds-deck
provenance: source-direct
substrate_confidence: source-direct
---
# Folmsbee, Picking the Deck to Win Pokemon Worlds 2025 (personal project page, updated 12 August 2025)

Read (raw page text, whole page). Practitioner blog post; code and notebook linked but not read.

## Summary
A Monte Carlo simulation of a two-day Swiss event with a top cut, using an archetype matchup table from online events, to estimate each deck's chance of reaching Day 2 and of winning the event.

## Key passages
- Method: simulate a deck's tournament run by "randomly selecting a deck to play against every round" and compute the probability of winning a best-of-3 set; Day 1 is 8 Swiss rounds with 6 wins needed to reach Day 2; the simulated Day 2 field is built from each deck's Day 1 conversion probability; Day 2 adds 4 Swiss rounds then a top cut of 16; the structure is "based on the 2024 Worlds tournament so there might be more rounds than will be in the 2025 tournament".
- Data caveats: online events stand in for the invitation-only event; only players who finished in the top 16 of online events are used "to represent the caliber of players playing at Worlds"; many online events are best-of-one while the official format is best-of-three.
- Result tables: "Win % vs Meta" is highest for Dragapult-Dusknoir (55.9%), then Grimmsnarl-Froslass (55.1%); the final table of event-win probability lists Dragapult-Charizard first (2.005%), Grimmsnarl-Froslass 1.939%, Joltik Box 1.925%, Dragapult-Dusknoir 1.836%; Joltik Box and Dragapult-Charizard rose from 4.2% Day 1 share to 5.1% and 7.5% Day 2 simulated share. Win % vs the meta ranks a different deck first from the event-win ranking.
- Conclusion: "less than a 0.17% difference in chance to win Worlds between the top 4 decks"; the author states it is "impossible to say that there is one clear winner" and then makes a personal pick that adds judgement about Day 2 player skill.
- No interval or repeat-run variation of the simulated probabilities is reported on the page; no test against the later actual event is on the page.
