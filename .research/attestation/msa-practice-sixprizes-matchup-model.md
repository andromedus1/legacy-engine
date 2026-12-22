---
source_handle: msa-practice-sixprizes-matchup-model
fetched: 2026-12-19
source_url: https://sixprizes.com/2018/05/02/how-do-pokemon-fit-in-a-tiny-ball/
provenance: source-direct
substrate_confidence: search-summary
---
# SixPrizes (2018): matchup model from Portland Regional Day 1

Read via a tool-processed extract (WebFetch), not the raw page; hence search-summary confidence.

## Summary
- Data: Day 1 win/loss records from 2018 Portland Regional; decks sorted into archetypes by SixPrizes and RK9; games logged "Round X - Archetype One v Archetype Two - Outcome."
- Steps: delete ties ("could have been split as 0.5"); matchup win rates per archetype pair; deck share of appearances as projected-meta weight; win rate vs meta = weighted sum; rank decks on it.
- Gap handling: never-played pairings set to 50%, "somewhat arbitrarily," argued to avoid inflating results.
- Recommendation made bluntly ("Don't play Greninja" at ~50% projected).
- Caveats named: "'the meta' is not 'the meta'" (round-to-round/top-table meta not modeled); player skill not controlled; techs not isolated; sparse grid/low play counts pull toward the mean; drop bias (weaker decks dropped more).
