---
provenance: agent-synthesis
updated: 2026-12-20
facet: gap-refresh2
campaign: metagame-strategy-advice-domain-map
mode: refresh
---

# Gap refresh 2: four candidate approach families

Neutral landscape; no ranking. Each candidate is described in its home field's terms. Evidence levels: advocated, documented, demonstrated by proposers, independently measured. No fetched source applies any of the four to competitive-game or tournament data.

## (a) Distribution-only historical borrowing — status: found

- **Native concepts:** empirical (predictive) prior for the between-study heterogeneity SD tau; hyperparameter of a prior estimated from past meta-analyses; normal-normal hierarchical model (NNHM); mixture of informative and vague priors [msa-gap2-roever-heterogeneity]{900}.
- **Principle:** fit a distribution to how much effects vary across many past analyses, and use its predictive distribution as the prior for the spread in a new analysis, while the new analysis's own effect mean gets a vague or zero-centred prior [msa-gap2-roever-heterogeneity]{900} [msa-gap2-bartos-empirical-priors]{901}. (The label "distribution-only" is this map's framing; `extends`. The sources state what is borrowed, not that directional estimates are discarded as a principle.)
- **Inputs and assumptions:** a set of past analyses chosen as relevant by outcome, effect measure and comparator; the full study-level effect estimates and standard errors, not just the heterogeneity point estimates [msa-gap2-roever-heterogeneity]{900}. Heterogeneity in the past data is taken as informative about the new case; where that is doubtful the authors suggest a larger scale or a mixture with a vague prior [msa-gap2-roever-heterogeneity]{900}.
- **Uncertainty:** the parametric family (half-normal, log-normal, log-Student-t, inverse-gamma, gamma) is itself uncertain; Röver et al. report the predictive distribution, and a half-normal appeared adequate in their example [msa-gap2-roever-heterogeneity]{900}. Bartoš et al. fit candidates on half the database and select families on the other half [msa-gap2-bartos-empirical-priors]{901}.
- **Where used:** clinical meta-analysis, notably few-study cases and health-technology assessment [msa-gap2-roever-heterogeneity]{900}; Cochrane-wide priors with R and JASP implementations [msa-gap2-bartos-empirical-priors]{901}.
- **Evidence level:** documented, demonstrated by proposers (one example dataset in Röver et al.; a held-out split inside the Cochrane data in Bartoš et al.). Röver et al. say their example "should not be understood as a recommendation of any generality" [msa-gap2-roever-heterogeneity]{900}. No independent measurement fetched.
- **Games or tournaments:** none in fetched sources.
- **Variation inside the family:** Bartoš et al. also give zero-centred priors for the effect mean, with the spread differing by topic (Oral Health prior up to six times wider than Heart) [msa-gap2-bartos-empirical-priors]{901}. Spread-only borrowing is therefore documented for both the mean and heterogeneity parameters there. A tau-only variant is Röver et al.'s [msa-gap2-roever-heterogeneity]{900}.

## (b) Scenario-based representation of an uncertain future — status: found in part

Two home fields were found, with different mechanisms.

- **Narrative scenario analysis (policy assessment):** scenarios "do not forecast what will happen" and show what might happen under stated conditions; probabilities are usually impossible to attach because mechanisms are poorly understood [msa-gap2-pbl-scenario-pitfalls]{904}. Only the pitfalls section was obtained, via a tool extract. How scenarios are constructed was not obtained. Not found: construction procedure and stress-testing practice from a fetched source.
- **Data-driven robust optimization:** the future is an uncertainty set of possible realizations; the decision hedges against the worst case in the set, without a probability distribution [msa-gap2-ningyou-review]{903}. Bertsimas, Gupta and Kallus build the set from data as the confidence region of a hypothesis test; the choice of assumptions and test (for example KS, Cramér-von Mises, Anderson-Darling on independent marginals) sets the set's shape, with a finite-sample probabilistic guarantee [msa-gap2-bgk-datadriven-ro]{902}.
- **Scenario optimization (sampled scenarios):** a finite number N of sampled realizations are imposed as constraints; the guarantee for unobserved realizations depends on N and the number of decision variables n [msa-gap2-ningyou-review]{903}.
- **How many:** narrative guidance fetched gives no number; it warns that a listed four does not mean four possibilities exist, and that an odd count invites reading the middle one as most likely [msa-gap2-pbl-scenario-pitfalls]{904}. In scenario optimization the count N is set by the guarantee wanted [msa-gap2-ningyou-review]{903}.
- **Inputs and assumptions:** robust sets need either a priori structure or sample data plus a stated test assumption on the distribution [msa-gap2-bgk-datadriven-ro]{902}. Box sets include the unlikely case where all parameters hit their extremes together; budgeted sets give control over size and risk attitude [msa-gap2-ningyou-review]{903}.
- **Uncertainty:** represented as a set or a scenario list, not a distribution; conservatism is the main tuning issue ("overly-conservative or computationally intractable" with poor sets) [msa-gap2-bgk-datadriven-ro]{902}.
- **Critiques:** narrative scenarios can suggest numerical exactness, embed hidden model assumptions and tend to mirror current expectations [msa-gap2-pbl-scenario-pitfalls]{904}.
- **Evidence level:** robust-set construction demonstrated by proposers (portfolio and queueing experiments) [msa-gap2-bgk-datadriven-ro]{902}; reviewed in [msa-gap2-ningyou-review]{903}; narrative scenarios advocated, with critique only. No independent measurement fetched.
- **Games or tournaments:** none in fetched sources.

## (c) Unit-by-environment response profiles — status: found in part

- **Native concepts:** multi-environment trials (METs), genotype-by-environment interaction (GEI), crossover versus non-crossover interaction, stability analysis, AMMI, GGE biplot, mega-environments, discriminating ability and representativeness of test environments [msa-gap2-pouraboughadareh-gei]{905}.
- **Principle:** test each option across many environments, decompose performance into option, environment and interaction effects, and read each option's response to environments, rather than model each option against each rival [msa-gap2-pouraboughadareh-gei]{905}. (The contrast with pairwise modelling is this map's framing; `extends`. The GGE biplot can also compare any pair of genotypes across environments [msa-gap2-pouraboughadareh-gei]{905}.)
- **Inputs and assumptions:** a genotype-by-environment table from replicated trials in a set of locations, years or combinations [msa-gap2-pouraboughadareh-gei]{905}.
- **Uncertainty:** the review reports stability statistics and graphical summaries; the extracts read do not describe interval treatment. AMMI and BLUP "each ... has some disadvantages", which motivated a combined index (WAASB) [msa-gap2-pouraboughadareh-gei]{905}.
- **Where used:** plant breeding across many crops [msa-gap2-pouraboughadareh-gei]{905}.
- **Evidence level:** documented across many crop studies as listed in the review (tabulated, not independently measured by the review). Not independently measured in fetched sources.
- **Sport analogue:** a 1,258-race study relates performance to weather (WBGT, temperature) with decision trees and regressions, finding about 0.3-0.4% decline per degree WBGT outside roughly 7.5-15 C [msa-gap2-mantzios-weather]{906} {confidence: search-summary}. This models performance against conditions at event level, not unit-specific profiles; limits include weather measured away from the course and modest fit (R2 0.21-0.58) [msa-gap2-mantzios-weather]{906}. Not found: per-athlete or per-team reaction-norm models in sport, and any "player versus field conditions" model in a game.

## (d) Decision-relative partitioning of units — status: found in part

- **State abstraction (reinforcement learning / planning):** aggregate states so that the abstract problem's optimal policy stays near-optimal in the original; exact abstractions group states with equal optimal Q-values, approximate ones group states with similar Q-values, model, or action distributions [msa-gap2-abel-approx-abstraction]{907}. Loss is bounded polynomially in the tolerance epsilon, and the bound is vacuous once it exceeds the maximum value [msa-gap2-abel-approx-abstraction]{907}.
- **Assumptions:** a Markov decision process; the exact criteria often require solving for optimal behavior, which the authors note can defeat the purpose [msa-gap2-abel-approx-abstraction]{907}. Sufficient conditions only; necessity is left open [msa-gap2-abel-approx-abstraction]{907}.
- **Hierarchy construction in forecasting:** forecast reconciliation was motivated by coherence so different agents' decisions align; hierarchy structure is usually taken as given, and a few papers construct middle levels from data by clustering series [msa-gap2-zhang-hierarchy-clustering]{908}. Clustering gave accuracy gains over two-level hierarchies, but a permutation test indicated the gains came from hierarchy structure, not from grouping similar series; the natural hierarchy remained competitive [msa-gap2-zhang-hierarchy-clustering]{908}. Grouping here follows series similarity, not decision relevance.
- **Evidence level:** state abstraction demonstrated by proposers (theory plus MDP experiments); hierarchy clustering demonstrated by proposers on two benchmark datasets and a simulation [msa-gap2-zhang-hierarchy-clustering]{908}.
- **Not found:** value-of-information-based granularity, outcome-guided (supervised) clustering, and aggregation-level selection by decision impact. A retail reconciliation paper I fetched uses the retailer's existing hierarchy and does not select a level, so it does not supply this (tool extract, not attested here).
- **Games or tournaments:** none in fetched sources.

## Decision dimensions with reusable values

- **What is borrowed from history:** specific estimates / distribution properties only (spread, heterogeneity) [msa-gap2-roever-heterogeneity]{900}.
- **Form of the future:** single forecast / probability distribution / uncertainty set / sampled scenario list [msa-gap2-ningyou-review]{903}.
- **Basis of the uncertainty set:** a priori structure / hypothesis-test confidence region [msa-gap2-bgk-datadriven-ro]{902}.
- **Number of scenarios:** convention-based small set / guarantee-driven N [msa-gap2-pbl-scenario-pitfalls]{904} [msa-gap2-ningyou-review]{903}.
- **Unit of comparison:** option against each rival / option against environment features [msa-gap2-pouraboughadareh-gei]{905}.
- **Interaction type:** crossover (rank changes) / non-crossover [msa-gap2-pouraboughadareh-gei]{905}.
- **Grouping criterion:** natural attribute / series similarity / equal or similar optimal values [msa-gap2-zhang-hierarchy-clustering]{908} [msa-gap2-abel-approx-abstraction]{907}.
- **Abstraction exactness:** exact / approximate with a tolerance and bounded loss [msa-gap2-abel-approx-abstraction]{907}.

## Scenarios including adverse paths

- Borrowed spread is wrong for the new setting (history unrelated): the sources suggest widening the scale or mixing in a vague prior [msa-gap2-roever-heterogeneity]{900}.
- Spread differs by subfield: priors for different topics differ several-fold [msa-gap2-bartos-empirical-priors]{901}.
- Overly conservative robust set (box set including simultaneous extremes) [msa-gap2-ningyou-review]{903}.
- Reader treats a scenario list as complete or the middle one as likeliest [msa-gap2-pbl-scenario-pitfalls]{904}.
- Condition data measured away from the event, weakening a conditions model [msa-gap2-mantzios-weather]{906}.
- Abstraction tolerance too loose, so the loss bound exceeds the value range [msa-gap2-abel-approx-abstraction]{907}.
- Clustering-based grouping helps for reasons unrelated to similarity [msa-gap2-zhang-hierarchy-clustering]{908}.

## Contradictions

- **Röver et al. versus a plain collection of estimates:** Röver et al. say summarizing a collection of tau point estimates "will not target the actual problem" [msa-gap2-roever-heterogeneity]{900}; they also note it may still approximate the predictive distribution when only estimates are available [msa-gap2-roever-heterogeneity]{900}. Internal tension, stated by the same source; not resolved here.
- **Clustering in hierarchies:** one finding is that clustered hierarchies beat two-level hierarchies; another, from the same paper, is that the gain does not come from grouping similar series [msa-gap2-zhang-hierarchy-clustering]{908}. These are `qualifies` relations, side by side.

## Disconfirming analysis

- (a) Searched for sources saying history should not be used for heterogeneity: only conditions on relevance and caution on generality found [msa-gap2-roever-heterogeneity]{900}. Neither source claims the approach is separate from effect-estimate borrowing; Bartoš et al. give both mu and tau priors, so a pure tau-only family is documented by Röver et al. only [msa-gap2-bartos-empirical-priors]{901}.
- (b) Disconfirming material is the critique of narrative scenarios [msa-gap2-pbl-scenario-pitfalls]{904} and conservatism of robust sets [msa-gap2-bgk-datadriven-ro]{902}. A claim that scenario sets avoid any probability assumption is qualified: data-driven sets rely on a stated distributional test assumption [msa-gap2-bgk-datadriven-ro]{902}.
- (c) No fetched source tests environment-profile models against pairwise models. The sport source does not model unit-specific responses [msa-gap2-mantzios-weather]{906}.
- (d) The clustering study finds structure rather than similarity drives gains [msa-gap2-zhang-hierarchy-clustering]{908}; abstraction bounds can be vacuous [msa-gap2-abel-approx-abstraction]{907}.

## Open questions and evidence absences

- Narrative scenario construction methods, stress testing with scenario sets, and independent evaluations: not fetched.
- Sport or game applications of any of the four: none found.
- Value-of-information granularity and supervised clustering: not found.
- AMMI/GGE uncertainty treatment and formulas: not read in the review extracts.
- The Röver et al. and Bartoš et al. items are preprints.

## Vocabulary

heterogeneity tau, empirical prior, predictive prior, NNHM, mixture prior; uncertainty set, budgeted set, scenario optimization, what-if scenario; GEI, MET, AMMI, GGE biplot, mega-environment, crossover interaction; state abstraction, approximate abstraction, forecast reconciliation, coherence, natural hierarchy.

## Revisit if

- A source applying any of the four to game or tournament data is found.
- A fetched primary source on narrative scenario construction or stress testing becomes available.
- A source on value-of-information granularity or supervised clustering is acquired.
