---
source_handle: mac1-field-metsamaa-dota-pickrate
fetched: 2026-12-20
source_url: https://aaltodoc.aalto.fi/server/api/core/bitstreams/ba33cfa2-347e-4c32-ae39-d8c969c3bff9/content
provenance: source-direct
substrate_confidence: source-direct
---
# Metsamaa (2025) — Hero win rate and pick rate correlation in DOTA2 (Aalto University bachelor's thesis, 26 May 2025)

Read: abstract, scope, the literature passages on patches (PDF pp.7-11), data collection and measures (pp.12-16), result passages for unranked and ranked all-pick (pp.18-19), discussion limitations (p.28). Rank-bracket result sections (4.3.x) not read in full. This is an undergraduate thesis; its standing as evidence is correspondingly modest.

## Summary
Uses per-patch hero win rate and pick rate scraped from two third-party statistics sites (Dotabuff, Stratz) for patches 7.08 to 7.37 to measure how strongly a hero's pick rate follows its win rate: a per-patch correlation, and an "elasticity" (percentage change in pick rate per percentage change in win rate from the previous patch), by game mode and by rank bracket.

## Key passages
- Aim: "to understand how players at different skill levels change their hero selections based on win rate changes, and whether there are observable patterns in their behaviour across time."
- Definition (Sec 3.3): "elasticity quantifies the percentage change in a hero's pick rate resulting from a percentage change in its win rate from the previous patch."
- Overall result (abstract): "the win rate - pick rate correlation is relatively weak to moderate, with a low elasticity, suggesting that players do not strongly favour statistically stronger heroes, and their selection patterns are not significantly influenced by win rate changes." Unranked all-pick correlation 0.38, median elasticity 2.17; ranked all-pick correlation 0.26, median elasticity 2.81 (Figures 7-8 captions).
- Skill gradient (abstract): Herald players had the highest correlation, 0.43; correlations decline with rank while elasticity rises ("which may reflect a growing ability to adapt hero selections more strategically").
- No consistent time trend: trendlines for correlation and elasticity across patches are "nearly flat" with R-squared 0.0012 and 0.0036 (unranked, Fig 7); "no clear behaviour trend forming over time."
- A disruption instance (Sec 4.3): in patch 7.23 two new heroes were added; one was the second most picked hero in ranked while having the worst win rate (34.21%), the other the third most picked with the second worst (42.25%), and the correlation that patch was -0.0645.
- Reported prior work (Sec 2): in another study of Dota 2 patches, "The largest behavioural change in character selection was one day after the release of a new patch ... Afterwards, the hero selection behaviour returns to a stable level but remains different from the previous patch"; in a player survey 14.0% named picking the hero "I feel is strongest in a patch" as general strategy but 44.3% did so after a patch.
- Data validity (Sec 3.1): the two sources were compared; win-rate correlation between datasets 0.982, pick-rate 0.968.
- Limitations stated (Sec 5.1.1): unequal match counts across patches and ranks (sparse data at the highest ranks); win rate and pick rate "do not capture all aspects of player behaviour" (familiarity, preference, context).
- The measures relate this patch's pick rate to this patch's win rate and the change from the previous patch; no out-of-sample forecast of pick rate from lagged win rate is reported.
