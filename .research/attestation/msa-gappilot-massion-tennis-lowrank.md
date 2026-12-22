---
source_handle: msa-gappilot-massion-tennis-lowrank
fetched: 2026-12-19
source_url: https://dial-mem.test.bib.ucl.ac.be/bitstreams/8cf8d3df-4f99-4565-b0e5-4581e9cb6f64/download
provenance: source-direct
substrate_confidence: source-direct
---
# Massion — Tennis matches outcome prediction via low-rank approaches (UCLouvain master's thesis, 2021-22)

Read abstract, introduction and overview chapters (text extracted; later chapters' results not read in full). Master's thesis, not peer reviewed.

## Summary
Postulates a true winning-probability matrix between players generating all match results and recovers it by (1) low-rank matrix completion, (2) low-rank MAP on probabilities, (3) Bradley-Terry-Luce ratings with a low-rank MAP, optionally by tournament. Data: 46,652 ATP matches 2000-2016.

## Key passages
- Abstract: "The work postulates the existence of a true winning probability matrix which generates the results of all matches"; BTL formulation "reduces the number of constraints and allows for the inclusion of one more feature in the model such as the tournament".
- Overview: low-rank hypothesis "means that there exists a hidden structure in the matrix which limits its number of degrees of freedom. The hope is to reveal some main types of players, or type of tournaments, which should give the same kind of results."
- Overview: tennis chosen because it is individual and has less year-to-year variability "in contrast to a team sport where the team composition is changing every year".
- Abstract: for prediction accuracy, winning probabilities "need to be clipped to zero or one"; hence symmetric priors are irrelevant in the MAP framework (thesis result).
- Related work cited: an earlier tennis study found players more predictable in Grand Slams and predictions stuck at about 70% accuracy.
