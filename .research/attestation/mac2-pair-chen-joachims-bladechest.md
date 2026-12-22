---
source_handle: mac2-pair-chen-joachims-bladechest
fetched: 2026-12-20
source_url: https://www.cs.cornell.edu/people/tj/publications/chen_joachims_16a.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Chen and Joachims — Modeling Intransitivity in Matchup and Comparison Data (WSDM 2016)

Read in full (extracted text of the 10-page PDF: sections 1-5, Tables 1-3, figures' captions; figure curves themselves not readable in text).

## Summary
Bradley-Terry extended with a multi-dimensional "blade" and "chest" vector per player; matchup function from distances or inner products; plus a per-player strength bias. Trained by maximum likelihood on win/loss counts per pair with stochastic gradient, one regularisation weight and dimension d tuned on validation. Evaluated on StarCraft II, DotA 2, ATP tennis, peer grading, ratings and elections, plus a matrix-recovery simulation.

## Key passages
- Sec 3.2: blade-chest-dist M(a,b) = ||b_blade - a_chest||^2 - ||a_blade - b_chest||^2 (+ gamma_a - gamma_b); blade-chest-inner M(a,b) = a_blade.b_chest - b_blade.a_chest (+ bias). Theorem 1: any matchup matrix can be represented if dimension d >= number of items n. Sec 3.4: regulariser pushes each player's blade and chest vectors together; "under heavy regularization, it tends to make our gadget degenerate to the original Bradley-Terry model".
- Sec 4.2 setup: random split 50% train, 20% validation, 30% test of individual matches, repeated 10 times; baselines are Bradley-Terry and a "naive baseline" whose probability is written Pr(a beats b) = (n_a+1)/(n_a+n_b+2) with one added to each count; the text introduces it as estimating "the chance of winning of each player based on their previous matches" and in Sec 4.5 describes it as one that "simply memorizes what happened in the training matches" (whether the counts are per pair is not fully explicit in the definition).
- Sec 4.3.1 StarCraft II (aligulac): WoL 4,381 players and 61,657 games; HotS 2,287 players and 28,582 games. "our best model boosts the test accuracy by about 5%"; "a substantially higher dimension is needed ... than the two-dimensional model that is sufficient for rock-paper-scissors".
- Sec 4.3.2 DotA 2: 757 teams, 10,442 matches; "limited but significant boost" in log-likelihood, "little improvement in test accuracy over Bradley-Terry"; authors suggest team format smooths out low-level intransitivity.
- Sec 4.4 ATP tennis 2005-2012: 742 players, 23,806 games; "small boost over the Bradley-Terry baseline ... on log-likelihood, but no boost in terms of test accuracy"; two explanations offered (selection of all-round players; seeded brackets with large ranking gaps in early rounds).
- Sec 4.5: matrix recovery from a 35 x 35 expert matchup table (Street Fighter), uniform sampling of 5,000-25,000 matches; the blade-chest models clearly beat baselines; in a randomised 35-player matrix with no strength structure, "the naive baseline that simply memorizes what happened in the training matches approaches the accuracy of our models as the size of the training set increases, while Bradley-Terry is almost unusable".
- Sec 4.6, Tables 1-2: rank aggregation datasets; differences between B-T and best blade-chest are mostly in the third or fourth decimal of log-likelihood and accuracy; authors conclude "some, but not much intransitivity".
- Sec 2, footnote 3: an earlier explicit-intransitivity model using a two-dimensional vector per player and a +/-1 favoured variable "was generally below the baselines".
- Sec 2 (related work): a statistical model of dominance in caribou "can actually handle intransitivity, but it relies on getting explicit additional features like age, gender and antler size, and can only handle two of those features at a time"; the authors' own method uses only win/loss results "without using any features of the items themselves".
- Sec 4.3.1: WoL and HotS are treated separately because HotS "adds more options for the players and is often considered as a different game"; many of the competitions pair players by random draw without seeding.
