---
source_handle: mac1-strat-pokemon-nash-lean
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2607.08692
provenance: source-direct
substrate_confidence: source-direct
---
# Ramos and Soria, From Rules to Nash Equilibria: A Lean 4 Case Study in Game-Theoretic Analysis of a Competitive Trading Card Game (arXiv:2607.08692, 9 July 2026)

Read (PDF text extracted, 13 pp. plus listings): abstract, introduction, data section, Section VI (uncertainty and interpretation), Section VII start, Table II, Section X (threats to validity), conclusion and next steps. The Lean proof listings were not read.

## Summary
Builds a 14 by 14 archetype matchup matrix for the Pokemon Trading Card Game from aggregated tournament results, computes the Nash equilibrium of the (approximately constant-sum) symmetric game by linear programming, and certifies it in Lean 4. Reports a "popularity paradox" and a resampling sensitivity analysis of the equilibrium weights.

## Key passages
- Abstract and data section: data aggregated by a results site, January to February 2026, events of at least 50 players, 14 archetypes; the 14 archetypes cover 69.5% of the field and "all expected win rate computations are normalized over this subfield"; the remaining 30.5% is an "Other" segment. Critical cells are large (Dragapult mirror 2,845 games; Gholdengo versus Dragapult 2,067 games).
- Popularity paradox: most-played deck (15.5% share) has expected win rate 46.7% while a 5.1%-share deck has 52.7%; the equilibrium assigns the most-played deck 0% weight.
- Section VI.B: win-rate cells carry Wilson intervals (plus or minus 1.8 percentage points for the 2,845-game cell, about plus or minus 9 for about 100 games). The authors state these "are not propagated through the Nash equilibrium linear program"; a separate 10,000-iteration script samples each cell from its Wilson interval and recomputes the equilibrium.
- Table II: weights with 95% sensitivity ranges and inclusion rates (fraction of resampled equilibria with nonzero weight), for example one deck 28.7% point estimate, range [1.8%, 32.6%], inclusion 98.3%; another 37.8%, range [0.0%, 48.4%], 96.5%; another 6.0%, [0.0%, 20.4%], 64.3%; the most-played deck 0.0%, range [0.0%, 12.2%], inclusion 22.1%.
- Text: "While the exact support set is fragile (recovered in only 2.1% of iterations)", the core three decks appear in about 96.5% to 98.3% of resampled equilibria and the most-played deck receives zero weight in 77.9% of iterations.
- Section VI: acknowledges that the matrix is "a noisy estimate" (list variation and execution variance); argues asymmetric equilibria of a near-constant-sum game are highly sensitive to matrix drift whereas the symmetric one is the focal point.
- Section X (threats): window is about three weeks and "metagames shift rapidly due to innovation, counter-adaptation, and card availability"; a machine-checked bound says the most-played deck "requires at least 57.6% win rate against all unmodeled archetypes merely to reach 50% overall"; "explicit modeling of the 30.5% 'Other' segment" is listed as future work.
- No out-of-sample test of the equilibrium as advice or forecast is reported; the claims describe the analysed window.
