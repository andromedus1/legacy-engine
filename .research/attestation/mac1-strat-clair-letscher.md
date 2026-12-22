---
source_handle: mac1-strat-clair-letscher
fetched: 2026-12-20
source_url: https://www.stat.berkeley.edu/~aldous/157/Papers/clair.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Clair and Letscher, Optimal Strategies for Sports Betting Pools (Operations Research 55(6), 2007, pp. 1163-1177)

Read (PDF text extracted, 15 pp.): abstract, introduction, Section 2 (pool model and payoff schemes), the sensitivity discussion in Section 3.5, the start of Section 5 and the sensitivity paragraph of Section 5.4, Section 6 (questions). Proofs of Theorems 3.3 and 4.1 not read.

## Summary
Models a pool in which entrants pick winners and the pot goes to the highest score. Entrants are modelled by the fraction picking each outcome; the competitor chooses picks to maximise expected return (chance of winning a share of the pot), which differs from maximising expected score. Applied to online NFL pools (2004 to 2005) and NCAA basketball bracket pools.

## Key passages
- Abstract: "In large pools there can be a significant advantage to picking upsets that differentiate your picks from the crowd"; the derived strategies "significantly outperform strategies based on maximizing score or number of correct picks - often by orders of magnitude".
- Introduction: popular favourites gain "a disproportionate share of entries"; in 2003 about 51% of one million ESPN entrants picked the eventual-favourite Kentucky as champion while only 25,000 picked the actual champion; "there is a crucial distinction between maximizing expected score and maximizing expected return"; solutions are "sensitive to the number of opponents in the pool, generally picking more conservatively in small pools and choosing more upsets in larger pools".
- Section 2.1: the standard payoff scheme gives all the pot to the top scorer (ties split), also a model of winner-take-all with an independent tiebreak.
- Introduction (summary of results): "In larger (thousands of players) pools, crowd avoidance is essential - picking all favorites is one of the few losing bets"; for tournament pools one should pick conservatively in early rounds and upsets in later rounds.
- Section 3.5 (sensitivity to input data, football): the optimal picks "are not sensitive to small changes in N" (pool size), switching gradually from favourites to underdogs as N grows. Perturbing the true win probabilities a_i uniformly within plus or minus 0.01 and recomputing expected return of the chosen picks gave an average weekly coefficient of variation of 2.1% (N = 50), 3.5% (N = 9,000) and 4.2% (N = 170,000); perturbing the crowd pick fractions p_i the same way gave 1.2%, 3.5% and 5.4%; widening to plus or minus 0.05 gave "a five-fold increase ... almost exactly". The authors conclude "in small pools, variations in a_i have more impact, whereas in large pools, variations in p_i make a bigger difference", that values of a_i "could easily be off by more than plus or minus 5%, and therefore computed values of expected return should be read with some caution", and that the relative quality of picks is more stable than the value of expected return. Re-optimising on inputs perturbed by plus or minus 0.05 (20 trials per week, 14 games) placed the chosen picks at rank 1 to 4,412 of 16,384 under the original inputs, median 6.
- Section 5.4 (NCAA): expected return of picks computed with one rating source (798.8) fell to 363.5 under a second rating source and 70.8 under historical seed records; "the best picks remain good when inputs vary, whereas calculated values of expected return are less reliable."
- Section 6: choosing a strategy against one known opponent, and multiple entries, are posed as open questions.
