---
provenance: agent-synthesis
updated: 2026-12-21
facet: unit-basis-and-grain
scope: map entries U6, U7, U10, U11, U12; how fine a unit should be; aggregation effects
---

# Unit basis and grain: role grouping, no grouping, behaviour-equivalence, lineage, decision-relative partitions

Commission packet: `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`, tranche 3 (D5, D6), and the tranche 1 packet above it. The domain map is a lens, not a source. Settings searched: public, sparse head-to-head results of a competitive game whose player-built strategies form a changing metagame (about 80 strategies, most pairings unobserved, hundreds to low thousands of matches per period). Every source below is an attested file at `.research/attestation/`.

## Orientation: two meanings of "grain"

The sources split into two kinds of unit change, and they answer different questions.

1. **Merging strengths.** Units whose strengths are close are given one shared strength (rank-clusters, ordered blocks, fused penalties) [mac3-grain-santi-btsbm]{3101} [mac3-grain-masarotto-ranklasso]{3102} [mac3-grain-pearce-rankcluster]{3103}. Here the grouping is learned from outcomes and the thing being modelled is a scalar strength.
2. **Merging response profiles.** Units that behave alike against opponents are given one row and column in a smaller table (counter categories, interaction-pattern blocks) [mac2-unit-lin-counter-tables]{2010} [mac3-grain-santi-tsbm]{3105}. Here the grouping is learned from the matchup pattern, and a scalar strength can be a part or not.

Fixed expert groups, function groups and lineage (U6, U11) change the unit before any outcome is modelled. No-grouping (U7) and decision-relative partitioning (U12) change what the unit is for.

## Findings by family

### U7 — no grouping: model outcomes from the component vector directly

- A prediction challenge asked for win rates of new decks from card-count vectors. Training data: 299,680 games among four bots using 400 decks; 200 further decks as the test set with win rates from 300,000 simulated play-outs; the decks were "randomly mutating a set of 13 deck archetypes" [mac3-grain-janusz-aaia18]{3110}. The top final RMSE was 5.5734 against 8.8645 for a two-layer network on bag-of-cards (rank 26); the top three teams used bag-of-cards augmented with aggregated card properties, and none of the top 20 used game logs [mac3-grain-janusz-aaia18]{3110}.
- In that paper's own comparison of four representations, bag-of-cards with a Gaussian-process model scored 5.812 against 7.059 (deck database), 7.768 (card text) and 9.274 (game logs); with the nearest-neighbour model bag-of-cards was the worst of the four (10.158) [mac3-grain-janusz-aaia18]{3110}. Concatenating all four gave 5.465 [mac3-grain-janusz-aaia18]{3110}.
- The bag-of-cards plot "allows to identify all deck archetypes which we used to generate the data" [mac3-grain-janusz-aaia18]{3110}. The expert groups are therefore recoverable from the component vector, and the paper contains no grouped-unit comparator. {inferred: aggregate} The paper cannot say whether a grouped model would have done better or worse.
- A covariate extension of Bradley-Terry-Luce gives each item a score of an intercept plus a linear function of d attributes. On synthetic data generated from that model, out-of-sample squared probability error was 0.970 with covariates against 110.325 without at (comparison probability, comparisons per pair) = (1, 50), and 36.487 against 146.286 at (0.278, 5), 200 repetitions [mac3-grain-fan-care]{3109}. The real data of that paper (mutual-fund holdings) is not a prediction comparison [mac3-grain-fan-care]{3109}.
- The sparsity result for item-level parameters: on tennis, StarCraft, Renju, Scrabble and a chatbot arena a one-scalar-per-player Elo had lower next-game log loss than a per-pair "Pairwise" rate (shrunk toward one half with ten pseudo-games), for example Renju 0.6039 against 0.6688, while on a 27-player, 4,626-games-per-player Hearthstone set the richer methods were ahead (Elo 0.6898, Pairwise 0.6853, Elo2k 0.6847) [mac2-unit-tang-elo-misspec]{2003}.

Evidence level: demonstrated for predicting outcomes of unseen component lists in bot play with dense data; designed for the covariate model on synthetic data; independently measured, for the sparsity-versus-richness trade-off, only in a different paired-comparison setting.

### U6 — role or function grouping

- Thirteen "strategic states" were built by clustering seven structural indicators (average elixir cost, its standard deviation, four functional card-type ratios) with "domain-specific weights"; reported stability ARI 0.88, NMI 0.95, silhouette 0.54; the states are then used as origins and destinations of switches [mac3-grain-heo-clashroyale]{3111}. No comparison with another grouping is in the sections read.
- Clustering of agents by teammate co-occurrence reproduced community role labels, with an outlier; the attestation records a search-summary depth only [msa-units-valorant-clustering]{512} {confidence: search-summary}.
- A forecasting study that built middle levels of a hierarchy by clustering series found cluster-built hierarchies beat two-level hierarchies, found by random-permutation twins that improvements "do not arise from grouping together similar series but from the structure of the hierarchy", and found the natural hierarchy competitive [msa-gap2-zhang-hierarchy-clustering]{908}.
- The MAUP literature gives the general result: aggregation averages values, "the census tract data were smoothed and lost variation", and "we cannot predict the direction of changes" across partitioning schemes [mac3-grain-wong-maup]{3107}.

Evidence level: documented (construction and stability of function groups); no fetched report measures a function grouping against finer units or against later results in head-to-head game data.

### U10 — behaviour-equivalence grouping (map marks "partly found")

- The map says grouping strategies by their response profile was not found. Two fetched sources in tranche 2 describe the nearest approach {inferred: convergence}: a Bradley-Terry strength per composition plus "counter relationship approximations via vector quantization", clustering the residuals between observed win values and the Bradley-Terry prediction into M counter categories with an M x M table [mac2-unit-lin-counter-tables]{2010}, and an online-EM version with the same categories [mac2-unit-lin-elo-rcc]{2011}. On 91 Hearthstone decks (10,154,929 matches) test accuracy by table size M = 3, 9, 27, 81 was 81.3, 85.2, 91.3, 94.8, against 95.4 for the direct pairwise win value and 81.2 for the non-linear Bradley-Terry strength alone [mac2-unit-lin-counter-tables]{2010}. The label there is the dataset's own average pairwise win value, and the data are dense [mac2-unit-lin-counter-tables]{2010}.
- Where the scalar strength already explained the data, the categories added nothing: League of Legends 51.0 for the counter table, 53.6 for linear Bradley-Terry [mac2-unit-lin-counter-tables]{2010}.
- Many-player games: clusters of agents with a similar "strategic view" support a reduced game; the clusters group agents, not strategies [msa-gappilot-ficici-twins]{714}.
- Grouping decks by what the game logs show about how cards are used gave the worst of four representations in the prediction challenge (9.274 against 5.812 for bag-of-cards with the same model) [mac3-grain-janusz-aaia18]{3110}; the authors suggest better learning from logs is needed [mac3-grain-janusz-aaia18]{3110}.
- Unordered interaction-pattern blocks (the degree-corrected block model) predicted better than ordered blocks where the network was not transitive, and gave perfect partition recovery on simulated networks built with cycles [mac3-grain-santi-tsbm]{3105}. In the same paper's 28 to 70 node real networks it was best on two of six (citations, macaques) [mac3-grain-santi-tsbm]{3105}.

Evidence level: demonstrated for counter categories on dense data (one source family, one lab); independently measured: none found for strategies in sparse data.

### Strength-similarity blocks (outcome-based units; possibly absent from the map)

- Ordered blocks of players in a Bradley-Terry model, season by season, n = 105 per season: the block model beat the per-player Bradley-Terry (independent Gamma priors, product constraint) on leave-one-out expected log predictive density in every one of 23 seasons; Table 3: minimum 11.17, median 22.52, mean 21.99, maximum 35.49; the gain exceeded one standard error in 87% of seasons [mac3-grain-santi-btsbm]{3101}. The held-out unit is a pair within the same season, not a later period [mac3-grain-santi-btsbm]{3101}.
- A lasso-type fusion penalty against unpenalised maximum likelihood, repeated 100 times with half of a season's matches for training: NFL 2010-2011 (32 teams, 256 matches) negative held-out log-likelihood mean 139.90 (maximum likelihood), 119.10 (AIC-chosen), 117.20 (BIC-chosen), and "hybrid" refits 135.20 and 131.60 [mac3-grain-masarotto-ranklasso]{3102}. Hockey (58 teams, 1083 matches, 125 ties): "largely outperforms", shown in boxplots only [mac3-grain-masarotto-ranklasso]{3102}.
- Ordered-block priors against unconstrained blocks: on simulated sparse, weak-signal networks mean LOOIC 5425 to 5431 against 5515 for the unconstrained model (generated from an ordered model, K = 8, 5 replicates); with strong signal all models recovered the partition [mac3-grain-santi-tsbm]{3105}. In the real networks the ordered model was best on four of six [mac3-grain-santi-tsbm]{3105}.
- A model that fuses worths with a spike-and-slab prior argues that rank-clusters "may improve" prediction, attributing the prediction claim to another paper; no held-out comparison was found in it [mac3-grain-pearce-rankcluster]{3103}.
- Clustering judges (not items) in a mixture of Bradley-Terry models, with a heuristic for choosing the number of clusters and a stated result for approximately correct clusters [mac3-grain-wu-mixture-bt]{3104}.

Evidence level: independently measured on sports data for prediction within a season (two groups of authors, different baselines); designed or advocated for the rank-cluster prior; none uses a forward-in-time test.

### U11 — lineage reconstruction

- One source argues that phylogenetic techniques applied to artifacts "can present a distorted picture due to horizontal transmission and blending", and that similarity need not reflect homology [msa-gappilot-gabora-cultural-lineage]{715}.
- Simulations on language-like data: topologies accurate at realistic borrowing, dates less robust [msa-gappilot-greenhill-horizontal]{716} {confidence: search-summary}.
- A lineage reconstructed from 1,498,483 collaboration relationships rather than trait similarity was "fundamentally tree-like" with common horizontal transmission; the paper states that for material culture phylogenies can "clearly contradict the historical record" and that in language reconstruction is reliable [mac3-grain-youngblood-dyncomm]{3112}.
- No fetched source applies lineage units to decks or strategies in a game, and none tests whether lineage units predict later results.

Evidence level: documented, disputed; demonstrated only in other domains.

### U12 — decision-relative partitioning (map marks "partly found")

- A method that merges outcome classes so as to lose least decision-relevant information, then trains on the merged space: Bayes decision-loss lower bound can only rise as classes are merged (Proposition 1), and in a wildfire task with 1,600 locations the fine-grained predictor got zero locations right [mac3-grain-poli-origami]{3108}. Decision loss (lower better): random action 0.820, direct policy 0.731, fine location 0.723, five merged sets 0.707, ten sets 0.701; the loss is a crafted proxy [mac3-grain-poli-origami]{3108}.
- State merging by similar optimal values with a suboptimality bound that is meaningless once it exceeds the maximum possible value [msa-gap2-abel-approx-abstraction]{907}.
- Aggregate against disaggregate forecasting of one aggregate: with mean shifts in the components the disaggregate route had lower RMSE for US oil reserves (1.65% against 2.56% for the aggregate with no intercept correction and 2.16% with it), and the paper states that "Aggregate models are much more parsimonious and produce better forecasts during periods without breaks" [mac3-grain-larson-aggregate]{3106}. A working paper, IID innovations assumed for the analytic result [mac3-grain-larson-aggregate]{3106}.
- Choosing granularity by value of information for a game or tournament ranking was not found.

Evidence level: demonstrated for the nearest approach in another domain; designed for the decision-relative principle.

## Lumping against splitting as model selection

- The extreme cases are named in one source: "the standard Bradley-Terry model corresponds to the extreme case in which every player forms their own block" [mac3-grain-santi-btsbm]{3101}. Each paired-comparison method above chooses a point between that and one common strength, by a prior on the number of blocks [mac3-grain-santi-btsbm]{3101}, an information criterion on a penalty [mac3-grain-masarotto-ranklasso]{3102}, or leave-one-out predictive density [mac3-grain-santi-tsbm]{3105}.
- Per-unit and per-pair parameters pay a regret in sparse data: "the dominating term in the cumulative loss will be the regret" [mac2-unit-tang-elo-misspec]{2003}.
- The point where finer wins moves with data density: dense Hearthstone data favoured richer tables [mac2-unit-lin-counter-tables]{2010} [mac2-unit-tang-elo-misspec]{2003}.

## Aggregation bias and the modifiable unit problem

- Two effects are named: the zoning effect (same number of units, different boundaries) and the scale effect (different number of units); the correlation of the same two variables was 0.3247 at census-tract level and 0.2800 at block-group level; proportion non-white 0.7241 (tracts), 0.7181 (block groups), 0.5613 (zip codes) against 0.6922 overall [mac3-grain-wong-maup]{3107}. Cited consequences extend to regression and the ecological fallacy [mac3-grain-wong-maup]{3107}.
- "currently, no general solutions exist"; the approach named is to repeat the same analysis over several zonings and "the range of possible results should be reported" [mac3-grain-wong-maup]{3107}.
- The map already carries opposite rates hidden inside an aggregate rate (Simpson-type) [msa-units-dota-roles]{513}; this chapter adds the scale and zoning formulation, with no game data.

## How an error or a choice in this facet changes strength estimates and the choice

Measured sizes found (all within-period or random-split prediction, none a later-period test):

| Choice changed | Size reported | Source |
|---|---|---|
| Per-player strength to ordered blocks | held-out log density up by 11 to 35 per season (n = 105) | [mac3-grain-santi-btsbm]{3101} |
| Unpenalised to fused strengths | held-out negative log-likelihood about 15 to 16% lower on average (NFL) | [mac3-grain-masarotto-ranklasso]{3102} |
| Ordered blocks to unconstrained blocks | LOOIC 5425 to 5431 against 5515 (sparse, weak signal, simulated); DC-SBM ahead where cycles were built in | [mac3-grain-santi-tsbm]{3105} |
| Table size M 3 to 81 for counter categories | accuracy 81.3 to 94.8 | [mac2-unit-lin-counter-tables]{2010} |
| Fine outcome space to decision-merged space | decision loss 0.723 to 0.701 | [mac3-grain-poli-origami]{3108} |
| Aggregate to component forecasting | RMSE 2.56% to 1.65% | [mac3-grain-larson-aggregate]{3106} |
| Zoning or scale | correlation 0.3247 to 0.2800 | [mac3-grain-wong-maup]{3107} |

Effect on the chosen strategy (rank order, top choice) of changing the grouping was not reported in any source read. The only decision-level number is a proxy loss in an unrelated task [mac3-grain-poli-origami]{3108}.

## Design of the measurement on a data owner's own records (non-recommending)

A rolling-origin comparison on the owner's rounds, repeated for each candidate unit definition:

1. Candidate units: the fixed expert grouping; singletons with shrinkage toward a global baseline; strength-merged blocks at several block counts; counter-category tables at several sizes; a function grouping; a lineage grouping if descent can be recorded.
2. Hold the estimator, window and shrinkage fixed; fit on rounds up to a date, score the next round's pairings (log loss and Brier), repeat over origins.
3. Report paired differences with standard errors, as in [mac3-grain-santi-btsbm]{3101}, with the number of pairs seen in training attached to each origin.
4. For the decision: for each grouping, record the estimated ranking and the top choice, then the rank-order change and the chosen-unit flips between groupings, and the held-out result of each grouping's choice. Report the range across groupings, the multiple-zoning procedure named in [mac3-grain-wong-maup]{3107}.
5. Thin the training data to lower counts to see where the order of groupings changes, since the order changes with data density in the sources above.
6. Check the transitivity assumption of ordered blocks by counting block-level cycles, as the ordered-block paper does [mac3-grain-santi-tsbm]{3105}.

## Disconfirming analysis

- Ordered-block merging harmed prediction where the structure was cyclic (simulation) and was not best on two of six real networks [mac3-grain-santi-tsbm]{3105}.
- The "hybrid" refit within fused groups was close to unpenalised maximum likelihood [mac3-grain-masarotto-ranklasso]{3102}, and about 60% of matches were predicted better than a coin toss "for all methods" [mac3-grain-masarotto-ranklasso]{3102}: the fusion helped the loss, not the hit rate.
- Counter categories added nothing where the scalar strength already fitted (League of Legends) [mac2-unit-lin-counter-tables]{2010}.
- A log-derived behaviour representation was worse than component counts [mac3-grain-janusz-aaia18]{3110}.
- Gains of the hierarchy came from its structure, not from similarity grouping [msa-gap2-zhang-hierarchy-clustering]{908}.
- Without breaks, the aggregate model forecast better [mac3-grain-larson-aggregate]{3106}.
- Differences in decision loss between the fine and merged outcome space are small (0.723 against 0.701) on a proxy loss [mac3-grain-poli-origami]{3108}.
- No source read reports a fixed expert grouping beaten or matched by an outcome-based grouping on later periods. This absence is a result of this search, not a finding that none exists.

## Contradictions

| Position A | Position B | Relationship |
|---|---|---|
| Phylogenetic reconstruction distorted by blending and by similarity without homology [msa-gappilot-gabora-cultural-lineage]{715} | Topologies accurate at realistic borrowing in simulated language data [msa-gappilot-greenhill-horizontal]{716} {confidence: search-summary} | `contradicts` in part; different traits and data types {ambiguous: borrowing rate for artifacts} |
| Coarser, merged strengths predict better than per-player strengths [mac3-grain-santi-btsbm]{3101} [mac3-grain-masarotto-ranklasso]{3102} | More categories keep improving accuracy toward the full pairwise table [mac2-unit-lin-counter-tables]{2010} | `tension`; sparse seasonal data against 10 million dense matches {inferred: divergence in data density} |
| Ordered blocks improve prediction in tennis and in four of six small networks [mac3-grain-santi-btsbm]{3101} [mac3-grain-santi-tsbm]{3105} | Ordered blocks fail under cycles; unconstrained blocks win [mac3-grain-santi-tsbm]{3105} | `qualifies` |
| Rank-clusters "may improve" prediction [mac3-grain-pearce-rankcluster]{3103} | no held-out comparison of it was found in the text read of the same paper [mac3-grain-pearce-rankcluster]{3103} | `tension` between claim and evidence |
| Disaggregate forecasting preferred with moderate breaks [mac3-grain-larson-aggregate]{3106} | Aggregate better without breaks (same paper) [mac3-grain-larson-aggregate]{3106} | `qualifies`, within one source |

## Decision relevance

Non-recommending. Hypotheses D5: the current method assigns each list one hard label in a three-level hierarchy and treats the unit as fixed.

**What would have to hold for each alternative to be warranted**

- *Finer units (per-list, or components directly, U7).* Held-out loss falls at the sample sizes the owner has; the sources show richer-than-scalar models winning only in dense data [mac2-unit-tang-elo-misspec]{2003} [mac2-unit-lin-counter-tables]{2010}, and component-vector models were tested on dense bot play with test decks mutated from known archetypes [mac3-grain-janusz-aaia18]{3110}.
- *Strength-merged blocks.* Strengths within the blocks are close enough that merging reduces variance more than it adds bias, and the ordering is nearly transitive [mac3-grain-santi-tsbm]{3105}; gains in the sources are within a period [mac3-grain-santi-btsbm]{3101} [mac3-grain-masarotto-ranklasso]{3102}.
- *Counter categories (U10).* Residual matchup structure beyond a scalar strength exists and is stable across periods; in sources the gain is large only where pairs are dense [mac2-unit-lin-counter-tables]{2010}.
- *Function grouping (U6).* The function groups track the outcomes that matter; no fetched test of this was found.
- *Lineage (U11).* Borrowing between lineages is low enough, or modelled; sources are disputed and are not about games [msa-gappilot-gabora-cultural-lineage]{715} [mac3-grain-youngblood-dyncomm]{3112}.
- *Decision-relative partition (U12).* The decisions are few and fixed enough that merging units the decision treats alike loses little; the size of the loss depends on the decision loss chosen [mac3-grain-poli-origami]{3108}.

**What retaining the fixed expert grouping would need.** The sources do not show it dominated; they show that alternatives help in particular regimes. Retention would need the grouping to be compared once with at least one outcome-based alternative on later periods, and the range of estimates across plausible groupings to be small relative to the gaps that drive the choice [mac3-grain-wong-maup]{3107}.

**Next evidence that would settle it.** The measurement above on the owner's own records, in particular whether the chosen strategy changes across groupings and what the held-out result of each choice is.

## Decisive measurements

1. Rolling-origin held-out log loss for each unit definition at the owner's counts, with paired standard errors.
2. Chosen-unit flip rate and rank-order change across groupings (the decision-level quantity no source reported).
3. Thinning to lower counts to locate any crossover.
4. Block-level cycle count for any ordered grouping.

## Vocabulary differences

- Statistics of ranking: rank-clustering, tied ranks, fusion, "blocks" [mac3-grain-santi-btsbm]{3101} [mac3-grain-pearce-rankcluster]{3103}.
- Game balance machine learning: counter categories, vector quantisation, composition, bag-of-cards, deck embedding [mac2-unit-lin-counter-tables]{2010} [mac3-grain-janusz-aaia18]{3110}.
- Geography: zoning effect, scale effect, ecological fallacy [mac3-grain-wong-maup]{3107}.
- Decision learning and planning: folding, abstraction, aggregation [mac3-grain-poli-origami]{3108} [msa-gap2-abel-approx-abstraction]{907}.
- Cultural evolution: horizontal transmission, reticulation, phylogeny [mac3-grain-youngblood-dyncomm]{3112}.
- Forecasting: disaggregate, aggregate, hierarchy, reconciliation [mac3-grain-larson-aggregate]{3106} [msa-gap2-zhang-hierarchy-clustering]{908}.

## Categories possibly absent from the map

- Outcome-based merging of strengths in paired-comparison models (rank-clusters, ordered blocks, fused penalties); the map's U3 clusters by component distance, not by results.
- Item-covariate paired-comparison models as a middle ground between per-item parameters and groups [mac3-grain-fan-care]{3109}.
- The multiple-zonings report as a sensitivity practice [mac3-grain-wong-maup]{3107}.
- Aggregate-against-component forecasting under component shifts [mac3-grain-larson-aggregate]{3106}.
- Entry U10: the map says grouping strategies by response profile was not found; counter categories in the tranche 2 sources are such a grouping.

## Limits and depth of reading

- Full or near-full text read: [mac3-grain-wong-maup]{3107}, [mac3-grain-janusz-aaia18]{3110}; the sections named in each attestation for the rest. Not read: appendices of [mac3-grain-santi-tsbm]{3105}, proofs in [mac3-grain-fan-care]{3109}, results sections of [mac3-grain-heo-clashroyale]{3111} and [mac3-grain-youngblood-dyncomm]{3112}, hockey numbers in [mac3-grain-masarotto-ranklasso]{3102}.
- [mac3-grain-larson-aggregate]{3106} is a preliminary working paper; its data are not games.
- The ATP per-season match counts were not found in the text of [mac3-grain-santi-btsbm]{3101}.
- The Greenhill et al. full text was not obtainable (reCAPTCHA and 403); the existing record stays at search-summary.
- Two searched sources on Simpson-type reversal and a 2019 zoning-bias regression paper could not be fetched (PMC challenge page, Springer redirect) and are not cited.
- All specialists run on one model family.

## Acquisition candidates

**Blocking:** none for the findings stated. The U11 comparison would be stronger with the full Greenhill et al. text (existing record `msa-gappilot-greenhill-horizontal`, search-summary); class `ingestible`, web-availability: page behind an access challenge in this session.

**Enriching** (each named in a fetched source):
- Tutz and Schauberger (2015), named in [mac3-grain-pearce-rankcluster]{3103} as the support for prediction gains from rank-clusters; class `ingestible`; completes the "advocated" prediction claim.
- Morel-Balbi and Kirkley, "Estimation of Partial Rankings from Sparse, Noisy Comparisons" (Communications Physics 2026), named in [mac3-grain-santi-tsbm]{3105}; class `ingestible`; completes sparse-data block ranking.
- Basini et al. (2023), named in [mac3-grain-santi-tsbm]{3105} as an antecedent in football modelling; class `ingestible`.
- Fotheringham and Wong (1991) and King (1997), named in [mac3-grain-wong-maup]{3107}; classes `ingestible` and `primary-doc`; completes the aggregation-bias effect on multivariate estimates.
- Hendry and Hubrich (2011), named in [mac3-grain-larson-aggregate]{3106}; class `ingestible`; completes the hybrid aggregate-with-component-information route.

## Revisit if

- A source is found that compares a fixed expert grouping with an outcome-based grouping on later periods of head-to-head data.
- The owner's measurement shows the chosen unit flips across groupings.
- Greenhill et al. full text or an application of lineage units to artifacts in a game becomes available.

## Corrections

- 2026-12-22, after the adversarial read of the campaign synthesis: unit counts given for the aggregation example were not in the source record and were removed. The failure under cycles is shown for a related ordered-block network model, not the block paired-comparison model. The synthesis `../parent.md` is the current statement.
