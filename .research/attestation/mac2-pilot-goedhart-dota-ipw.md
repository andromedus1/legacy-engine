---
source_handle: mac2-pilot-goedhart-dota-ipw
fetched: 2026-12-20
source_url: https://repository.tudelft.nl/file/File_01d7e305-54d3-4f78-bc28-b4dfc02416a7
provenance: source-direct
substrate_confidence: source-direct
---
# Goedhart — Estimating the effect of 'diverse' team compositions on Dota 2 game outcomes using Inverse Probability Weighting (TU Delft bachelor thesis, June 2022)

Read from extracted text of the 8-page thesis: abstract, introduction, the confounder identification and method passages, the experiment-setup opening, and the start of the results section. A bachelor's thesis; its standing as evidence is correspondingly modest.

## Summary
Applies inverse probability weighting to Dota 2 matches to estimate the effect of a team-composition "diversity" treatment on winning, treating player skill (match-making rating difference) and hero skill as confounders.

## Key passages
- Abstract: "The results suggest that team diversity significantly impacts the game outcome. However, the results were close in most cases when comparing the results with data that was not corrected for by confounders"; the most complex diversity metric "showed a clear difference between the average treatment effect with inverse probability weighting being applied and not applied."
- Confounder rationale (Method): player skill — a team with higher skill than its opponents has a greater chance of winning; hero skill — "if a player has more skill with a specific hero, it is more likely that he picks that hero", and skill with a hero also influences the outcome.
- Data (Section 3.1): Open Dota API; 794 teams from 397 games, one game mode (captains mode); only games in which all players have public profiles, which the author notes "might introduce some bias in the results if there is a connection between how players play the game and how they go about online data privacy"; ranks are available only as of the collection moment, not historically. Player skill is measured by the game's estimated matchmaking rating.
- Results (Tables 2 and 3, Section 3.3): six diversity metrics; average treatment effects in percentage points with correction vs without: metric 1, 5.44 vs 6.33; metric 2, -1.00 vs 0.00; metric 3, -0.30 vs 0.28; metric 4, 4.63 vs 4.83; metric 5, 6.78 vs 6.35; metric 6, 7.72 vs 5.70. The text: "most of the ATEs in table 2 lay roughly within 0.5 of the ATEs in table 3"; the table values for metrics 1, 2 and 6 differ by 0.9 to 2.0 points.
- Discussion (5.1): "The results with and without correction do not differ by a big margin. This is interesting since the reasoning that is supplied as to why they are confounding seems logical"; a possible cause is the gap between what is confounding and what can be measured (the hero score may not reflect actual hero skill).
- Assumptions: the weighted pseudo-population gives unconditional exchangeability only given the measured confounders.
