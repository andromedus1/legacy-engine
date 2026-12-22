---
source_handle: mac3-grain-janusz-aaia18
fetched: 2026-12-21
source_url: https://annals-csis.org/Volume_15/drp/pdf/386.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Toward an Intelligent HS Deck Advisor: Lessons Learned from AAIA'18 Data Mining Competition (Janusz et al.; FedCSIS position papers 2018, pp. 189-192)
---

# Attestation: Janusz et al. — predicting win rates of card decks from component vectors

## Summary

Whole four-page paper read. Summarises a prediction challenge: win rates of new decks (played by bots) from card-count vectors, and compares four deck representations. The decks are lists of components with no grouping step; the closest fetched example of modelling outcomes from the component vector directly.

## Key passages

- Sec II: training data "299680 games played between four bots which used 400 decks"; 200 further decks as test, win rates "computed based on 300000 simulated play-outs"; "The decks were created by randomly mutating a set of 13 deck archetypes that at the time of the competition were commonly used in ladder matches by human players". Four bot configurations differing in time per move and hidden-information access.
- Table I (final RMSE): rank 1 5.5734, rank 2 5.6482, rank 3 5.6676, rank 4 5.6962, rank 5 5.8474, baseline rank 26 8.8645; the baseline is "a fully-connected neural network with two hidden layers, trained on the bag-of-cards representations of decks". 204 teams registered, 82 submitted at least one scored solution.
- Sec II-B: top solutions were ensembles of regression models; the winners "combined linear regression with deep neural networks"; many top teams used bag-of-cards vectors "augmented using aggregated card properties". "none of the top 20 teams used information from game logs to augment their representations of decks."
- Sec III-B: "Only the bag-of-cards method allows to identify all deck archetypes which we used to generate the data (12 visible groups of decks for nine hero classes and one mixed group...)". Representation built from an online deck database merged two Hunter archetypes (FaceHunter and AggroBeast) that "share significant portion of cards and have a similar game plan". Game-log representation: "there are no clusters with mixed decks from different hero classes."
- Table II (RMSE, representation BC / DD / TD / GL): GPR 5.812 / 7.059 / 7.768 / 9.274; SVR 6.185 / 7.107 / 7.435 / 7.873; MLP 7.035 / 6.823 / 8.573 / 8.018; KNN 10.158 / 9.152 / 9.348 / 8.960. Concatenations with GPR: BC+DD+TD+GL 5.465; BC+DD 5.503; BC+TD 5.733; BC+GL 5.629. BC = bag-of-cards, DD = deck database, TD = card text, GL = game logs.
- Sec III-C: "The most disappointing were results of the representation based on game logs."
