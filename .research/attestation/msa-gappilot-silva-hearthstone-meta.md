---
source_handle: msa-gappilot-silva-hearthstone-meta
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/1907.01623
provenance: source-direct
substrate_confidence: source-direct
---
# de Mesentier Silva et al. — Evolving the Hearthstone Meta (arXiv 2019)

Read in full (text extracted).

## Summary
Uses a simulator (SabberStone) with a breadth-first-search agent and heuristic to play decks against each other, builds a deck-by-deck win-rate matrix, and uses an evolutionary algorithm to find card-attribute changes that move all matchups toward 50% win rates.

## Key passages
- Abstract: "By analyzing the win rate on match-ups across different decks, being played by different strategies, we propose to compare their performance before and after changes are made"; fitness depends on how far each matchup deviates from 50%.
- Sec 2B: the agent uses "a breadth-first search together with a gamestate evaluating heuristic to approximate common player strategies such as Aggro or Control playstyles"; "While sub optimal, the agent performance is sufficient in terms of quality and time for our experiments."
- Sec 3: a deck's win rate versus the metagame is the average of its matchup win rates; balance means matchups near 50%.
- Purpose is game balancing by the designer, not advising a competitor.
