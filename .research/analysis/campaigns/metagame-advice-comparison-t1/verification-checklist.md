---
provenance: agent-verification
updated: 2026-12-20
gate: adversarial-read
assessed_input: parent.md as composed on 2026-12-20, before any correction; six specialist briefs; attestations; lint-parent.txt; dispatch.md; decomposition-rationale.md; acquisitions.md
discipline_sha256_echoed: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
verdict: NEEDS-REVISION
---

# Adversarial-read verification checklist: metagame-advice-comparison-t1/parent.md

**Scope of the read.** I read all of `parent.md`, the six specialist briefs (their Contradictions sections and the specific passages behind the claims below), `dispatch.md`, `decomposition-rationale.md`, `acquisitions.md` and `lint-parent.txt`. I read about 75 of the 110 `mac1-*` attestations in full, including every attestation cited in Cross-facet findings, Contradictions, Disconfirming analysis and Decision relevance. I edited no files. Line numbers refer to `parent.md` unless stated otherwise.

## Checks that passed

- **Approach row count.** The tables have 14 field-model rows (L177–190), 15 decision-rule rows (L196–210) and 15 validation rows (L216–230). That makes 44, which matches the summary.
- **Experiment and section labels.** References to F1–F4 (L468), R1–R4 (L548) and V1–V5 (L614) all match the experiments defined at L622–666. R3 refers to R1 and V3 refers to V1, both correctly. Contradictions are numbered 1–18 and cross-facet findings 1–9.
- **Lens-not-substrate.** There are 101 unique `[handle]{N}` citations. All resolve to `mac1-*` attestations, and every handle-to-number pair matches `references.md`. No citation points at a specialist brief, the domain map or a project document, and no `msa-*` handle is cited.
- **Reduced-depth markers.** The seven reduced-depth attestations are marked where they bear claims, or are named in Limits: kvarven, palacios, levitt, wooders, cochrane, marketshare, demiguel.
- **Figures that match their attestations.** 48.0%; 0.65, 0.64 and 0.61; about 120 competitions; "roughly 80%" (giving 5× by arithmetic); over 63%; 329 papers in 17 fields; 59% of cells under 5 matches; 34.3→23.8 and 8.2→24.5; ~1.2× and "did not improve"; 0.05–0.80 (arithmetic is correct); 0.46–0.64; 900, 400 and 50 trajectories; 10³; 1,097; 0.7% against 2.0%; "explains approximately 20%"; 96.5–98.3% and 2.1%; 2.38 against 2.40; 44% against 96%; 24 of 27; 33,478; 0.85, 1.03, 1.54 and 0.21 (erratum); Beta(8, 8); "less than a 0.17%"; "less reliable"; 7.7–19.6%; 85%; a Brier interval of (−0.00265, −0.00062); half a point of accuracy against tens of points of return.
- **Day 1 to Day 2 figures (L105–106).** I recomputed 17.8, 13.5 and 5.0 from the complete table rows in the attestations as sums of positive share changes. All three are correct.
- **Recommending and ranking.** I found no recommendation and no ranking of approaches. "Decision relevance" is written as conditions throughout.

## (a) Semantic citation-chain walk

**A1 — HIGH. L283: quotation not in the attestation.** The phrase "remain state-of-the-art" is attributed to [mac1-obs-mcshane2016]{1000}. It does not appear in that attestation. It exists only in the observation brief (L152), so the citation is read but not attested. Either add the passage to the attestation or drop the quotation.

**A2 — HIGH. L380–381: quotation not in the attestation.** "the linearity of expectations" is attributed to [mac1-choice-smith-winkler]{1200}. The attestation does not contain it; only the choice brief (L37) does. The same sentence (L379–380) also says "the Bayes rule for a welfare linear in the parameter is the posterior expectation" and cites [mac1-choice-cms-plugin]{1203]. That attestation records only the loss −d·θ and the rule "treat when θ ≥ 0". The source that does state a posterior-expectation rule, [mac1-choice-hall-enpvsi]{1212} ("for the expected mean of theta"), was cited in the brief but dropped from the parent. This is also a CX.1 relevance-weighting failure.

**A3 — HIGH. L336–338, contradiction 11: wrong attribution.** The text says "the same author calls it 'a muddy statistic'". The handle for position A, [mac1-field-pto1-day2-conversion]{1106}, is an article by Henke. The handles for position B, [mac1-field-mc4-day2-breakdown]{1109} and [mac1-field-pto3-day2-breakdown]{1111}, are articles by Karsten. The error is inherited from the encounter brief (L164). As written, the contradiction pits one author against himself, which is false.

**A4 — MEDIUM. Key finding at frontmatter L26 and disconfirming analysis L393–394: claim not supported.** The synthesis says "took tens of thousands of games to resolve" and "25,165 games to resolve a Brier difference". The [mac1-hyg-choe-ramdas]{1511} attestation reports a confidence sequence over the whole sample of 25,165 games. It does not say when the interval first excluded zero. The number of games needed is therefore not attested. The wording should say only that the interval over 25,165 games was narrow.

**A5 — MEDIUM. L271–272: specific not in the attestation.** The text says "a missed leader was scored first by one rule and second by another". [mac1-dval-trps]{1404} records only that log loss "swaps the order of the two best predictions". The idea that the favourites "fared poorly", and hence a "missed leader", comes from the decision-level-validation brief (L81). The attestation does not carry it.

**A6 — MEDIUM. L88–92, cross-facet 2: example does not fit the claim.** The lead-in is "Corrections were no better or worse … when the assumed mechanism did not hold". It is illustrated with [mac1-choice-akm-winners]{1202}, but in that simulation the mechanism did hold. The correction cut median bias from 0.61 to −0.18, and the naive estimate "overestimated the selected arm's true value in essentially every draw". Only median absolute error was slightly worse. [mac1-hyg-roelofs-meta]{1504} is not a comparison between a correction and a naive baseline at all. The 48.0% figure also loses its condition: heterogeneity τ² = 5.

**A7 — MEDIUM. L295–298, contradiction 3: evidence used for a question it does not address.** The repository's "late-round shift … essentially null" is a late-round *skill/performance* measure, not evidence about which opponents a competitor meets. The same source's `meta_shift` docstring says "late-round opponents skew toward whatever is doing well", which supports position A. The source is placed only on side B.

**A8 — MEDIUM. L452–454: absence overstated.** The text says "No source read shows this in either direction" about record-conditional opponent mix. The same repository reports a schedule correction that was "a null result" ("Swiss pairs everyone into much the same field") and an adjustment for the cut's opponent mix that "changes little (r = 0.97)". Both are self-reported evidence in one direction. This is also inconsistent with the parent's own contradiction 3 and cross-facet 4.

**A9 — LOW–MEDIUM. L544–546: qualifier dropped, and the text contradicts itself.** "an interval carried through the statistic … a step one card-game analysis left undone [mac1-strat-pokemon-nash-lean]{1310}" omits that the paper ran a separate 10,000-iteration resampling at the level of the equilibrium, with 95% sensitivity ranges (Table II). The parent itself reports that resampling at L151–155 and L320–323.

**A10 — LOW–MEDIUM. L493–494: bound described wrongly.** "worst-case bounds on an unmodelled share" misdescribes the attestation. What it records is the win rate the most-played deck would need against unmodelled archetypes ("at least 57.6%"). It is not a bound on the share.

**A11 — LOW–MEDIUM. L518–519: composed claim cited as source-attested.** "Those rules define different targets, not better estimates of the same one" is cited to [mac1-choice-rockafellar-cvar-text]{1210}, whose attestation states nothing of the kind.

**A12 — LOW–MEDIUM. L464–466: source stretched to a different object.** "The count is … not a validated forecast" is cited to [mac1-field-abousamra-variant-forecast]{1100}. That source's baseline is a seven-day raw-frequency average in virus data, not a recency-weighted count of published lists. This is a composed claim with no marker.

**A13 — LOW. Smaller citation gaps.**
- L251–252: "Delay and selection mechanisms were not stable" is cited to hohle and sangari, which cover delays only.
- L198: AKM "simulations calibrated to two data sets". The attestation shows one calibrated simulation; the neighbourhood application appears only as an introductory mention.
- L218: KZ18 "one semi-synthetic case". The attestation describes an observational study scored on a randomised trial, and the word "semi-synthetic" appears only in the brief.
- L333: "weak predictor". [mac1-field-metsamaa-dota-pickrate]{1115} reports correlation and elasticity and explicitly no out-of-sample forecast.

## (b) Claim shapes the lint missed: unmarked composed statements

**B1 — MEDIUM. L496–499: the averaging passage.** "For an objective linear in the uncertain parameter the Bayes rule uses the posterior expectation, so averaged-risk and posterior-mean rules coincide" is composed but carries no marker (see A2). The same statement appears unmarked as key finding 3 (L23). There is also a gap it does not mention: CMS averages over a *bootstrap* distribution. For a linear risk, that average equals the plug-in at the *raw* estimate, not at the posterior mean.

**B2 — MEDIUM. L503–508: the `{inferred}` block overreaches.** It says "two checks decide the question". The choice brief (L39) names a third case, "a product of uncertain weights and uncertain win rates that are dependent". The parent's own disconfirming analysis (L383–385) carries that case too, and Decision relevance drops it. The incumbent's expected-performance leader is exactly such a share × win-rate product.

**B3 — MEDIUM. Cross-facet 7 (L143–148) has no marker.** "so one contradicted call is not by itself evidence of a bad process; the diagnostic is the average over many calls or a paired replication" is composed from Proposition 1 and the Mudd paper.

**B4 — LOW. Other unmarked compositions.**
- Item 6's heading "thin for this setting" (L135).
- Item 8's "It shows sensitivity to cell sampling error given the table" (L154). This wording comes from the decision-level-validation brief's framing.
- L274–276: "two readings the sources cannot separate".
- L139–141: "the one source where 'keep the baseline' is a formal output". KZ18 also optimises regret against a baseline.

For the record, items 2 (the closing `{inferred}`), 3 (`extends`), 4, 5 and 9 are marked. Item 3's numbers are sound but the metric (sum of positive share changes) is not named in the parent.

## (c) Smoothed contradictions and dropped caveats

**C1 — MEDIUM. A disconfirming result is omitted throughout.** The repository reports that a replicator response rule beat a do-nothing baseline by 20 log-likelihood over 17,123 held-out players ("the signal is real"). The encounter brief carries this at L47 and in its contradiction "Do past results drive choice?". The parent never mentions it: not in cross-facet 2, the field-shift scenario (L263–265), contradiction 2 (L289–294), contradiction 10 (L329–335) or the disconfirming bullet at L401–403. The parent cites the repository only for momentum "collapsing to inertia". That makes the evidence against a responsive field look one-sided, and contradiction 10 loses the specialist's second relationship (`qualifies`).

**C2 — MEDIUM. Specialist contradictions dropped without note.**
- Carhart survivorship correction `qualifies` (observation brief).
- Data-driven sets against minimax regret `incommensurable` (observation brief). This bears directly on cross-facet 5, which lists the set-based criteria side by side as if commensurable.
- Brown against DeMiguel `incommensurable` (choice brief).
- Battle-royale metrics against Vigna `qualifies` (decision-level-validation brief).
- PBO against DSR `tension` over how many trials to run (hygiene brief). This bears on the parent's L605–606 condition and on V5.
- Within contradiction 13, the note that earlier ICM studies disagree with each other was also dropped.

**C3 — LOW. Further qualifiers stripped.**
- Contradiction 1 omits that the benchmark's freedom from bias is Kvarven's own premise.
- Cross-facet 2 and contradiction 9 omit the observation brief's caveat that Höhle's "naive" comparator was a Bayesian model without truncation adjustment, not a raw count.
- Contradiction 7 and L397–399 omit Walsh's statement that the return gap "disappeared in the second half of the season".

## (d) Relevance weighting

- Hall is dropped in favour of CMS for the posterior-expectation point (A2).
- The replicator result is not cited (C1).

I found no other cases of a weaker source cited where a more relevant attestation was available.

## (e) Quote-context walk

Covered under A6, A9 and C3: the 48.0% heterogeneity condition, AKM's bias reduction, the Ramos resampling, and Walsh's second half. Contradiction 13's "inadequate" also loses the equal-skill (fair-coin) assumption of the gambler's-ruin model (LOW).

## (f) Analytical-tier inheritance

There are no lens citations. Several specialist errors were inherited as if they were attested: A1, A2, A3, A5, and "semi-synthetic" in A13.

Substrate test:
- **Authoring history in the body (LOW).** Inferred markers name authors instead of the basis of the composition: "computed by the encounter specialist" (L107), "An illustration by the observation specialist" (L131), and "by the hygiene specialist" (L585 and L612; the last two do not say what was aggregated). L737–738 refers to "the domain map", and L765–766 says joins were made "by the lead".
- **Project framing (LOW/info).** The "Incumbent approach considered" lines (L414, L473–474, L553–554) describe the deployment's own methods. They are worded generically and fall within the commission's Decision-relevance ask, so this is acceptable.

## (g) Line-reference walk

Section-level anchors I checked (CMS §4/Corollary 1, Smith–Winkler Proposition 1 and 2, Tuyls §6.1.2, Croushore §V–VI, Coroneo Table 1) all exist and support the claims attached to them.

## (h) Thin attestations

- **Kwakkel (LOW).** [mac1-obs-kwakkel-scenario-discovery]{1017} was read at abstract and introduction only, yet it supports "Demonstrated by proposers" at L183. The case studies were not read.
- **Evidence-level consistency (LOW).**
- The nowcast is "partly independent" in the table (L182) but "Demonstrated" in Decision relevance (L425).
- L225's "proofs and synthetic experiments" for Dwork and Blum misses Blum's test on real Kaggle submissions.
- L569 lists Roelofs as "independently measured". Hardt is a co-author of Roelofs and also of both reuse mechanisms (Dwork and Blum).
- I found no case where an evidence level is overstated as independently measured when the evaluators were the proposers. Wolffram is honestly labelled "partly independent", and Mudd as "by method authors".

## Registration and acquisitions

**R1 — MEDIUM. Acquisition candidates not grounded in an attestation.** In `acquisitions.md`, several enriching candidates are said to be named by a fetched source, but the named attestation does not record them:
- Claxton, Eckermann and Willan, and McKenna and Claxton (hall-enpvsi)
- Hubáček et al. 2019 (walsh)
- Constantinou and Fenton 2012 (trps)
- Yilmaz et al. (vigna)
- Waudby-Smith and Ramdas 2021, and Lazarus et al. 2018 (henzi-ziegel)
- Croushore and Stark 1999b (croushore)

The blocking candidate Wunderlich and Memmert is named by no attestation at all. The "Blocking" heading is also at odds with AQ.4, since the file itself admits no escalation was tried.

**R2 — LOW–MEDIUM. Dates do not line up.** Every `mac1-*` attestation and its `references.md` entry carries `fetched: 2026-12-20`, and `dispatch.md` and `decomposition-rationale.md` record events on 2026-12-20. The parent says `updated: 2026-12-19`, and today's date on this machine is 2026-12-19. The fetch dates are later than the synthesis and than the current date, so this metadata cannot have been read off the sources.

**Info.** `mac1-choice-feldman-reuse` and `mac1-hyg-feldman-multiclass` are the same paper (arXiv 1905.10360). Only the second is cited in the parent, so evidence is not double-counted, but the "one source under several handles" note (L61–66) could list it.

## Verdict: **NEEDS-REVISION**

Must fix:
- A1–A3: two quotations missing from their attestations, and one wrong attribution.
- A4–A8: unsupported or mis-scoped claims, including the overstated absence at L452–454.
- B1–B3: unmarked composed statements in the averaging passage and cross-facet 7; Decision relevance drops the product case.
- C1–C2: the omitted replicator result and five dropped specialist contradictions.
- R1: ungrounded acquisition candidates.

The LOW items can be fixed in the same pass.
