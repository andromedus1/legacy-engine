---
source_handle: mac2-unit-bober-csgo-ratings
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2410.02831
provenance: source-direct
substrate_confidence: source-direct
title: Skill Issues — An Analysis of CS:GO Skill Rating Systems (Bober-Irizar, Dua, McGuinness; arXiv 2410.02831v1)
---

# Attestation: Bober-Irizar, Dua, McGuinness — Elo, Glicko-2, TrueSkill and an opponent-blind win-rate baseline on professional CS:GO

## Summary

Read from PDF: abstract, introduction, related work, methods (simulator, emulators, acquisition functions), Table I, results and the start of the discussion/limitations. A simulation that feeds recorded professional CS:GO match results to rating "emulators" in an order chosen by an acquisition function, then evaluates win-prediction accuracy on held-out historical matches. Emulators: a naive WinRate baseline, Elo, Glicko-2, TrueSkill (team rating) and TrueSkillPlayers (individual ratings, five per team). Data: hltv.org professional matches (a single dataset).

## Key passages

- Sec III.C (p2): "WinRate is a baseline naive emulator which we introduce ... We keep track of each team's proportion of matches won so far, w(T), and then calculate a 'probability' of A winning ... E[A|B] = (1 + w(A) - w(B))/2. One of the shortcomings of this approach is that a team's win rate is biased by the skill of the teams they have played against; this is addressed by the other emulators."
- Table I (p6), evaluation accuracy with the Random acquisition function (accuracy at 500 / 1000 / 2000 training matches, "roughly 1-4 matches per team", each an average of 100 runs): WinRate 58.8% / 60.5% / 61.9%; Elo 59.3% / 61.0% / 62.3%; Glicko-2 60.1% / 61.4% / 62.6%; TrueSkill 59.1% / 60.8% / 62.2%; TrueSkillPlayers 59.6% / 60.7% / 61.8%; Random emulator about 50%. With the best acquisition function ("Weighted"): WinRate 59.0 / 60.7 / 61.3; Glicko-2 61.2 / 62.4 / 63.1; TrueSkillPlayers 62.1 / 63.2 / 64.1.
- Sec IV (p6): "among the team-based skill rating systems, Glicko2 provides better performance across the board, with greater gains with fewer training matches. This is surprising, as TrueSkill was introduced to address the shortcomings of Glicko2"; per-player TrueSkill "beats all other approaches by around 1%, ... the best achieved average accuracy of 64.1%."
- Sec IV.A (p6-7): sensitivity: TrueSkill parameters matter (a 7.5% accuracy range for the team emulator versus 1.3% for the players emulator across a one-order-of-magnitude grid); "the default values given achieve close to optimal performance in both cases".
- Sec IV.B (p7): "the amount of variance observed run-to-run was a surprising result ... on any given run ... any two skill rating systems could achieve comparable performance - however, there are significant differences between average performance across many runs."
- Sec V.A (p8): limitations: only matchups present in the data can be chosen; matches are not presented in time order, so "the ability of each emulator to model time-varying skill was not tested"; single professional dataset.
- Related work (p1-2): attributes to Dehpanah et al. that incorporating new players deteriorated Elo/Glicko/TrueSkill performance on PUBG, and to Makarov et al. a 62% TrueSkill accuracy on CS:GO.
