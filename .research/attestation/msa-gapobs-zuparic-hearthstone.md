---
source_handle: msa-gapobs-zuparic-hearthstone
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2008.07663
provenance: source-direct
substrate_confidence: source-direct
---
# Zuparic, Khuu, Zach 2020 — Information theory and player archetype choice in Hearthstone (arXiv:2008.07663v2)

Read: abstract, introduction, data section start (2.1), section 3.2 weightings, discussion start, Figure 10 text (PDF pp.1-3, 12-19).

## Summary
Uses weekly crowd-sourced Hearthstone archetype frequency and win-rate reports (Vicious Syndicate Data Reaper, reports 30-149 ≈ 3 years) to compute entropy of archetype choice and tests how much of current choice is explained by a simple conditional-choice rule based on the previous period's frequencies and win-rates.

## Key passages
- Abstract: "Applying the archetype frequencies to analyse the system's Shannon entropy ... we are able to demonstrate the effects of increased player experimentation before popular decks and tactics emerge. ... constructing conditional probabilities that simulate understandable player behaviour, we analyse the system's information storage and test the explain-ability of current player choice based on previous decision-making."
- Sec 2.1: "To contribute game data, players are asked to install a small plugin that records their game play ... During any week between 2000 to 5000 players contributed game data" (self-selected contributors).
- Sec 3.2: "This work is guided by the assumption that player decision-making is solely influenced by comparing past archetype frequencies and/or win-rates to adjust choices accordingly"; P(X_Ti | X_(T-1)j) = eps(i) P(X_Ti) K(i|j); a class-change hurdle term simulates the resource cost of switching character class.
- Sec 3 (Fig.10 discussion): "For most time periods, Figure 10 shows that this simple principle explains approximately 20% of the Hearthstone meta." AIS (explained information) drops "dramatically immediately after large changes".
- Discussion: entropy spikes after system-wide changes, 'implied a marked escalation in deck construction experimentation after change had been initiated'.
