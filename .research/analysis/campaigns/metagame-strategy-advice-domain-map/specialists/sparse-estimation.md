---
provenance: agent-synthesis
updated: 2026-12-19
facet: sparse-estimation
campaign: metagame-strategy-advice-domain-map
description: Landscape of approach families for estimating pairwise strength and population composition from sparse, selectively observed results.
---
# Facet brief: sparse-estimation (jobs 2 and 3)

Neutral landscape. No ranking of families and no recommendation. Nearly all sources were read as tool-processed extracts or abstracts (attestation `substrate_confidence: search-summary` or `snippet`), so every claim below carries that depth; two sources (MRP, nonprobability review) are search-result text only and are marked `{confidence: snippet}`.

## Jobs and outcomes (in the field's terms)

- **Pairwise strength from small samples** — paired-comparison modelling and rating (sports, esports, chess): outcome is a win probability for each pair, or a latent strength per competitor from which pair probabilities follow. Small-area / empirical-Bayes terms: a cell proportion (per pair) with a small n, to be stabilised.
- **Field composition (population prevalence)** — compositional forecasting / variant-frequency nowcasting / market-share estimation: outcome is a vector of shares summing to one, now and a short horizon ahead, with uncertainty.
- **Representativeness of what is observed** — survey statistics (non-probability samples), missing-data theory: outcome is an estimate for a target population from a sample that selected itself, and a statement of what cannot be identified.

## Decision dimensions with values (reusable across families)

| Dimension | Values seen |
|---|---|
| Structure assumed among competitors | none (each pair free) / one scalar per competitor (transitive) / scalar plus low-rank or residual cyclic term / covariates linking competitors |
| Borrowing across units | none / shrink to a pooled mean / shrink to a regression or latent-strength prediction / pool across regions or groups |
| Time handling | static / sequential update with decaying certainty / explicit growth or autoregressive dynamics |
| Uncertainty form | none reported / per-entity deviation / credible interval / MSE estimate with bootstrap calibration / set-valued (identified set) with test |
| Treatment of who-meets-whom | ignored (assumed random) / reweighted to a known population / modelled as missingness / bounded by partial identification |
| Required inputs | outcomes only / outcomes plus counts per pair / plus known target-population totals / plus covariates for every unit |
| Handling of rare or unseen units | undefined / predicted from latent strength or covariates / hierarchical default |
| Handling of operator skill (confounder) | not addressed / ad hoc counterfactual reweighting |

## Approach families described natively

### F1. Latent-strength paired-comparison likelihood models (Bradley-Terry / Thurstone-Mosteller), regularised
- **Native concepts:** each competitor has one latent strength; win probability is a link function of the strength difference; ties and order (home) effects as extra parameters. Maximum-likelihood estimates can fail to exist or be unbounded when the comparison graph is not connected (search-reported, `{confidence: snippet}`; not attested in a fetched source, so treated as an open point). Strength estimates under sparse data are improved by a ridge penalty, equivalent to posterior mode under normal priors, with precision tuned by a closed-form "pairwise empirical Bayes" route as an alternative to cross-validation [msa-estimation-ridge-paired]{202}.
- **Input:** match outcomes with identities. **Uncertainty:** typically point estimates; shrinkage reduces variance. **Assumptions:** one-dimensional (transitive) strength, static strengths, normally distributed strengths as a working assumption [msa-estimation-ridge-paired]{202}.
- **Intended context:** league sports with many games per team; also online comparison surveys, where empirical-Bayes shrunk estimators outperformed ML in the authors' tests [msa-estimation-eb-pairwise]{205}.
- **Representative instances:** ridge BT/Thurstone [msa-estimation-ridge-paired]{202}; empirical-Bayes shrinkage of pairwise models, with the comparison process (who is compared) driving the estimator choice [msa-estimation-eb-pairwise]{205}.

### F2. Sequential rating systems (Elo, Glicko, TrueSkill)
- **Native concepts:** rating updated after each game by prediction error; Glicko adds a ratings deviation (one standard deviation; falls with games, rises with inactivity; unrated start 350) and Glicko-2 a volatility term [msa-estimation-glicko-wiki]{210}. Elo can be read as online gradient descent on cross-entropy with an O(sqrt T) regret bound that holds under misspecification and non-stationarity [msa-estimation-elo-sparsity]{204}.
- **Input:** time-ordered results; opponents' ratings and deviations. **Uncertainty:** explicit in Glicko (deviation), absent in plain Elo. **Assumptions:** zero-sum two-player; rating-period grouping and constants chosen by the user [msa-estimation-glicko-wiki]{210}.
- **Intended context:** chess, online matchmaking, many players, continuous play.

### F3. Direct per-cell proportion estimation with partial pooling (empirical Bayes, James-Stein, area-level small-area models)
- **Native concepts:** treat each pair as a binomial proportion; shrink noisy cell estimates toward a pooled or regression-predicted value, with shrinkage factor set by the ratio of between-unit variance to sampling variance. In small-area estimation: direct (design-based, unbiased but high variance) vs synthetic (low variance, biased); Fay-Herriot area-level model needs direct estimates, their sampling variances and area covariates [msa-estimation-sae-pfeffermann]{207}. In baseball prediction, empirical-Bayes procedures were field-tested on first-three-months records to predict the remainder [msa-estimation-brown-batting]{208}.
- **Uncertainty:** posterior intervals (hierarchical Bayes) or prediction-MSE estimators with bootstrap calibration; ignoring hyperparameter estimation understates MSE [msa-estimation-sae-pfeffermann]{207}.
- **Assumptions:** units exchangeable given covariates; sampling variances known or estimable; model correct.
- **Representative instances:** the "Pairwise" model, a regularised empirical win rate per pair with N(N-1)/2 parameters [msa-estimation-elo-sparsity]{204}; Fay-Herriot EBLUP; nonparametric empirical Bayes in batting prediction [msa-estimation-brown-batting]{208}.

### F4. Non-transitive structure models (decomposition and meta-game solutions)
- **Native concepts:** win-loss logit matrix is antisymmetric; Hodge decomposition splits it into a transitive part (ratings) and a cyclic part; Elo is a uniform average in logit space, exact only when the cyclic part is zero; multidimensional Elo adds a low-rank cyclic term; Nash averaging ranks by payoff against a maximum-entropy equilibrium, invariant to redundant copies [msa-estimation-reevaluating-evaluation]{201}. A neural BT table plus a small learned counter table models residual cyclic effects [msa-estimation-counter-compositions]{213}.
- **Input:** pairwise win-probability matrix (or logs of many matches). **Uncertainty:** the Nash-averaging paper does not model sampling uncertainty; equilibria can jump under small perturbations [msa-estimation-reevaluating-evaluation]{201}. An intransitivity ratio measure exists but needs a lot of data and was validated only on small simulations [msa-estimation-elo-intransitivity]{200}.
- **Intended context:** agent evaluation, population-based training, strategy games with cycles.

### F5. Set-valued (partial identification) inference under non-random pair observation
- **Native concepts:** the comparison graph and games per edge are not random (strong competitors may meet more often); under a known linear link the ranking is point-identified iff the graph is connected; under a nonparametric transitive model point identification needs every pair joined by a path of length at most two, so sparse graphs yield an identified set of rankings, tested by likelihood ratio [msa-estimation-mnar-ranking]{211}.
- **Input:** outcome averages per edge, edge counts, graph. **Uncertainty:** identified set plus exact or approximate p-values; exact p-value NP-hard for larger tournaments; low power at small samples [msa-estimation-mnar-ranking]{211}.
- **Assumptions:** i.i.d. outcomes in a pair, one-dimensional merit, binary outcomes, no time variation.

### F6. Mechanistic share-dynamics (relative-fitness growth) with hierarchical pooling
- **Native concepts:** each variant has a fixed growth advantage; shares follow multinomial logistic growth; pooling draws each region's variant fitness from a shared normal with scale sigma [msa-estimation-hier-variant-nowcast]{203}. Input: counts per category, per region, per date, with submission-date filtering to mimic real-time availability. Uncertainty: coverage assessed; lower coverage in data-rich settings suggested overdispersion relative to multinomial sampling [msa-estimation-hier-variant-nowcast]{203}.
- **Intended context:** genomic surveillance with sparse sequencing; a new category initially rare.

### F7. Statistical compositional time-series models (Dirichlet / log-ratio ARMA)
- **Native concepts:** each period's composition is Dirichlet with time-varying mean (additive log-ratio linked to a VARMA structure) and scale; Bayesian fitting gives credible intervals; horseshoe or normal priors [msa-estimation-bdarma]{209}. Input: regular series of compositions plus covariates. Assumptions: static coefficients, no exact zeros [msa-estimation-bdarma]{209}.
- **Intended context:** platform and market-share series with regular, dense observation (reported application: five years of daily data in one market).

### F8. Survey-style reweighting and poststratification for self-selected samples
- **Native concepts:** design-based inference is unavailable for non-probability samples; alternatives are quasi-randomisation (estimate pseudo-inclusion probabilities from covariates available for sample and non-sample units) and superpopulation modelling [msa-estimation-nonprob-elliott-valliant]{215} `{confidence: snippet}`. MRP partitions data into many cells, fits a multilevel regression per cell, then aggregates by the target population's cell composition [msa-estimation-mrp-xbox]{214} `{confidence: snippet}`.
- **Input:** known target-population composition over the adjustment variables. **Assumption** (general to the approach, not shown in fetched text): selection depends only on the adjustment variables. `extends`.
- **Intended context:** online panels, opt-in polls. Reported test: a highly skewed Xbox sample whose raw result pointed to a landslide gave estimates in line with poll aggregators after adjustment [msa-estimation-mrp-xbox]{214}.

### F9. Counterfactual-meta reweighting to separate operator skill from strategy strength (informal)
- **Native concepts:** overall win rate = sum over opponents of matchup win rate times opponent popularity; hold the meta fixed and vary the skill stratum (or the reverse) to attribute change to skill vs field [msa-estimation-hs-skill-dr278]{212}. Input: matchup rates and counts by skill stratum. The author states the premise that the matchup change is entirely due to pilot skill is an assumption; commenters raised small samples and self-selection into the data pool [msa-estimation-hs-skill-dr278]{212}.
- Only a community forum analysis was found; no formal causal design was found in this search.

## Scenarios (including adverse and correction paths)

1. **Sparse graph, popular pairs over-observed.** Strong competitors play often; a few pairs have many games and most have none. F1/F2 give estimates for unseen pairs via latent strength; F5 says the ranking may only be set-identified and outputs which orderings remain [msa-estimation-mnar-ranking]{211}. Elo's population solution depends on the pairing frequency matrix once play is non-transitive [msa-estimation-elo-intransitivity]{200}.
2. **Cyclic matchups.** F1/F2 scalar ratings give all of rock, paper, scissors equal ratings and 50% predictions [msa-estimation-reevaluating-evaluation]{201}. Correction path: add a cyclic component (F4); cost: more parameters, non-convex loss, no regret guarantee [msa-estimation-elo-sparsity]{204}.
3. **A new category appears.** F6 pooling lets a sparse region borrow growth advantage from others, large gains where single-region estimates had errors near 12% [msa-estimation-hier-variant-nowcast]{203}; F7 is untested for emergence (not documented here: unknown).
4. **Biased sample of the field.** F8 corrects if adjustment variables and population totals exist; raw skewed samples can be badly wrong [msa-estimation-mrp-xbox]{214}. F6's paper does not test whether pooling corrects within-region sampling bias [msa-estimation-hier-variant-nowcast]{203}.
5. **Over-shrinkage.** On more homogeneous subsets, familiar methods beat the newer nonparametric empirical Bayes procedure [msa-estimation-brown-batting]{208}; in sparse BT fits ridge needed more shrinkage than bias-reduced ML [msa-estimation-ridge-paired]{202}.

## Evidence by level per family

Levels: designed/advocated (D), documented (Doc), demonstrated on real data (Dem), independently measured by someone other than the proposers (Ind). "Unknown" means not found in fetched sources, not absence.

| Family | D | Doc | Dem | Ind |
|---|---|---|---|---|
| F1 regularised BT | yes | yes | EPL 1995-2023, one sport [msa-estimation-ridge-paired]{202}; survey and sports data [msa-estimation-eb-pairwise]{205} | unknown |
| F2 Elo/Glicko | yes | yes [msa-estimation-glicko-wiki]{210} | Elo competitive on eight real datasets [msa-estimation-elo-sparsity]{204} | Elo behaviour examined by outside authors [msa-estimation-elo-intransitivity]{200}, [msa-estimation-elo-sparsity]{204} |
| F3 EB / SAE | yes | yes [msa-estimation-sae-pfeffermann]{207} | batting field test [msa-estimation-brown-batting]{208} | unknown |
| F4 non-transitive | yes | yes [msa-estimation-reevaluating-evaluation]{201} | AoE2, Hearthstone, Brawl Stars logs [msa-estimation-counter-compositions]{213} | outside re-analysis of Elo claim [msa-estimation-elo-intransitivity]{200}; comparative test [msa-estimation-elo-sparsity]{204} |
| F5 partial identification | yes | yes | one empirical application (not attested here) | unknown |
| F6 growth-advantage + pooling | yes | yes | eight countries, 2022 [msa-estimation-hier-variant-nowcast]{203} | unknown |
| F7 Dirichlet ARMA | yes | yes | one Airbnb market [msa-estimation-bdarma]{209} | unknown |
| F8 reweighting / MRP | yes | yes | Xbox polls vs aggregators [msa-estimation-mrp-xbox]{214} | unknown |
| F9 counterfactual meta | informal | no | one community analysis [msa-estimation-hs-skill-dr278]{212} | unknown |

## Disconfirming analysis

- *Elaborate beats simple?* Searched for the reverse and found it: Elo and Elo-like systems often beat the non-transitive (Elo2k) and per-pair (Pairwise) models on real data, with sparsity the main driver; in dense regimes the richer models can win [msa-estimation-elo-sparsity]{204}. Caveat from the same paper: some dense sets were built by duplicating games.
- *Does shrinkage always help?* No: on homogeneous subsets the newer procedure did worse than familiar ones, though the naive current-average predictor was worst everywhere [msa-estimation-brown-batting]{208}; small-area gains can be overstated when sampling variances are treated as known, and models cannot compensate for weak covariates [msa-estimation-sae-pfeffermann]{207}.
- *Does pooling fix bias?* The pooled nowcast paper does not test it [msa-estimation-hier-variant-nowcast]{203}.
- *Do more elaborate compositional models win?* Mixed: the richest B-DARMA variant led in one market, but simpler structure was close and gains depend on the true data-generating process [msa-estimation-bdarma]{209}.
- *Cyclic structure in real data?* Test rejects Bradley-Terry on all eight real datasets [msa-estimation-elo-sparsity]{204}, yet scalar models still predicted well there; counter-table gains were large in some games but accuracy stayed near 51% in League of Legends [msa-estimation-counter-compositions]{213}.
- Not found in any fetched source: a direct comparison of F5 against F1-F4 on the same data; any F7 test on a sparse, irregular, regime-shifting series; formal skill-vs-strategy identification.

## Contradictions

- **Whether Elo "fails" under intransitivity.** Position A: Elo has no predictive power on rock-paper-scissors, ratings equal, 50% for all pairs [msa-estimation-reevaluating-evaluation]{201}. Position B: a final Elo rating exists and is unique for a connected pairing graph, but depends on pairing frequencies, and that earlier failure claim was made without proof [msa-estimation-elo-intransitivity]{200}. Position C: Elo's online-learning guarantee holds under misspecification and it predicts well on sparse real data despite rejecting Bradley-Terry [msa-estimation-elo-sparsity]{204}. These speak to different notions of failure (prediction on cyclic cells, rating identity, aggregate loss); `{contested: definition of failure}`.
- **Usefulness of rich vs simple models** differs by data density across [msa-estimation-elo-sparsity]{204} and [msa-estimation-counter-compositions]{213}, which report large accuracy gains of a counter table with many matches; sparsity regimes differ, so `{incommensurable: sparsity regime}`.

## Open questions and evidence absences

- Sample-selection correction for composition (F8) is documented for polls; no fetched source applies it to a competitive-game field.
- Joint estimation of composition and matchup strength, where popularity itself depends on perceived strength, was not surfaced `{inferred: absence in this search}`.
- Bradley-Terry MLE non-existence on disconnected graphs appeared only in search text, not a fetched source.
- How to carry uncertainty from pair estimates to a downstream decision is outside this facet.
- PDF-only sources (MRP full text, Hearthstone entropy paper, EB shrinkage paper) were read at abstract level; full methods unknown.

## Vocabulary (same concept, different communities)

- *Borrowing strength / partial pooling / shrinkage / regularisation / ridge penalty* — small-area, multilevel, and machine-learning usage of one idea.
- *Direct estimate vs synthetic estimate* (small-area) ~ *unpooled vs fully pooled* (multilevel).
- *Selection matrix Q / tournament graph / comparison topology / matchmaking* — who plays whom.
- *Intransitivity / cyclic component / non-transitive / rock-paper-scissors* [msa-estimation-elo-intransitivity]{200}.
- *Relative fitness / growth advantage* (genomics) ~ trend in log-ratio of shares (compositional statistics).
- *Poststratification / pseudo-weights / quasi-randomisation / calibration* — reweighting to a target population.
- *Ratings deviation* (Glicko) ~ posterior standard deviation.
- *Identified set / partial identification* (econometrics) ~ the set of rankings still consistent with data.
- *Estimated win rate* (community) = field-weighted average of matchup rates [msa-estimation-hs-skill-dr278]{212}.

## Possible categories not captured by the six jobs

- **Joint strategic feedback:** composition and matchup strength co-determine each other (choices respond to published win rates); the entropy and conditional-behaviour framing of archetype choice points at this [msa-estimation-hearthstone-archetype]{206}.
- **Data-provenance classification** (how a result was published, which events appear) as its own job upstream of both estimates.
- **Operator skill** as a separate estimand (F9) distinct from strategy strength.

## Revisit if

- A fetched full-text source for MRP, empirical-Bayes pairwise shrinkage, or the Hearthstone entropy paper changes the claims above.
- Any study compares F1-F5 on the same sparse competitive-game data with held-out later results.
- A formal causal design for skill-vs-strategy separation is found.
