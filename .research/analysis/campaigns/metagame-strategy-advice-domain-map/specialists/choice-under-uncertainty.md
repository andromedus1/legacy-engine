---
provenance: agent-synthesis
updated: 2026-12-19
facet: choice-under-uncertainty
campaign: metagame-strategy-advice-domain-map
---

# Choice under uncertainty — from uncertain field and payoff estimates to one chosen strategy (job 5)

A neutral landscape of approach families. No family is ranked or recommended. Substrate depth: every source below was read at abstract / record-page / tool-extract depth (attestations carry `substrate_confidence: search-summary`); none was read as full text. Claims therefore describe what each source says it does, not whether it works on the target problem. Only one source (the card-game equilibrium article) applies a family to a deck-choice setting with real data; the rest are cross-field.

## Jobs and outcomes (in the field's terms)

- **Job 5 as posed:** given an estimated field (usage shares of rivals' strategies) and an estimated pairwise payoff table (win probability of row vs column), name one strategy to bring.
- Outcomes people seek in different communities: highest average win rate against the field; protection against a bad draw of field or payoff; a chance of finishing at the top rather than a good average; advice that survives rivals reacting to it; avoiding disappointment after choosing the apparent best.
- The families differ first in *what question they treat as the question*: "what is best against this field?", "what is best if my estimates are wrong?", "which option is truly best, and how sure am I?", "what will the field become once everyone reasons about it?", "what finishes highest in this event format?", "what should the human decide given the trade-offs?"

## Decision dimensions with values (reusable across families)

| Dimension | Values observed |
|---|---|
| Treatment of field | fixed point estimate; distribution/scenarios; adversarial set; endogenous (solved jointly); dynamic (evolves) |
| Treatment of estimate error | ignored; shrunk by prior; bounded set (worst case); ambiguity set around a reference distribution; sampled adaptively; shown to the human |
| Objective | expected payoff; expected utility; worst case; worst-case regret; tail-average of bad outcomes; probability of exceeding threshold; probability of finishing first; stability against deviation; ranking position |
| Output form | single option; ranked list; mixture over options; set of non-dominated options; vulnerability scenarios plus trade-offs |
| Needs a prior | yes (Bayesian correction) / no (minimax family) / reference distribution (DRO) |
| Strategic reflexivity | none (field exogenous); equilibrium (mutual best response); bounded-depth reasoning; evolutionary |
| Tournament structure | ignored; encoded as utility/threshold; encoded as multi-stage |
| Sampling control | passive (data given); active (analyst picks what to observe next) |
| Decision owner | algorithm; human using algorithm output |

## Approach families described natively

### F1. Expected-value / expected-utility choice against an estimated field (best response to the empirical field)
*Native concepts:* alternatives, states, expected net present value or expected utility, ranking by estimated value. *Optimises:* estimated expected payoff. *Inputs:* value estimates per alternative. *Uncertainty:* the families below exist largely because this one takes estimates at face value. In decision analysis, alternatives are ranked by estimated values such as expected NPV or utility [msa-choice-smith-winkler]{303}. *Where used:* decision analysis generally; as the implicit default of "pick the top row" {inferred: the sources describe the ranking-by-estimate practice as the object of critique rather than naming users}.

### F2. Selection-bias-aware choice (optimizer's curse / winner's curse / Bayesian skepticism)
*Native concepts:* postdecision surprise, disappointment, winner's curse, conditional (on-selection) inference. *Optimises:* an honest estimate of the chosen option's value, or an adjusted ranking. If one picks the highest estimate, the chosen option's realised value tends to fall short of its estimate even when estimates are unbiased, because of selection itself [msa-choice-smith-winkler]{303}. The same effect is stated as options being more likely selected when their effectiveness is overestimated, biasing selected estimates upward and invalidating conventional confidence intervals; the authors build estimators and intervals valid for the selected option [msa-choice-andrews-winners]{304}. *Inputs/assumptions:* the Bayesian remedy adjusts value estimates ("disciplined skepticism") [msa-choice-smith-winkler]{303}; the prior it needs is not described at abstract depth (unknown). *Where used:* decision analysis; program/neighbourhood selection in economics [msa-choice-andrews-winners]{304}.

### F3. Ranking-and-selection / best-arm identification
*Native concepts:* arms, fixed-confidence vs fixed-budget, error probability, sample complexity, stopping rules. *Optimises:* probability of identifying the best m options, or the sampling effort needed to certify them. The framework studies identifying the m best arms rather than minimising regret, in two settings, with lower bounds and stopping rules with guaranteed error probabilities [msa-choice-kaufmann-bai]{305}. *Assumption (extends):* the analyst can choose what to sample next; with tournament results given and fixed, this adaptive-sampling lever may be unavailable. *Uncertainty:* explicit error-probability guarantees. *Where used:* sequential experimentation / bandit theory [msa-choice-kaufmann-bai]{305}. Applicability to passively observed, uncontrolled tournament data is unknown from these sources.

### F4. Worst-case and regret rules (maximin, minimax regret, robustness radius)
*Native concepts:* maximin (Wald), minimax regret (Savage), robust optimisation. *Optimises:* the worst-case value or worst-case shortfall versus the best action in each state, over a set of states or payoff tables the analyst declares possible. *Inputs:* an uncertainty set, not a prior. *Uncertainty:* treated as a set. Savage's regret proposal arose because minimax applied to negative expected utility can lead a decision maker to ignore even extensive information [msa-choice-sadler-minimax-regret]{308}. Info-gap's robustness model is argued to be a special case of Wald's maximin and inherently local [msa-choice-sniedovich-infogap]{307}.

### F5. Distributionally robust and risk-measure approaches (DRO, CVaR)
*Native concepts:* ambiguity set around a reference distribution, risk aversion, chance constraints, value-at-risk, conditional value-at-risk. *Optimises:* a risk-adjusted or worst-case-over-distributions expected outcome. DRO is surveyed as relating robust optimisation, risk-aversion and chance-constrained optimisation [msa-choice-rahimian-dro]{306}. CVaR proposes minimising conditional value-at-risk rather than VaR when optimising or hedging a portfolio; low CVaR implies low VaR; the authors say it can optimise percentiles outside finance [msa-choice-rockafellar-cvar]{309}. *Inputs:* a scenario set or reference distribution plus a radius/confidence level (details of ambiguity-set constructions unknown at this depth). *Where used:* operations research, finance. This family is the bridge between F1 (one distribution) and F4 (all distributions).

### F6. Equilibrium / meta-game solving and empirical game-theoretic analysis (EGTA)
*Native concepts:* symmetric game, payoff matrix, mixed-strategy Nash equilibrium, epsilon-Nash, regret of a profile, equilibrium selection, empirical game induced from noisy data. *Optimises:* stability — a mix at which no strategy gains by deviating; the HSReplay article treats archetype win-rates against each other as the payoff matrix and reads the equilibrium usage as the "optimal mix", offering a population interpretation as well as an individual-randomising one [msa-choice-hsreplay-gametheory]{300}. *Inputs:* the full pairwise table (including an "Other" bucket in the card-game instance) [msa-choice-hsreplay-gametheory]{300}. *Uncertainty:* in EGTA, payoffs are induced from noisy and/or sparse data and the default estimator is a sample average; the binary evaluated/unevaluated profile view is called overly coarse [msa-choice-wellman-egta-survey]{312}. A claimed bound-type result: a Nash equilibrium of the meta-game is an approximate Nash equilibrium of the true game, with the sample-size requirement posed as a question [msa-choice-tuyls-generalised]{313}. *Where used:* multi-agent AI evaluation (AlphaGo, poker, Colonel Blotto played by humans) [msa-choice-tuyls-generalised]{313}; a game-analytics article for a card game [msa-choice-hsreplay-gametheory]{300}.

### F7. Dynamical / response-graph / ranking solution concepts (replicator dynamics, α-Rank, Nash clustering)
*Native concepts:* evolutionary dynamics, Markov-Conley chains, stochastically stable distribution, transitive vs cyclic structure, niching. *Optimises:* a ranking or population-level long-run support rather than one equilibrium. α-Rank applies evolutionary dynamics to empirical games and returns a ranking, with polynomial-time computation in the number of pure strategy profiles, in contrast to intractable general-sum Nash computation [msa-choice-omidshafiei-alpharank]{310}. The EGTA survey notes the stochastically stable distribution is unique and tractable, replicator dynamics may cycle or fail to converge, and Nash non-uniqueness causes an equilibrium selection problem [msa-choice-wellman-egta-survey]{312}. Balduzzi et al. separate approximately transitive games (self-play yields steady improvement) from nontransitive ones with strategic cycles where "there is no clear objective" [msa-choice-balduzzi-openended]{311}. *Where used:* AI agent evaluation. *Note:* a deck-choice analogue would be "which strategies persist when usage follows payoff" {extends}.

### F8. Bounded-depth reasoning / anticipating adaptation (level-k, cognitive hierarchy)
*Native concepts:* steps of reasoning, frequency f(k), initial play before learning. *Optimises:* best response to a modelled distribution of rivals' reasoning depth rather than to equilibrium. The cognitive-hierarchy model relaxes mutual consistency, keeping best response; with Poisson f(k) it reports a better fit than Quantal Response Equilibrium [msa-choice-chong-cognitive-hierarchy]{314}. *Inputs:* a reasoning-depth distribution parameter. *Where used:* experimental/behavioural economics, one-shot games. Evidence on metagame data: unknown. A metagame-flavoured observation: archetype choice becomes more varied (higher entropy) during periods of change and before dominant decks emerge [msa-choice-zuparic-entropy]{302} {inferred: consistent with a field not yet at equilibrium, but the source does not test level-k}.

### F9. Tournament-structure-aware objectives (top-finish probability, variance preference, multi-stage)
*Native concepts:* relative ranking payoff, contest, stopping/risk-taking, advancement thresholds. *Optimises:* probability of a rank, not mean payoff. A contest-theory model where only relative position matters finds risk-taking in equilibrium (players choose when to stop a risky process; highest stopping point wins) [msa-choice-seel-strack]{316}; this is about contestants' risk choices, by analogy only {extends}. A course blog argues multi-day structure (large field, cut, top-8) shifts the goal from the deck strongest across the field to one that advances and is favoured in the later, differently composed field; the example uses assumed matchup rates, is labelled speculative, and the author suggests Monte Carlo simulation would be needed [msa-choice-cornell-nash-blog]{301}. *Evidence:* argued, not demonstrated on data.

### F10. Portfolio-style hedging
*Native concepts:* diversification, downside-risk optimisation. CVaR is explicitly an optimise-or-hedge-a-portfolio tool [msa-choice-rockafellar-cvar]{309}. In a one-strategy-per-event setting the natural "portfolio" is a mixture over events or over a lineup; whether sources apply it to strategy choice is unknown (documentation gap; no fetched source covers multi-deck lineup formats).

### F11. Human-in-the-loop trade-off presentation (robust decision making, scenario discovery)
*Native concepts:* deep uncertainty, plausible futures, vulnerability clusters, trade-off analysis. *Optimises:* not an algorithmic objective; judged against goals set by decisionmakers (e.g., a failure if costs are 20% above best estimate). Runs models hundreds to thousands of times, derives scenarios by clustering cases to reveal where a plan fails, runs probabilistic analysis "backward" (what assumptions would justify option X), and iterates with decisionmakers who make the final call on trade-offs [msa-choice-rand-rdm]{315}. The brief does not say how robustness is measured (unknown from this source). *Where used:* planning under deep uncertainty (water, insurance policy examples) [msa-choice-rand-rdm]{315}.

## Scenarios, including adverse and correction paths

1. **Top-estimate pick disappoints (adverse, F1→F2).** The apparent best option has the best estimate partly because its noise was favourable; realised value falls short [msa-choice-smith-winkler]{303}. Correction path: shrinkage/Bayesian adjustment or selection-corrected intervals [msa-choice-smith-winkler]{303} [msa-choice-andrews-winners]{304}.
2. **Equilibrium advice sensitive to specification (adverse, F6).** In the card-game article, dropping the "Other" column changed the most-played recommendation; the strong recommendation for one deck may come from its win rate vs "Other" [msa-choice-hsreplay-gametheory]{300}. Correction path: the author's own caveats (averages over all players regardless of skill, small win-rate differences, usage rates changing over time) [msa-choice-hsreplay-gametheory]{300}.
3. **Equilibrium non-unique or cyclic (adverse, F6/F7).** Selection problem; replicator dynamics may cycle [msa-choice-wellman-egta-survey]{312}. Correction path: dynamical concepts that yield a ranking [msa-choice-omidshafiei-alpharank]{310}.
4. **Worst-case rule too pessimistic or ignores data (adverse, F4).** Savage's concern that minimax can ignore extensive information; later argument that minimax regret is more resilient [msa-choice-sadler-minimax-regret]{308}.
5. **Event format rewards a different pick (F9).** Option best on average is not the one that advances then wins later rounds [msa-choice-cornell-nash-blog]{301}.
6. **Human override (F11).** Decisionmakers weigh near-term difficulty against future vulnerability and make the call [msa-choice-rand-rdm]{315}.

## Evidence by level per family
Levels: designed/advocated (D), documented (Doc), demonstrated on data (Dem), independently measured (Ind). "unknown" = not found in fetched sources, not a claim of absence.

| Family | D | Doc | Dem | Ind |
|---|---|---|---|---|
| F1 EV vs field | — | yes (as practice critiqued) [msa-choice-smith-winkler]{303} | unknown | unknown |
| F2 selection-bias | yes [msa-choice-smith-winkler]{303}[msa-choice-andrews-winners]{304} | yes [msa-choice-smith-winkler]{303}[msa-choice-andrews-winners]{304} | yes, in economic program-selection applications [msa-choice-andrews-winners]{304} | unknown |
| F3 best-arm ID | yes [msa-choice-kaufmann-bai]{305} | yes, theory [msa-choice-kaufmann-bai]{305} | unknown for tournament data | unknown |
| F4 minimax / regret | yes [msa-choice-sadler-minimax-regret]{308} | yes [msa-choice-sniedovich-infogap]{307}[msa-choice-sadler-minimax-regret]{308} | unknown | unknown |
| F5 DRO/CVaR | yes [msa-choice-rahimian-dro]{306}[msa-choice-rockafellar-cvar]{309} | yes [msa-choice-rahimian-dro]{306}[msa-choice-rockafellar-cvar]{309} | unknown for strategy choice | unknown |
| F6 equilibrium/EGTA | yes [msa-choice-hsreplay-gametheory]{300}[msa-choice-wellman-egta-survey]{312} | yes [msa-choice-wellman-egta-survey]{312}[msa-choice-tuyls-generalised]{313} | yes in AI-agent games [msa-choice-tuyls-generalised]{313}; one card-game article [msa-choice-hsreplay-gametheory]{300} | unknown (the card-game article's recommendations not independently tested in fetched sources) |
| F7 dynamics/ranking | yes [msa-choice-omidshafiei-alpharank]{310}[msa-choice-balduzzi-openended]{311} | yes [msa-choice-omidshafiei-alpharank]{310}[msa-choice-wellman-egta-survey]{312} | yes in AI-agent benchmarks [msa-choice-omidshafiei-alpharank]{310} | unknown |
| F8 level-k/CH | yes [msa-choice-chong-cognitive-hierarchy]{314} | yes [msa-choice-chong-cognitive-hierarchy]{314} | yes, lab one-shot games [msa-choice-chong-cognitive-hierarchy]{314} | unknown; mixed standing reported only by an unfetched search summary |
| F9 tournament-structure | yes [msa-choice-cornell-nash-blog]{301}[msa-choice-seel-strack]{316} | partial (theory by analogy) [msa-choice-seel-strack]{316} | unknown | unknown |
| F10 portfolio hedging | yes (finance) [msa-choice-rockafellar-cvar]{309} | unknown for strategy choice | unknown | unknown |
| F11 trade-off presentation | yes [msa-choice-rand-rdm]{315} | yes [msa-choice-rand-rdm]{315} | yes in planning case examples [msa-choice-rand-rdm]{315} | unknown |

## Disconfirming analysis
- *Against "expected value vs the estimated field is adequate":* the optimizer's/winner's-curse sources say selection on noisy estimates is itself biased [msa-choice-smith-winkler]{303} [msa-choice-andrews-winners]{304}. Search for the opposite (conditions under which the curse is negligible): the abstract-level sources give none beyond a hint that magnitude depends on separation of alternatives (erratum, unread) — unresolved.
- *Against equilibrium advice for real fields:* the only deck-choice instance concedes averages over all skills, shifting usage, and specification sensitivity [msa-choice-hsreplay-gametheory]{300}; the EGTA survey lists selection problem, cycling and non-convergence [msa-choice-wellman-egta-survey]{312}; cognitive-hierarchy work relaxes equilibrium because players are not assumed in equilibrium [msa-choice-chong-cognitive-hierarchy]{314}. Counter-evidence for equilibrium: a claimed approximation result linking meta-game and true-game equilibria [msa-choice-tuyls-generalised]{313}, which presupposes adequate sampling.
- *Against worst-case rules:* pessimism critiques [msa-choice-sadler-minimax-regret]{308}; locality critique of info-gap [msa-choice-sniedovich-infogap]{307}. Counter: the EGTA survey says outside zero-sum games worst-case assumptions "do not capture the interests of other players" [msa-choice-wellman-egta-survey]{312}, i.e., in a symmetric zero-sum-like deck game worst-case is better matched {inferred: from the survey's carve-out; not tested}.
- *Against "tournament-structure matters":* the only fetched deck-specific argument is a student blog with assumed numbers [msa-choice-cornell-nash-blog]{301}; the contest-theory source concerns contestants' risk-taking in a different model [msa-choice-seel-strack]{316}. No source disconfirms it; none confirms it on data.

## Contradictions
- **Equilibrium as the answer vs equilibrium as a poor description of present play.** Position A: equilibrium mix is the "optimal mix" to approximate, with actual play compared against it to label over/underplayed decks [msa-choice-hsreplay-gametheory]{300}. Position B: equilibrium is a static concept with selection problems and may not be reached; a dynamical concept or bounded reasoning is preferred [msa-choice-omidshafiei-alpharank]{310} [msa-choice-chong-cognitive-hierarchy]{314}. {contested: field-level; not adjudicated here}
- **Minimax regret and the value of information.** Savage-lineage view that regret repairs maximin's disregard for information vs Parmigiani's claim that regret shares the flaw; Sadler argues regret is more resilient [msa-choice-sadler-minimax-regret]{308}. Stated side by side; not resolved.
- **Info-gap as maximin.** Sniedovich says info-gap is a maximin model [msa-choice-sniedovich-infogap]{307}; a rebuttal from info-gap proponents was not fetched (acquisition gap).

## Open questions and evidence absences
- No fetched source tests any family's *advice* against later tournament results (job 6 link); evidence "unknown", not absent.
- How strongly small samples degrade each family's choice (F6 bound requirements; F2 prior needs) is not established at the depth read.
- Whether adaptive sampling (F3) has an analogue when the analyst cannot choose matches.
- Whether top-finish objectives (F9) change the chosen strategy materially versus mean-win-rate objectives; only argued by example.
- Multi-deck lineup/ban formats and mixed-strategy advice for a single player (a mixture is not directly playable in one event) — no fetched source.
- Interaction of families: e.g., selection correction applied before equilibrium solving — not found.

## Vocabulary (same concept, different terms)
- *Pick top noisy estimate then disappointed:* optimizer's curse (decision analysis) = winner's curse (economics/statistics) = postdecision surprise [msa-choice-smith-winkler]{303} [msa-choice-andrews-winners]{304}.
- *Option:* alternative / arm / agent / strategy / pure strategy / archetype / plan.
- *Pairwise payoff table:* payoff matrix / empirical game / meta-game / crosstable [msa-choice-hsreplay-gametheory]{300} [msa-choice-tuyls-generalised]{313}.
- *Worst-case shortfall:* regret (decision theory) = deviation gain / NE-regret (EGTA) [msa-choice-wellman-egta-survey]{312}.
- *Uncertainty about distribution:* ambiguity (DRO) = deep/severe uncertainty (RDM, info-gap) [msa-choice-rand-rdm]{315} [msa-choice-sniedovich-infogap]{307}.
- *Uncertain situations as cases:* scenarios (RDM), states of nature (decision theory), profiles (EGTA).
- *Tail risk:* CVaR / expected shortfall {inferred: synonym, not stated in the fetched page}.

## Categories possibly not captured by the six jobs
- **Mixed vs pure advice:** equilibrium families output mixtures; a competitor plays one strategy per round or per event, so a translation step (randomisation across rounds/events, lineup selection) sits between jobs 5 and the action.
- **Reflexivity of advice:** published advice itself changes the field (HSReplay's equilibrium is framed as a mix everyone approximates [msa-choice-hsreplay-gametheory]{300}); no job covers advice-induced field shift.
- **Active data acquisition / what to scout or test next** (F3's lever) is not among the jobs.
- **Competitor skill/pilot effects** in the payoff (the card-game article's averages ignore skill) [msa-choice-hsreplay-gametheory]{300}.
- **Communication/presentation of uncertainty** to the human (F11) as an explicit job.

## Revisit if
- Full texts are acquired for the abstract-depth sources (especially Smith & Winkler, Andrews et al., the EGTA bound paper, Rahimian & Mehrotra).
- A source applying any family to real tournament data with later-results validation is found.
- Another facet's findings on job 3 (small-sample estimation) or job 2 (field estimation) change what uncertainty these families receive.
