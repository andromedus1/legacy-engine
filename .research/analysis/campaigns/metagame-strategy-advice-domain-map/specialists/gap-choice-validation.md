---
provenance: agent-synthesis
updated: 2026-12-19
campaign: metagame-strategy-advice-domain-map
facet: gap-choice-validation
refresh: 1
---

# Choice rules and validation mechanisms: candidate gap families (a)–(n)

Neutral landscape. Each candidate is described in its home field's words from fetched sources. Evidence levels: advocated / documented / demonstrated by proposers / independently measured. "Game application" records whether any *fetched* source applies the mechanism to competitive-game or tournament data. Web search also surfaced community card-game write-ups (sample-size and mirror-match remarks); they were not fetched, so no claim here rests on them.

Read depth: most PDFs were read as text in part (abstract, introduction, definitions, selected passages), not end to end; each attestation says which parts. Sources marked `search-summary` were read only as tool-processed extracts.

## Summary table

| # | Candidate | Status | Home field | Evidence level | Game/tournament application in fetched sources |
|---|---|---|---|---|---|
| a | Posterior expected utility vs plug-in | found (decision-theory framing; no standalone textbook fetched) | statistical decision theory / econometrics | documented (theory, one empirical illustration) | none |
| b | Probability of being best / rank-probability criteria | found | network meta-analysis | documented + critiqued | none |
| c | Abstention (reject option) and small-cell suppression | found | machine learning; public-health statistics | documented | none |
| d | Value-of-information deferral | found (EVSI/ENPVSI); optimal stopping not found | health-economic decision analysis | documented | none |
| e | Satisficing with multiple aspiration levels | found (one discrete-choice model; extract only) | behavioural decision research | demonstrated by proposers | none |
| f | Choice adjusted for decision-maker's own skill/familiarity | found in part (ITR; familiarity named as a consideration) | biostatistics | demonstrated by proposers (extract only) | none |
| g | Forward validation of rankings | found | sports statistics; rating-system evaluation | demonstrated by proposers, one independently-measured comparison of metrics | yes (tournaments; battle royale games) |
| h | Bounded evaluation under unobserved counterfactuals | found | econometrics; offline RL | demonstrated by proposers | none |
| i | Selective-recommendation evaluation (risk–coverage) | found | machine learning | demonstrated by proposers, with a critique | none |
| j | Failure attribution / forecast-error decomposition | found in part (structural-shock decomposition); "substitute realised inputs into frozen forecast" not found as a named method in fetched sources | macroeconomic forecasting | demonstrated by proposers (illustration) | none |
| k | Negative controls / placebo tests | found | epidemiology | advocated, with stated limits (extract only) | none |
| l | Real-time / vintage evaluation | found | macroeconomic forecasting | documented, with mixed findings | none |
| m | Synthetic-ground-truth validation | found | Bayesian computation | demonstrated by proposers | none |
| n | Anytime-valid monitoring | found | sequential statistics | documented (review) | none |

## (a) Posterior (Bayesian) expected utility versus point-estimate plug-in

- **Status:** found, via a decision-theory paper that contrasts the two. No general textbook source was fetched, so the generic claim "integrating over posterior uncertainty beats plug-in" is not independently sourced here.
- **Native concepts:** Bayes decision, minimise posterior risk, plug-in rule, oracle rule, average (integrated) risk, bootstrap decision, quasi-Bayes decision [msa-gapchoice-cms-partial-id]{805}.
- **Principle:** choose the action with the smallest risk averaged over the posterior (or bootstrap) distribution of the estimated inputs, instead of inserting one estimate into the rule that would be optimal if the inputs were known [msa-gapchoice-cms-partial-id]{805}.
- **Inputs and assumptions:** a payoff model, a finite choice set, a posterior or bootstrap distribution for the estimable inputs; for any Bayes version, a prior. The authors record the standard criticism that Bayes decisions are justified only if a credible subjective prior can be elicited, and that where a parameter is only partially identified the prior is not updated by data, so the decision depends on it even asymptotically [msa-gapchoice-cms-partial-id]{805}.
- **Uncertainty treatment:** statistical uncertainty in the estimable inputs is averaged over; ambiguity from partial identification is handled by a separate minimax step (so the proposed rule is a hybrid, not pure posterior expected utility) [msa-gapchoice-cms-partial-id]{805}.
- **Where used:** treatment adoption (job-training example) and pricing [msa-gapchoice-cms-partial-id]{805}.
- **Evidence level:** documented (asymptotic theory by the proposers, one empirical illustration where the rule's recommendations differ from the plug-in rule for some sub-populations) [msa-gapchoice-cms-partial-id]{805}. The paper cites Manski's numerical experiments as showing plug-in rules "may perform poorly" under finite-sample minimax regret, which is the paper's attribution to another author, not independently checked here [msa-gapchoice-cms-partial-id]{805}.
- **Game application:** none found.

## (b) Probability of being best / rank-probability criteria

- **Status:** found in network meta-analysis (NMA); Bayesian A/B-testing and Thompson-sampling sources were not fetched, so those home-field descriptions are **not found** in this refresh.
- **Native concepts:** probability of being best, rank probabilities, cumulative ranking curve, SUCRA (surface under the cumulative ranking curve), P-score (frequentist analogue) [msa-gapchoice-rucker-pscore]{801}.
- **Principle:** summarise the posterior distribution of each option's rank, then pick or report the option most likely to be best or near best [msa-gapchoice-mbuagbaw-sucra]{800}.
- **Inputs and assumptions:** posterior distributions of all options' effects (Bayesian), or point estimates and standard errors under normality (P-score, "means of one-sided p-values") [msa-gapchoice-rucker-pscore]{801}. A frequentist reading of "probability that A is better than B" is strictly not meaningful, as the authors put it [msa-gapchoice-rucker-pscore]{801}.
- **Uncertainty treatment:** carried through the rank distribution, but the critiques say it is incompletely carried. Probability of being best "does not take uncertainty into account" on its own [msa-gapchoice-rucker-pscore]{801}; SUCRA ignores effect magnitude and cannot show whether chance explains differences; identical SUCRA values can arise from high- or very-low-certainty evidence [msa-gapchoice-mbuagbaw-sucra]{800}.
- **Where used:** two thirds of published NMAs report some form of ranking, per the Mbuagbaw commentary's own citation [msa-gapchoice-mbuagbaw-sucra]{800}.
- **Evidence level:** documented, with explicit critique. The P-score paper found SUCRA and P-score numerically nearly identical and concluded neither "offer[s] a major advantage compared to looking at credible or confidence intervals" [msa-gapchoice-rucker-pscore]{801}. In the Mbuagbaw worked example none of 15 paired comparisons had high-certainty evidence [msa-gapchoice-mbuagbaw-sucra]{800}.
- **Game application:** none found.

## (c) Abstention: reject option, and cell-level suppression

Two mechanisms with different principles that share an outward behaviour (an estimate is withheld).

**(c1) Reject option / selective prediction**
- **Native concepts:** selective classification, classification with a reject option, selection function g, coverage, risk–coverage trade-off, confidence scoring function, rejection threshold [msa-gapchoice-elyaniv-reject]{802}, [msa-gapchoice-augrc-eval]{803}.
- **Principle:** output a prediction only where confidence is sufficient, trading coverage for lower risk on the predictions made; mechanisms are largely "when confused or when in doubt, refuse to classify" [msa-gapchoice-elyaniv-reject]{802}.
- **Inputs and assumptions:** a classifier, a confidence score, a threshold; the El-Yaniv–Wiener analysis is for the noise-free setting [msa-gapchoice-elyaniv-reject]{802}. Origin is attributed to Chow (1957, 1970) with Bayesian solutions for known distributions [msa-gapchoice-elyaniv-reject]{802}.
- **Uncertainty treatment:** confidence is a score; the authors state they know of no thorough comparison of the many rejection mechanisms [msa-gapchoice-elyaniv-reject]{802}.
- **Evidence level:** demonstrated by proposers; evaluation practice is itself criticised (see (i)).

**(c2) Small-number suppression and display rules**
- **Native concepts:** cell suppression, complementary (secondary) suppression, aggregation, minimum cell size, relative standard error (RSE), denominator cutoff [msa-gapchoice-oregon-small-numbers]{812}, [msa-gapchoice-chhs-suppression]{813}.
- **Principle (confidentiality variant):** suppress cells whose underlying population is small, because disclosure risk depends on denominator size; suppress complementary cells so totals cannot be used to back-calculate [msa-gapchoice-oregon-small-numbers]{812}.
- **Principle (reliability variant):** suppress estimates whose RSE or denominator makes them statistically unreliable. A compilation attributes to named surveys rules such as RSE above 20% (CHIS), fewer than 70 sample cases or RSE above 30% (MEPS), fewer than 50 cases or RSE above 30% (NHIS), RSE above 17.5% (NHSDA), fewer than 20 valid responses (CAHPS); this is an extract-level reading [msa-gapchoice-chhs-suppression]{813}.
- **Distinction in the source itself:** the Oregon guideline states the rationale for reliability suppression "is different" and that the report "will not address the reliability issue" [msa-gapchoice-oregon-small-numbers]{812}. Thresholds in the compilation vary by program, so no single minimum exists in these sources [msa-gapchoice-chhs-suppression]{813}.
- **Uncertainty treatment:** not an uncertainty estimate; a threshold gate. The Oregon guideline names aggregation and suppression as the methods "least compromising to the integrity of the data" [msa-gapchoice-oregon-small-numbers]{812}.
- **Evidence level:** documented as agency practice; no fetched source measures whether suppression improves decisions.
- **Game application:** none found for either variant.

## (d) Value-of-information deferral

- **Status:** found for expected value of sample information; **optimal stopping not found** as a fetched source.
- **Native concepts:** expected value of information, expected net present value of sample information (ENPVSI), immediate reimbursement versus withholding, only-in-research and only-with-research strategies [msa-gapchoice-hall-enpvsi]{804}.
- **Principle:** compare adopting now with waiting for additional evidence, valuing the evidence by how much it would reduce the risk of a wrong decision, net of research cost, research time and what happens during the wait [msa-gapchoice-hall-enpvsi]{804}.
- **Inputs and assumptions:** a decision model with uncertain parameters, costs and a time profile of the information. In this paper the information is a *commissioned* trial; whether the same logic applies to information that arrives anyway (for example, results from events that will occur before a decision deadline) is not addressed in the fetched text. {inferred: gap} The paper's contribution is adding time and patient outcomes during the wait to the calculation [msa-gapchoice-hall-enpvsi]{804}.
- **Uncertainty treatment:** expectation over parameter uncertainty.
- **Evidence level:** documented; the paper's example shows that the net benefit of a strategy depends on the willingness-to-pay threshold (one strategy negative until about 60,000 pounds, another positive above 45,000 pounds in that illustration) [msa-gapchoice-hall-enpvsi]{804}.
- **Game application:** none found.

## (e) Satisficing under several minimum requirements

- **Status:** found as a discrete-choice model of satisficing; Simon's original and multi-criteria comparisons were not fetched (a search extract mentioned them; not cited).
- **Native concepts:** satisficing, aspiration level, threshold utility, secondary rule, lexicographic choice, elimination by aspects [msa-gapchoice-sandorf-satisficing]{815}.
- **Principle:** evaluate alternatives in order and take the first one that clears an aspiration threshold, falling back to a secondary rule if none does [msa-gapchoice-sandorf-satisficing]{815}.
- **Inputs and assumptions:** the paper's threshold is a function of per-attribute aspiration levels combined into one scalar; it contrasts this with a model in which an alternative is satisfactory only if *all* attribute levels are. Evaluation order must be known; the threshold is held constant [msa-gapchoice-sandorf-satisficing]{815}. This is an extract-level reading.
- **Uncertainty treatment:** random component on the threshold; no treatment of input-estimate uncertainty described.
- **Evidence level:** demonstrated by proposers. On synthetic data the model recovered parameters but gains in choice prediction were "relatively modest" (about 1.78%–7.60%); in the wine experiment one treatment with known search order improved fit by about 30 log-likelihood units [msa-gapchoice-sandorf-satisficing]{815}.
- **Game application:** none found. The source models how people choose, not how an adviser should recommend.

## (f) Choice adjusted for the decision-maker's own skill or familiarity

- **Status:** found in part. Individualised treatment rules (ITRs) are the home-field mechanism; familiarity as a consideration appears in NMA guidance.
- **Native concepts:** individualized treatment rule, decision rule mapping characteristics to treatment, mean response under the estimated versus optimal rule [msa-gapchoice-qianmurphy-itr]{816}.
- **Principle:** learn from trial data a rule that recommends different options to different individuals to maximise mean response [msa-gapchoice-qianmurphy-itr]{816}.
- **Inputs and assumptions:** clinical-trial data with individual characteristics; a two-step l1-penalised regression of the conditional mean response; a finite-sample bound on the gap to the optimal rule. The abstract page does not state randomisation or misspecification assumptions [msa-gapchoice-qianmurphy-itr]{816}. Extract-level reading.
- **Uncertainty treatment:** performance bound on the learned rule; not described as propagating estimate uncertainty into the recommendation.
- **Familiarity:** the Mbuagbaw commentary lists "a clinician's familiarity with use of a particular treatment" among considerations beyond SUCRA rank, with no method given [msa-gapchoice-mbuagbaw-sucra]{800}.
- **Evidence level:** demonstrated by proposers (ITR); advocated only (familiarity).
- **Game application:** none found. {inferred: absence} ITRs need many individuals with repeated assignment; a per-player rule for a small sample of events is not shown in the fetched sources.

## (g) Forward validation of rankings

- **Native concepts:** pre-tournament prediction, Tournament Rank Probability Score (TRPS), Kendall's tau, top-k, NDCG, MRR, MAE, rolling/expanding windows [msa-gapchoice-trps-tournament]{808}, [msa-gapchoice-battleroyale-rank-metrics]{809}.
- **Principle:** score a predicted ordering or full-tournament distribution fixed in advance against the realised ordering, with a metric whose treatment of near misses and of high ranks is explicit.
- **TRPS:** takes distance between ranks into account, handles partial rankings, is weightable (for example, weights that care only about the winner or only about passing the group stage); motivated by the claim that tournament predictions are usually judged "on an overly simplistic basis" such as how the winner was ranked [msa-gapchoice-trps-tournament]{808}. It also uses historic tournaments to weight an ensemble [msa-gapchoice-trps-tournament]{808}.
- **Rank-metric comparison:** in team battle-royale data (over 25,000 matches; Elo, Glicko, TrueSkill; PreviousRank baseline) the authors conclude Kendall's tau "is not an appropriate metric" there, because it is disrupted by new players and ignores deviations, and find NDCG more reliable and adjustable in focus [msa-gapchoice-battleroyale-rank-metrics]{809}. MAE treats rank 1 vs 6 like rank 90 vs 95 [msa-gapchoice-battleroyale-rank-metrics]{809}.
- **Inputs and assumptions:** an ordering or rank distribution fixed before outcomes; metric choice changes conclusions.
- **Uncertainty treatment:** TRPS scores probabilistic predictions; tau and NDCG score point rankings.
- **Evidence level:** demonstrated by proposers; the battle-royale metric comparison is the closest to an empirical measurement of metrics against each other, on one dataset.
- **Game application:** yes, but about rating systems and one-shot sports tournaments; neither source concerns evaluating advice about which strategy to bring.

## (h) Bounded evaluation when counterfactual outcomes are not observed

- **Native concepts:** partial identification, identified set, sensitivity model, bounds on policy value, minimax regret [msa-gapchoice-cms-partial-id]{805}, [msa-gapchoice-kallus-zhou-cr]{817}.
- **Principle:** when the value of a policy cannot be pinned down because actions in the data were confounded, report the interval of values consistent with the data and an assumption about how strong the confounding can be [msa-gapchoice-kallus-zhou-cr]{817}.
- **Inputs and assumptions:** logged data from a behaviour policy; a sensitivity model; in the fetched abstract, confounding "stationary or baseline" [msa-gapchoice-kallus-zhou-cr]{817}. Extract-level reading.
- **Uncertainty treatment:** an interval rather than a point; bounds proven to converge to the sharp bounds with more data; computation is hard (nonconvex) and approximated [msa-gapchoice-kallus-zhou-cr]{817}.
- **Related:** the Christensen–Moon–Schorfheide paper handles *choice* (not evaluation) under partial identification using the maximum risk over the identified set [msa-gapchoice-cms-partial-id]{805}.
- **Evidence level:** demonstrated by proposers (gridworld experiment per the extract).
- **Game application:** none found.

## (i) Selective-recommendation evaluation (risk–coverage)

- **Principle:** report how often the system advises (coverage) together with its error rate when it does (risk), across thresholds [msa-gapchoice-augrc-eval]{803}.
- **Inputs and assumptions:** a confidence score and labels for accepted predictions. Evaluation at fixed working points versus multi-threshold summaries is distinguished [msa-gapchoice-augrc-eval]{803}.
- **Critique from within the field:** AURC, the most prevalent summary, "fails to adequately translate the risk from specific working points into a meaningful aggregated evaluation score"; the proposed AUGRC is read as "the average risk of undetected failures" and changed metric rankings on 5 of 6 datasets in the authors' benchmark [msa-gapchoice-augrc-eval]{803}.
- **Evidence level:** demonstrated by proposers (benchmark of 6 datasets and 13 confidence scoring functions); not independently replicated in fetched material.
- **Game application:** none found.

## (j) Failure attribution / forecast-error decomposition

- **Status:** found in part. The fetched source decomposes forecast errors and revisions into structural shocks inside a model; the specific technique of substituting realised inputs into a frozen forecast was **not found** as a named method in a fetched source (a search snippet mentioned conditional-forecast tools and counterfactual attribution; not fetched, not cited).
- **Native concepts:** forecast error relative to outturn, forecast revision, structural shocks, real-time forecasting [msa-gapchoice-boe-structural-forecast]{811}.
- **Principle:** use the identified structural form of the model to say which shocks explain why a forecast missed and why it was revised after new data arrived [msa-gapchoice-boe-structural-forecast]{811}.
- **Inputs and assumptions:** a structural vector autoregression with normally distributed, identity-covariance structural shocks and an identification scheme; the attribution is only as credible as that identification [msa-gapchoice-boe-structural-forecast]{811}.
- **Uncertainty treatment:** not examined in the part read.
- **Evidence level:** demonstrated by proposers (stylised UK inflation exercise: forecast revised upward due to supply-side shocks, demand-side shocks and a revision in past shocks) [msa-gapchoice-boe-structural-forecast]{811}.
- **Game application:** none found.

## (k) Negative controls / placebo tests

- **Native concepts:** negative control outcome, negative control exposure, U-comparability, common causes [msa-gapchoice-lipsitch-negctrl]{814}.
- **Principle:** include an outcome (or exposure) that cannot be causally affected by the exposure of interest but shares its confounders; an association signals bias in the main estimate [msa-gapchoice-lipsitch-negctrl]{814}.
- **Inputs and assumptions:** subject-matter knowledge that the control is causally null and shares common causes; the paper says controls will be "only approximately U-comparable, at best" [msa-gapchoice-lipsitch-negctrl]{814}.
- **Uncertainty treatment:** qualitative; a failed control is "a sensitive, but blunt, tool", and bias magnitude "cannot generally be inferred" from it [msa-gapchoice-lipsitch-negctrl]{814}. A null result need not clear the main analysis [msa-gapchoice-lipsitch-negctrl]{814}.
- **Evidence level:** advocated, with stated limits (extract-level reading).
- **Game application:** none found. Use against *leakage* in predictive evaluation (the facet's framing) was not found in fetched sources; the fetched use is confounding in observational studies.

## (l) Real-time (vintage) evaluation

- **Native concepts:** vintage, real-time data set, latest-available data, data revision [msa-gapchoice-croushore-vintage]{810}.
- **Principle:** evaluate forecasts using the information set available at each past date, because evaluating on later-revised data "may be misleading" [msa-gapchoice-croushore-vintage]{810}.
- **Inputs and assumptions:** archived snapshots of the data at each date.
- **Uncertainty treatment:** none specific; the question is how big the effect of revisions is.
- **Evidence level:** documented, mixed. In the authors' ARIMA example, over long periods forecast-error statistics "are not sensitive" to real-time versus latest data, though forecasts for isolated periods can diverge; they suspect this may not generalise to other model classes [msa-gapchoice-croushore-vintage]{810}. The paper cites earlier work finding large effects (Diebold & Rudebusch on the leading-indicator index) and much smaller ones (Trivellato & Rettore) [msa-gapchoice-croushore-vintage]{810}; these are the paper's attributions.
- **Game application:** none found.

## (m) Validation against synthetic ground truth

- **Native concepts:** simulation-based calibration (SBC), rank statistics, generative model, posterior calibration [msa-gapchoice-sbc-talts]{806}.
- **Principle:** draw parameters and data from the generative model, run the inference algorithm, and check that the true parameter's rank among the posterior draws is uniform; deviations indicate implementation or algorithm failure [msa-gapchoice-sbc-talts]{806}.
- **Inputs and assumptions:** "just one assumption: that we have a generative model for our data" [msa-gapchoice-sbc-talts]{806}. Calibration is relative to the assumed model, so it validates the computation, not whether the model describes the world [msa-gapchoice-sbc-talts]{806}.
- **Parameter-recovery example from another field:** the satisficing paper checks that its estimator recovers parameters on data generated from the model [msa-gapchoice-sandorf-satisficing]{815}.
- **Evidence level:** demonstrated by proposers.
- **Game application:** none found.

## (n) Monitoring valid under repeated looks

- **Native concepts:** safe anytime-valid inference (SAVI), e-process, confidence sequence, test martingale, optional stopping [msa-gapchoice-savi-ramdas]{807}.
- **Principle:** evidence measures built from betting-style test martingales stay valid at any stopping time, so continuous monitoring and stopping "for any reason" does not inflate error [msa-gapchoice-savi-ramdas]{807}.
- **Inputs and assumptions:** a hypothesis or functional to track; the sampling-until-significant fallacy is the target ("sampling to a foregone conclusion") [msa-gapchoice-savi-ramdas]{807}. Whether the assumptions hold for tournament data (non-iid, shifting field) is not addressed in the part read. {inferred: gap}
- **Uncertainty treatment:** time-uniform guarantees by construction.
- **Evidence level:** documented (review article by the field's principal authors; not an independent assessment).
- **Game application:** none found.

## Decision dimensions with reusable values

- **Decision commitment:** must pick (a, b, e) / shortlist (b rank sets) / abstain (c1, c2) / defer (d).
- **Information timing:** decide on current data (a, b, e) / wait for commissioned information (d) / wait for information that arrives anyway {inferred: not covered by (d)'s fetched text} / sequentially monitored with stopping at any time (n).
- **Uncertainty carried to the decision:** point estimate (plug-in) / distribution averaged (a) / rank distribution (b) / interval or identified set (h) / confidence score with threshold (c1) / sample-size gate (c2).
- **Decision-maker side information:** none / aspiration levels (e) / individual characteristics (f).
- **Validation target:** ordering of options (g) / when-advice-is-given and risk when given (i) / value of a policy when counterfactuals are unobserved (h) / error causes (j) / computation correctness (m) / data availability at decision time (l) / evaluation artefacts (k) / repeated-look error control (n).
- **Evaluation metric class:** pairwise-agreement (tau) / distance-aware (TRPS, MAE) / position-weighted (NDCG, weighted TRPS) / threshold-aggregated (AURC, AUGRC).

## Scenarios, including adverse paths

- **Many options, thin evidence, confident ranking (b):** the ranking looks decisive while the underlying evidence is weak; the Mbuagbaw example had no high-certainty paired comparison yet a clear SUCRA gradient [msa-gapchoice-mbuagbaw-sucra]{800}.
- **Prior dominates (a):** where an input is only partially identified, the posterior-based decision still depends on the prior asymptotically [msa-gapchoice-cms-partial-id]{805}.
- **Abstention that is never exercised or never evaluated (c1, i):** a system that abstains must be judged on coverage and risk jointly; a single summary can reorder methods (AURC versus AUGRC) [msa-gapchoice-augrc-eval]{803}.
- **Suppression that hides everything (c2):** thresholds vary widely (from 3 to 70 or more cases in the compiled rules), so a sparse data source can leave little unsuppressed; the sources do not quantify this loss [msa-gapchoice-chhs-suppression]{813}.
- **Evaluation on revised data (l):** a method looks better against later-corrected inputs than it did live; the effect was small over long samples and larger in isolated periods in the one example read [msa-gapchoice-croushore-vintage]{810}.
- **New entrants distort rank metrics (g):** tau was disrupted by new players in the battle-royale data [msa-gapchoice-battleroyale-rank-metrics]{809}.
- **Negative control passes but bias remains (k):** a control tied to only some confounders can be null while the main estimate is biased [msa-gapchoice-lipsitch-negctrl]{814}.
- **Calibrated computation, wrong model (m):** SBC passes whenever the algorithm is right for the assumed model [msa-gapchoice-sbc-talts]{806}.

## Contradictions

- **Value of rank-probability summaries (b):** Mbuagbaw et al. say rankings are widely reported and should be read with certainty assessments, listing five ways they mislead [msa-gapchoice-mbuagbaw-sucra]{800}; Rucker & Schwarzer find SUCRA and P-score nearly identical and that neither offers a major advantage over intervals [msa-gapchoice-rucker-pscore]{801}. {contested: whether rank summaries add anything beyond intervals}. Not a head-on contradiction (both caution), but the sources do not agree on whether to use them.
- **Vintage sensitivity (l):** Croushore & Stark report that long-sample error statistics were not sensitive to vintage in their example, while citing other studies that found large effects [msa-gapchoice-croushore-vintage]{810}. {ambiguous: depends on model, series persistence and revision persistence per the authors}.
- **Rank metric adequacy (g):** TRPS authors criticise winner-only or top-team evaluation [msa-gapchoice-trps-tournament]{808}; battle-royale authors reject tau and prefer NDCG [msa-gapchoice-battleroyale-rank-metrics]{809}. Different games and tasks; {incommensurable: no shared dataset or task}.

## Disconfirming analysis

- (a): searched attested sources for evidence that posterior-based rules fail to beat plug-in. Found only the prior-dependence criticism and the asymptotic result that plug-in rules can be sub-optimal [msa-gapchoice-cms-partial-id]{805}; no independent empirical test. Claim kept at "documented".
- (b): disconfirming material is abundant and is reported above [msa-gapchoice-mbuagbaw-sucra]{800}, [msa-gapchoice-rucker-pscore]{801}.
- (c1)/(i): the evaluation-metric critique is the main disconfirming item [msa-gapchoice-augrc-eval]{803}. No source measured whether abstention improves downstream decisions.
- (c2): the Oregon source disclaims reliability, so the confidentiality literature does not support reliability suppression; reliability rules come only from a compilation read as an extract [msa-gapchoice-oregon-small-numbers]{812}, [msa-gapchoice-chhs-suppression]{813}.
- (d): the fetched paper shows the answer depends on a threshold and on strategy design, not that deferral is always better [msa-gapchoice-hall-enpvsi]{804}.
- (e): the satisficing paper's own gains were modest on synthetic data [msa-gapchoice-sandorf-satisficing]{815}.
- (k): the originating paper lists limits on sensitivity and specificity [msa-gapchoice-lipsitch-negctrl]{814}.
- (l): the long-sample null result [msa-gapchoice-croushore-vintage]{810}.
- No fetched source reports a failure or success of any of (a)–(n) on competitive-game strategy-choice data.

## Open questions and evidence absences

- No fetched source applies any choice rule (a–f) or the monitoring, bounding, attribution, negative-control, vintage or synthetic-validation mechanisms (h–n) to competitive-game or tournament strategy data. Only (g) has game/tournament sources, and those concern rating systems and one-shot tournament forecasts.
- Not found in this refresh: Bayesian A/B-testing and Thompson-sampling descriptions of probability-of-being-best; optimal-stopping sources; Simon's original satisficing and multi-criteria comparisons; a method that substitutes realised inputs into a frozen forecast; use of negative controls to detect leakage in predictive evaluation; per-player skill-adjusted strategy recommendation.
- Do the rank metrics in (g) behave the same when the "items" are strategies whose field share changes over time? Not addressed in fetched text.
- Does (d)'s logic extend to information that arrives regardless of the decision? Not addressed in fetched text.
- Evidence levels for (e), (f), (h), (k) rest on extracts of the abstract or page, not full text.

## Vocabulary

probability of being best; rank probability; cumulative ranking curve; SUCRA; P-score; plug-in rule; oracle rule; Bayes decision; bootstrap decision; identified set; partial identification; sensitivity model; minimax regret; selective classification; reject option; selection function; coverage; selective risk; risk–coverage curve; AURC; AUGRC; cell suppression; complementary suppression; relative standard error; EVSI; ENPVSI; only-in-research; only-with-research; satisficing; aspiration level; individualized treatment rule; Tournament Rank Probability Score; Kendall's tau; NDCG; vintage; real-time data set; structural shock; forecast revision; negative control outcome; U-comparability; simulation-based calibration; rank statistic; e-process; confidence sequence; test martingale; optional stopping.

## Revisit if

- A source applying any of (a)–(n) to a competitive-game, esports or sports-strategy dataset is found; that would change the "game application: none" entries.
- Full texts of the extract-level sources (Lipsitch, Sandorf et al., Qian & Murphy, Kallus & Zhou, CHHS compilation) are read and differ from the extracts.
- Bayesian A/B-testing, Thompson-sampling or optimal-stopping primary sources are fetched.
- The AUGRC critique or the SUCRA critique is answered in later literature.
- The orchestrator's map assigns any of these candidates to an existing family, which would change whether they count as distinct principles.
