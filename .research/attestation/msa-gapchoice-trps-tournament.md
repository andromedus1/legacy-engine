---
source_handle: msa-gapchoice-trps-tournament
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1912.07364
provenance: source-direct
substrate_confidence: source-direct
title: Evaluating one-shot tournament predictions
---

# Attestation: Evaluating one-shot tournament predictions

## Summary

Ekstrom, Van Eetvelde, Ley, Brefeld (arXiv 1912.07364v1): Evaluating one-shot tournament predictions; introduces the Tournament Rank Probability Score (TRPS). Read abstract, introduction and the weighted-TRPS passage; derivations not read. Applies to pre-tournament predictions of full results in sport (football, basketball, tennis examples), handles partial ranking, gives credit for near misses, weightable.

## Key passages

- Abstract: 'TRPS handles partial ranking of teams, gives credit to predictions that are only slightly wrong, and can be modified with weights to stress the importance of particular features of the tournament prediction.'
- Intro: 'The overall quality of these full tournament predictions is usually evaluated on an overly simplistic basis: how well was the actual tournament winner ranked, or how well did the highest predicted teams perform in the end?'
- Intro: Germany 13.5% to win 2018 World Cup example: the same prediction 'also reflects that Germany was predicted not to win the tournament with probability 86.5%'.
- Sec 2: weights w=(R-1,0,...,0) 'ensures that we only consider the prediction of the winner to be important'; w=(0,...,0,R-1) emphasise teams that pass the group stage.
- Abstract: 'predictions from historic tournaments can be optimally combined into ensemble predictions in order to maximize the TRPS for a new tournament.'
