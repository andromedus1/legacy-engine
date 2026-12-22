---
source_handle: mac1-field-ramos-pokemon-replicator
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2607.08692
provenance: source-direct
substrate_confidence: source-direct
---
# Ramos and Soria — From Rules to Nash Equilibria: A Lean 4 Case Study in Game-Theoretic Analysis of a Competitive Trading Card Game (arXiv:2607.08692)

Read: abstract, introduction start, section VII.A (replicator dynamics) and VII.B (preliminary directional check), the limitations paragraph and conclusion (PDF pp.1-2, 7-8, 11). Sections on the Lean formalisation, Nash computation and rules layer were not read. The paper states it "has been submitted to the IEEE for possible publication" (a preprint; no peer-review status is given).

## Summary
Applies replicator dynamics to the observed share vector of 14 Pokemon TCG archetypes using a 14x14 pairwise matchup matrix from Trainer Hill (January-February 2026, events of 50+ players), as single-step directional statements, together with a Nash computation, and reports a one-day directional check against later trend data.

## Key passages
- Data (abstract): "Trainer Hill data (January-February 2026, 50+ player events) over 14 archetypes and their full pairwise matchup matrix"; "the most played deck (Dragapult, 15.5% share) has only 46.7% expected win rate, while Grimmsnarl (5.1% share) achieves 52.7%."
- Sec VII.A: replicator form "x_i-dot = x_i (f_i(x) - f-bar(x))"; "Our Lean implementation uses discrete-time Euler steps; all verified results are single-step directional statements from the observed share vector." The classification gives "5 growing and 9 shrinking archetypes"; the sign "depends only on f_i - f-bar, not on dt".
- Sec VII.A: "the single-population replicator model is therefore valid as a description of macroshare dynamics only under a specific epistemic regime: an approximately homogeneous player population, largely unstructured matchmaking, and open, centralized information flow (public results and 'net-decking') that lets the whole field imitate recent winners ... it is an assumption, not a theorem." Outputs are presented "as population-level directional diagnostics, not as predictions about any individual's rational choice".
- Sec VII.B, Preliminary Directional Check: "two of three directional predictions were confirmed against Trainer Hill trend data one day after the analysis window: Mega Absol and Gardevoir both showed upward trending as predicted. However, Grimmsnarl showed downward trending despite highest fitness - a secondary effect of Mega Absol's rise creating predation pressure on Grimmsnarl (Mega Absol beats Grimmsnarl 61.4%)." The authors conclude "one-step predictions do not capture iterated dynamics where a rising counter-deck suppresses its prey. Iterated replicator simulation over many steps would be needed."
- Conclusion: the single-step directional predictions "are falsifiable against future data"; "While single-step replicator dynamics have inherent limitations (Section VII)".
- Ban mention (introduction, contributions paragraph): the formalization "future-proofs the framework for counterfactual analysis (e.g., 'what if a card is banned?')"; no ban analysis is reported in the sections read.
- Payoff caveat (abstract): the Nash "suboptimal" reading "remains relative to a single-match payoff model that omits Swiss and consistency incentives".
- Lessons section: "data-entry errors are the dominant failure mode: of the 14 bugs caught by Lean during development, 11 were incorrect transcriptions of matchup percentages".
- No share-forecast error metric, baseline persistence comparison or multi-window backtest is reported in the sections read; the check is three directional calls over one day.
