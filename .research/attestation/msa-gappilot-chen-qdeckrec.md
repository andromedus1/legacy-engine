---
source_handle: msa-gappilot-chen-qdeckrec
fetched: 2026-12-19
source_url: https://arxiv.org/pdf/1806.09771
provenance: source-direct
substrate_confidence: source-direct
---
# Chen et al. — Q-DeckRec: A Fast Deck Recommendation System for Collectible Card Games (arXiv 2018)

Read in full (6-page PDF, text extracted).

## Summary
Learns a deck-search policy by reinforcement learning against specified opponent decks, using simulated matches between AI proxies of play styles as the black-box win-probability function f(x_p; x_o, A_p, A_o).

## Key passages
- Sec 1-2: earlier genetic-algorithm deck builders use average simulated win rate against a group of opponent decks as fitness, with AI bots as proxy for human play; a single GA run took hours or days because each fitness evaluation needs many simulated matches.
- Sec 3: win probability is a black-box function approximated "by simulating A_p and A_o playing against each other for a number of matches"; "a sufficient number of matches need to be simulated to get stable win rate estimation".
- Sec 6 Limitations: relies on AI proxies; the proxy used "is only based on a greedy heuristic rather than trained on human play traces"; online CCGs release patches changing cards, and the authors want to study how to "transfer and update its knowledge without totally re-training the model".
