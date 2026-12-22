---
source_handle: mac1-field-sauer-swiss-pairing
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2112.10522
provenance: source-direct
substrate_confidence: source-direct
---
# Sauer, Cseh, Lenzner — Improving Ranking Quality and Fairness in Swiss-System Chess Tournaments (arXiv:2112.10522v2)

Read: abstract, introduction and the Swiss-system description (PDF pp.1-3), section 3 assumptions and setup (pp.16-17), section 4.2 on strength difference and ranking quality (pp.22-25). The matching formulation and fairness sections (4.3 onward) were not read.

## Summary
Proposes pairing by maximum weight matching as an alternative to the FIDE Dutch rules, and compares pairing systems (Dutch, Dutch BBP, Burstein, Monrad, random variants) in simulation with players of known fixed Elo strength, on ranking quality (Kendall tau) and on how different the paired opponents' strengths are.

## Key passages
- Pairing criteria (Introduction): "(A1) No two players play against each other more than once. (A2) ... difference of matches played with white and matches played with black pieces is between -2 and 2 ... (Q1) Opponents have equal or similar score. (Q2) Each player has a balanced color distribution."
- Score groups: "In order to implement criterion (Q1), players with equal score are grouped into score groups. In each round, a chosen pairing system allocates each player an opponent from the same score group. If a complete pairing is not possible within a score group, then one or more players are moved to another score group."
- "the final ranking of each player is greatly influenced by her assigned opponents, which is not an issue in round-robin tournaments."
- Sec 4.2: the same single first round was replayed 10,000 times; because "unforeseen match results due to randomness lead to different rankings," the strength differences of the round-two pairs differ across replays. In a better ranking "each player is in her correct score group, together with players of similar strength"; in a suboptimal one some players sit in a score group that does not match their strength.
- Sec 4.2: ranking quality is positively associated with the normalised strength difference of paired opponents across pairing systems; mean strength difference is "low when using Monrad, medium with Random, and high for Burstein, Random2 and Dutch/Dutch BBP".
- Assumption (Sec 3): "each player pi has true playing strength str(pi) that is approximated by her Elo rating Elo(pi) and we treat both values as constant throughout the tournament"; true strengths are known to the simulator and used only as an analytical tool.
- Scope: score-group pairing and the resulting spread of opponent strengths, for players; no source text read gives the distribution of opposing strategies by round.
