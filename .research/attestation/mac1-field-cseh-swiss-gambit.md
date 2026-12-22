---
source_handle: mac1-field-cseh-swiss-gambit
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2302.10595
provenance: source-direct
substrate_confidence: source-direct
---
# Cseh, Führlich, Lenzner — The Swiss Gambit (arXiv:2302.10595v1)

Read: abstract, introduction, sections 2-7 (Swiss system in chess, models, gambit identification, measures, setup, simulation results through ranking quality, PDF pp.1-14). Conclusion and appendix A (Dutch pairing details) not read.

## Summary
An agent-based simulation of chess Swiss tournaments using the official FIDE Dutch pairing engine (BBP), with simulated results drawn from an Elo-and-colour-based outcome distribution (deterministic and probabilistic variants), to test whether intentionally losing an early game leads to weaker later opponents and a better final rank.

## Key passages
- Mechanism (Sec 1.1): "In such tournaments, the number of rounds is predefined, while the pairing of players in each of these rounds depends on the results of previous rounds. In each round, players of similar score are paired against each other. Therefore, a weaker performance generally leads to weaker opponents."
- Pairing rules (Sec 2): no two players meet twice; colours balanced; "opponents playing a match should have equal or similar score." Pairing is computed by the Dutch BBP engine, which outputs "the unique pairing adhering to" the FIDE criteria. Figures 1-2 show a worked 8-player, 3-round example in which player D, by losing round 1 on purpose, ends a rank higher.
- Models (Sec 3): outcome probabilities from Milvang's distribution, "engineered via a Data Science approach that used real-world data from almost 4 million real chess matches from 50 000 tournaments"; a deterministic variant awards a draw when draw probability is at least 20%, otherwise the higher Elo wins.
- Setup (Sec 6.1): 32 players, 5 rounds, 1000 tournaments, strength range 1000-2600, probabilistic sample size 200, chosen "based on parameters of more than 320 000 real-world tournaments".
- Result, deterministic model (7.1-7.3): about 12 gambit possibilities on average in the standard setting, 54 with 11 rounds; mean rank improvement up to about three places at 11 rounds; total rank difference 28 for 5 rounds vs 170 for 11 rounds.
- Result, probabilistic model (7.1-7.2): "almost no gambit is possible"; "gambits detected by our p-value heuristic yield a mean rank difference of zero in expectation, i.e., they are not profitable"; "the gambit player must be able to estimate match results very accurately in order to identify a gambit possibility." Other heuristics (mean, median, expected-value) lost ranks on average.
- Assumptions to note: strengths are known and fixed (Elo) in the simulation; the real-world Elo-to-result mapping is the only empirical input; no real tournament's observed opponent sequences are analysed.
- Scope: players, not strategies; chess, not card games.
