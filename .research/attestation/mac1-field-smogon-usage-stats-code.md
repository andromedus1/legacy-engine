---
source_handle: mac1-field-smogon-usage-stats-code
fetched: 2026-12-20
source_url: https://github.com/smogon/usage-stats
provenance: source-direct
substrate_confidence: source-direct
---
# Smogon usage-stats repository (README, src/common.ts, src/StatCounter.ts, start of src/TierUpdate.ts)

Read: the whole README; src/common.ts weighting and victoryChance functions; src/StatCounter.ts header, processBattle (weight assignment, encounter matrix) and counters; the header of src/TierUpdate.ts. Raw files fetched from the repository's main branch. The remainder of StatCounter (output formatting, metagame analysis) and of TierUpdate (threshold logic) not read.

## Summary
Open code that compiles monthly usage statistics from a Pokemon battle server's logs, optionally weighting each team by the probability that its player's rating exceeds a cutoff, and builds an "encounter matrix" of what met what within battles. A separate script turns one to three months of usage into tier moves.

## Key passages
- Pipeline (README): logs are stored by month, tier and day; a log reader gathers per-battle intermediate files; "At the end of the month ... we run StatCounter, which reads in the intermediate file and does all the counting necessary to generate usage statistics, lead statistics, and metagame analyses." The usage window is a calendar month of logs.
- Weighting function (common.ts): `weighting(rating, deviation, cutoff)` returns `(erf((rating - cutoff) / deviation / sqrt(2)) + 1) / 2` - the normal-model probability that the player's true rating exceeds the cutoff - and returns 0 "if deviation > 100 && cutoff > 1500". Commented alternatives in the code: a logistic weighting and an extreme-value weighting.
- StatCounter tallies three counters per species, `raw`, `real` and `weighted`; weights come from the player's rating and rating deviation recorded for the battle (`rpr`, `rprd`).
- Missing ratings (StatCounter): "if there's a ladder error, we have no idea what the player's rating is, so treat like a new player": weight computed as if rating 1500, deviation 130; if the battle's outcome is known, rating 1540.16 (win) or 1459.84 (loss) with deviation 122.86.
- Cutoff choice: the cutoff is a command-line argument (`node dist/StatCounter.js gen9ou 1500`; "Unweighted" is cutoff 0); the README lists runs at 0, 1500, 1630/1695 and 1760/1825 and a `--partial` mode producing only the 1630/1695 files.
- Encounter matrix (StatCounter): per ordered pair of species, counts of thirteen in-battle outcomes (KO, switch, etc.); "encounter Matrix is weighted by the inferior player" (weight is the minimum of the two players' weights); battles involving a bot are skipped.
- Bots excluded from counts: battles where both players are bots are dropped; bot players' teams are not counted.
- TierUpdate (README and header): "From one to three months of usage", with different drop/rise thresholds for one, two and three months (README examples: 1.53% quick drop with one month, 2.28% with two, 4.52% rise/drop with three).
- The repository contains no code or text evaluating how well the weighted shares predict later shares or later results.
