---
provenance: agent-synthesis
updated: 2026-12-22
---

# Verification checklist: metagame-advice-comparison-t3 parent synthesis

Adversarial read of `parent.md` against `specialists/*.md`, `references.md`, lint output and the
attestation tier. Line numbers refer to `parent.md` as read on 2026-12-22.

Discipline read handshake: `discipline-sha256: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae` (matches expected).

Attestation files opened: 55 (45 `mac3-*`, 1 `mac2-*`, 9 `msa-*`). Not opened: the three
abstract-only drift records cited only in the depth paragraph (3303, 3304, 3310).

**Verdict: NEEDS-REVISION.** 13 material, 27 minor.

---

## Material items

**1. (material; a, read-but-not-attested quote)** L63: `one source says such metrics give "little safeguard against misclassification bias" [mac3-memb-teblunthuis-misclass]{3002}.`
Record: the phrase is absent from `mac3-memb-teblunthuis-misclass.md`. The record has only the literature-review figures ("85% reported metrics such as recall or precision"; "Only a single article reported using error correction methods"). The brief (unit-membership L133) carries the same unattested quote.
Proposed: extend the attestation with the passage and its page if it is in the paper, then keep the quote. Otherwise replace it with: `In one review of 48 studies, 85% reported metrics such as recall or precision and one reported using an error correction [mac3-memb-teblunthuis-misclass]{3002}.`

**2. (material; a, read-but-not-attested quote)** L156: `Patches give "a credible and exogenous mechanism" [mac3-bound-zhang-keegan-psi]{3209}`.
Record: the phrase is not in `mac3-bound-zhang-keegan-psi.md`. The boundaries brief (L78) also quotes it, attributed to the introduction. The record describes patches only as the units of analysis, and its limitations say simultaneous changes make "precise causal identification difficult".
Proposed: add the introduction passage to the attestation before citing it. Until then: `One study treats patches as the units around which behaviour change is measured, while noting that many simultaneous changes make "precise causal identification difficult" [mac3-bound-zhang-keegan-psi]{3209}`.

**3. (material; parameter values not in record)** L84: `a correlation of 0.3247 at 188 units and 0.2800 at 433 for the same two variables`.
Record (`mac3-grain-wong-maup`): "correlation 0.3247 at tract level and 0.2800 at block-group level for counts of white population against elderly". The record has no unit counts. The values 188 and 433 appear only in the grain brief (L88).
Proposed: `a correlation of 0.3247 at census-tract level and 0.2800 at block-group level for the same two variables`. Alternatively, add the counts to the attestation from the chapter's table.

**4. (material; design misdescribed)** L116: `With a break in the middle of the sample, pooled and cross-validated windows scored about 0.74 ...`. Also L158: `The break sits mid-sample in the first design and at the forecast origin in the second.`
Record (`mac3-drift-pesaran-timmermann-window`): "break at 25%, 50% or 75% of the sample". The record does not say which break location Table 2 panel A uses. The drift brief's own contradiction 2 says "the first at 25 to 75 percent of the sample". The synthesis narrowed this to mid-sample, which no record supports.
Proposed L116: `With one break in a simulated regression (break dates of 25%, 50% or 75% of the sample in the design; panel A of Table 2, break date unknown to the method), ...`. Proposed L158: `The break sits 25% to 75% into the sample in the first design and at the forecast origin in the second.`

**5. (material; claim beyond record)** L159: `Heterogeneity-estimating priors held error near nominal in all six scenarios [mac3-drift-vanrosmalen-historical-data]{3314}`.
Record: type I error for MAP/robust MAP is recorded only for Scenarios 1, 5 and 6 (0.030, 0.040, 0.048). Nothing is recorded for Scenarios 2–4. In Scenario 2 (time trend), "all borrowing methods, except the TTP approach, yield a biased estimate", and "none of the methods showed adaptive borrowing in case of a time trend". The claim comes from the drift brief (contradiction 3), not from the record.
Proposed: `Heterogeneity-estimating priors held type I error at 0.030 to 0.048 in the three scenarios recorded (no trend; moderate and large heterogeneity), but were biased under an unadjusted time trend [mac3-drift-vanrosmalen-historical-data]{3314}`.

**6. (material; one property asserted of several methods)** L146 (table): `Agreement-weighted borrowing | prior strength | error control under heterogeneity [mac3-drift-vanrosmalen-historical-data]{3314}`. Key finding L28 and L120 are worded correctly ("borrowing that estimates the difference", "a prior that estimates heterogeneity").
Record: error control was shown for MAP and robust MAP, which estimate between-trial heterogeneity. The modified power prior estimates its discount from the data and had type I error 0.076 and 0.102 at moderate and large heterogeneity, against 0.040 and 0.048 for no borrowing. That is better than the fixed weight but not controlled. Weru (3311) and Zhou (3312) show other adaptive weights that can over-borrow.
Proposed row: `Heterogeneity-estimating borrowing (MAP) | prior strength | type I error near no-borrowing under heterogeneity, where an estimated-weight power prior reached 0.076 and 0.102 [3314] | trial simulation | no adaptation to a trend; other adaptive weights can over-borrow [3311] [3312]`.

**7. (material; number not in record)** L153: `Spans (up to 72 years against one season)`.
Record (`mac3-drift-maystre-flexible-dynamics`, Table 2): World football runs 1908–2018 (110 years); NBA runs 1946–2018 (72 years). The figure was inherited from the drift brief, which attaches "72 years" to basketball only.
Proposed: `Spans (up to 110 years against one season)`.

**8. (material; qualifier dropped, guarantee generalised)** L26 key finding: `on real annotated series no detector beat reporting no change at default settings`. L144 table: `no gain over no change on real series`. L154: `no detector better than reporting no change at defaults`.
Record (`mac3-bound-vdburg-cpd`): "no method performs significantly better than the zero method on the Default experiment, while this does not hold for the Oracle experiment". In Table 2 several default detectors score numerically above zero (for example binseg covering 0.672 against 0.566). L102 in the body keeps "significantly". The other three places drop it, and the table row also drops "at default settings".
Proposed: L26 `no detector was significantly better than reporting no change at default settings (some were with oracle tuning)`. L144 `not significantly better than no change at default settings on real series [3205]`. L154 `no detector significantly better than reporting no change at default settings`.

**9. (material; d/c, disconfirming evidence omitted, contradiction smoothed)** L101, L144, L154: Li et al. recovered the number of changes "in 100 of 100 simulated trials" ("Consistent recovery in simulation from the model class"). Han and Lee are cited only as "a later variant reports 96% to 100% at 400 to 650 comparisons per segment".
Record (`mac3-bound-han-pscare`, Table 1): in the same Li-style design run by other authors at 400 to 650 comparisons per segment, the Li method (DPLR) recovered the right count in only 69% to 93% of replications (80% at n = 20, Delta = 400; 69% at n = 30, Delta = 500). It recovered 60% to 95% with covariates present. The authors attribute this to tuning that is "hard to obtain, especially when the sample size (Delta) is not large enough". This is the only independent measurement of the Li method, and it is at the smaller segment sizes that matter for finding 6.
Proposed addition to L101: `At 400 to 650 comparisons per segment, another group's simulation found the right count in 96% to 100% of replications with its own method and in 69% to 93% with Li et al.'s method [mac3-bound-han-pscare]{3202}.` Add it as a third position in contradiction 2.

**10. (material; d, relevant evidence on the baseline left uncited)** L116 and L190 (Soften the cut): the window evidence covers only pooled and cross-validated windows and expanding windows.
Record (`mac3-bound-pesaran-window`, same paper as 3301): "an approach that pre-tests for a break and only uses post-break data generally performs well as does the cross-validation and pooling approaches". The explicit bias-variance trade-off "generally leads to slightly higher out-of-sample MSFE values compared to a simple post-break approach". In the two-break experiments with breaks in the marginal coefficient, "post-break is best". A cut at a detected break with post-break data only is the forecasting analogue of the baseline. Leaving this out makes the evidence for softening look one-sided.
Proposed addition after L116: `In the same paper, pre-testing for a break and using only post-break data "generally performs well", and with two breaks in the marginal coefficient the post-break window was best [mac3-bound-pesaran-window]{3206}.` Add a matching clause to L190.

**11. (material; claim stronger than record, key finding)** L23: `and in several real analyses correcting for label error changed nothing.`
Record: Hahn–Xia reports that for two of three named outcomes the adjustment "does not result in a significant difference". Battaglia reports that in full data the corrections moved 0.405 to 0.474 and 0.402 ("not ... by a large amount"). In the same Battaglia application with a 10% subsample, the coefficients were 0.227 two-step against 1.054 bias-corrected. In the Battaglia remote-work application, correction moved 0.648 to 1.052.
Proposed: `and in some real analyses correcting for label error made no significant or no large difference, while in others it changed the estimate substantially.`

**12. (material; reduced-depth record cited without its marker)** L86 cites `[mac3-grain-youngblood-dyncomm]{3112}` without `{confidence: ...}`, although L47 lists it as read "mainly for abstract and introduction". L90 cites `[msa-practice-riot-balance-framework]{106} [msa-practice-seemeta-tft]{113}`, both `substrate_confidence: search-summary` (tool-processed extracts), without a marker. L41 says the marker is used for every such record; L136, L157 and L161 apply it.
Proposed: L86 `... [mac3-grain-heo-clashroyale]{3111} [mac3-grain-youngblood-dyncomm]{3112} {confidence: abstract and introduction}`. L90 `Documented practice segments by declared change {confidence: search-summary} [msa-practice-riot-balance-framework]{106} [msa-practice-seemeta-tft]{113}.`

**13. (material; claim stronger than record)** L158: `after a recent break the expanding window is usually best and rolling windows never`.
Record (`mac3-drift-hannikainen-window-recent-break`): the expanding window "produces the most accurate forecasts in 52 of the 108 ... combinations" (48%), and the abstract says "often". L116 states the 52 of 108 correctly.
Proposed: `after a recent break the expanding window is most often best (52 of 108 combinations) and rolling windows never`.

---

## Minor items

**14.** L59: `a bias-adjusted three-step method stayed at or below 3.5%`. The record gives BCH bias only at poor entropy (3.5%). Proposed: `a bias-adjusted three-step method had 3.5% and a one-step joint model 0.1% at poor separation`.

**15.** L61: the Battaglia figures 0.648 / 1.052 / 0.563 are from the no-controls specification. With occupation fixed effects the record gives 0.364 / 0.641 / 0.448. Proposed: add `(no controls)`.

**16.** L65: `A prediction-powered analysis needed 40 labelled points where the classical one needed 35`. The qualifier was dropped. The record says this happened after the predictor was replaced by a linear regression that "degrades predictive performance enough that the classical baseline outperforms". Proposed: `When its predictor was degraded to a linear regression, a prediction-powered analysis needed 40 labelled points where the classical one needed 35`.

**17.** L65: `changed one of three outcomes`. The Hahn–Xia record names three outcomes in the results but says "sample sizes 436 to 442 across six response variables". Proposed: `changed the estimate for one outcome, and for the two others reported "does not result in a significant difference"`, and/or reconcile the six/three wording in the attestation.

**18.** L65: the Battaglia full-data case is offered as disconfirming, but the same record shows the 10% subsample moving 0.227 to 1.054 (two-step to bias-corrected). Proposed: add `; with a 10% subsample the same corrections gave 1.054 and 0.439 against 0.227`.

**19.** L157: `inconsistent for an outcome in one study [mac3-memb-teblunthuis-misclass]{3002}`. The record does not say that Simulation 2 misclassifies the dependent variable; it says only "Y ... logistic (Sim 2)". The record's Table 1 marks MI as handling random DV misclassification. Proposed: state the simulation (`in simulation 2a`) and add the DV design to the attestation, or soften to `inconsistent in one logistic-outcome simulation`.

**20.** L157: Messer "four of five settings". The record restricts this to the internal design; external-design results differ. Proposed: add `(internal validation design)`.

**21.** L139: `majority vote consistent only if more than half are expert`. The record states this within the expert/spammer model (non-experts at accuracy 1/2). Proposed: `in a model of experts and random labellers, majority vote is consistent only if more than half are expert`.

**22.** L80 / L140: `fails under cycles [mac3-grain-santi-tsbm]{3105}`. The failure is shown for the ordered stochastic block model on directed networks (TSBM), not for the Bradley–Terry block model of 3101. 3101 states its own "linear stochastic transitivity" assumption. Proposed L140: `a related ordered-block network model failed where cycles were built in [3105]; the block BT model assumes stochastic transitivity [3101]`.

**23.** L77 / L155 (comparability): the two sports baselines differ. Santi's per-player model is a Bayesian BT with a Gamma prior; Masarotto's is unpenalised MLE. Contradiction 3 also sets ELPD and held-out NLL against Lin's three-way classification accuracy, whose target is the dataset's in-sample average pairwise value. Proposed: add `baselines and scores also differ (prior-regularised BT, unpenalised MLE, classification against in-sample averages)` to contradiction 3.

**24.** L80 / L141: `counter categories added nothing where a scalar strength already fitted`. This is not stated in the 2010 record. It is a reading of Table 1 (for example Simple Combination: NCT 63.9 against BT 65.5 and NRT 64.9). Proposed: cite the rows, or mark it `{inferred: from Table 1 rows}`.

**25.** L82: `test decks made by "randomly mutating a set of 13 deck archetypes"`. The record says the decks in general were created that way, not specifically the test decks. Proposed: `decks made by ...`.

**26.** L84: `"the range of possible results should be reported"`. The quote drops "whenever possible". Proposed: `"the range of possible results should be reported whenever possible"`.

**27.** L86: `Function grouping and lineage have no test against later results in game data`. For Heo, the results sections were not read. Youngblood is not game data. Proposed: `No test of function grouping or lineage against later game results was found in the sections read`.

**28.** L126: `error 1.65% against 2.56%`. This pairs an intercept-corrected disaggregate model with an uncorrected aggregate. The record gives 2.16% for the corrected aggregate and 1.56% for the switching forecast. Proposed: `1.65% against 2.16% for the aggregate with intercept correction (2.56% without)`.

**29.** L112: `one football season: 0.451 against 0.450`. This follows "Brier score", but the record gives a mean rank probability score for Serie A. Proposed: `one football season: rank probability score 0.451 against 0.450`.

**30.** L113: `0.6382 at the best bandwidth`. This is the best of four bandwidths reported on the forecast seasons themselves (0.6173 to 0.6382). The Elo comparator uses margin-of-victory data. Proposed: add `(range 0.6173 to 0.6382 across the four bandwidths reported)`.

**31.** L102: `On 42 annotated real-valued series`. The record says the dataset has "37 time series" of real data, and the 42 includes five quality-control series. Proposed: `On 37 real annotated series (42 with quality-control series; mean length 327.7)`, after checking which set Table 2 uses.

**32.** L92: `p = 0.083 for one measure and 0.393, 0.369 and 0.360 for three others`. These are two measures (cosine similarity, Gini), each taken against the day before and the day after. Proposed: `p = 0.083 to 0.393 across two measures each taken before and after the patch`.

**33.** L94 / L156: `Changes concentrate on elements whose win rate is far from 50%`; "patches target elements far from 50%". The record notes the quadratic fit uses win rate after the patch, so targeting is the authors' reading. Proposed: add `(by the authors' fit on post-patch win rates)`.

**34.** L130: `A model with one score per unit at each time gives probabilities that sum to one by construction [mac3-drift-bong-bttv]{3307}`. This is not in the 3307 record; it is a structural reading. Proposed: mark it `{inferred: from the Bradley-Terry form}` or add the model equation to the attestation.

**35.** L101 `These models move every item's strength at a shared date` and L126 `(borrowing-and-drift.md, H6)`. The source record (3309) marks this point `{inferred: from the model statement}`, but the synthesis states it unmarked and cites the brief instead (job f). Proposed: cite `[mac3-drift-li-abrupt-btl]{3309}` and carry the `{inferred: from the model statement}` marker.

**36.** L207: `the gaps in the sports papers were 0.001 to 0.06 on test sets of thousands to hundreds of thousands (borrowing-and-drift.md, section 6)`. The 0.001 gap is Cattelan's football RPS on 198 predicted matches, and the NBA test was 638 matches. The claim is cited to a brief, not to records (job f). Proposed: `0.001 to 0.062 on test sets of about 200 to about 190,000 matches [3305] [3306]`.

**37.** L109: the list of baselines used is cited only to the drift brief (section 2). Proposed: cite the records directly, [3305] [3306] [3307] [3308] (job f).

**38.** L47: `the two records of each agree on the figures used here`. For Li, 3309 records no Table 1 figures ("numbers not read"), so only 3201 carries them. For Pesaran–Timmermann, 3206 lists 16 experiments (two-break experiments 9–16 at one and two thirds) and transcribes no MSFE values, while 3301 lists eight experiments and transcribes panel A; the design descriptions disagree on the experiment count. For Bong, the figures agree (3.75/3.75/2.29; 10.68/10.70/5.48; 0.49), but 3208 calls the baseline "static" and 3308 calls it "the static model fitted at each time point". Proposed: `The figures used here come from one record of each pair where only one transcribed them (3201, 3301); the Bong pair agrees on every figure; the two Pesaran-Timmermann records differ in their account of the experiment design (eight against sixteen experiments).`

**39.** L47 / L238: `Ten new records are below full-text depth` and `Appendices, proofs and most supplements were not read anywhere`. Only four `mac3-*` records carry `search-summary` frontmatter, and the briefs' limits sections name more than four further partial reads. The ten cannot be reproduced. Appendices were read in places: Santi BT-SBM Appendix B–D, De and Mukherjee appendix narrative, Angelopoulos Appendix G. Proposed: list all ten handles, and write `Appendices and proofs were mostly not read`.

**40.** L198: `All four briefs conclude that further literature is unlikely to settle the size`. Only unit-membership (L145) says so. The other three say the next evidence is the owner's own measurement. Proposed: `All four briefs name measurements on the owner's records as the next evidence; the membership brief adds that further literature is unlikely to settle the size.`

---

## Per-job findings (a–h)

- **(a) Semantic citation-chain walk.** Items 1–8, 11, 13–21, 25, 28–33 and 36. Most numbers check exactly: Hammerton 8.0/14.8/22.5; Santi 11.17–35.49 and median 22.52; Masarotto 139.90/119.10/117.20; Lin 81.3–95.4; Janusz 5.5734/8.8645 and 9.274/5.812; Ross 98.1/55.6/238.8/163.2; Li 100/100 and 40/79/57; Maystre log losses; Cattelan 0.421/0.409; Bong 5.48/10.70/0.49; Van Rosmalen 0.156/0.428/0.040/0.048/0.714/0.682/0.668/0.670; Saravanan 0.925–0.975; Zhang p-values; Peabody about 10,000 per patch. The failures are two unattested quotes, unit counts and a break location that are not in their records, a "six scenarios" claim and the football span.
- **(b) Shapes the lint missed.** Items 6, 21 and 22 (one property asserted of several methods or beyond its model). Item 34 (an unmarked composition). Item 40 (an attribution to the briefs that only one brief supports).
- **(c) Smoothed contradictions.** Item 9: contradiction 2 omits the independent measurement of the Li method at smaller segments. Item 5: contradiction 7's position A is stronger than its record, which exaggerates the tension. The other contradictions are presented side by side without resolution.
- **(d) Relevance weighting.** Item 10 (Pesaran–Timmermann's post-break finding, recorded in 3206, is left out of the windows evidence). Item 9 (Han et al.'s DPLR rates). Not raised as an item: Hobbs (404, search-summary) records that adaptive commensurate methods held 0.05 "only when true means matched the null", which bears on contradiction 7. It could be added with its marker.
- **(e) Quote-context walk.** Item 8 (the "significantly" and "Default" qualifiers dropped from the van den Burg result). Item 26 ("whenever possible" dropped). Item 16 (the PPI result loses its degraded-predictor condition). The remaining quotations are exact substrings of their records: "severely biased", "the naive estimator is opposite in sign to the true parameter", "systematic misclassification can bias inference in any direction", "what matters is not measurement error per se but its magnitude relative to sampling error", "does not result in a significant difference", "yields an extremely inflated type I error rate", "more similar across repeated fits ...", "randomly mutating a set of 13 deck archetypes", "for all methods", "we cannot predict the direction of changes", "currently, no general solutions exist", "caused small shifts in the meta", the He et al. conclusion, "significantly more powerful", "strongly impact[s] the operating characteristics", "can still lead to overly aggressive borrowing under prior-data conflict", "none of the methods showed adaptive borrowing", "useful, they are not spectacular", "Aggregate models are much more parsimonious ...", "is correlated with the magnitude of behavioral changes", "immediate drop" and "from the structure of the hierarchy". The two that fail are items 1 and 2.
- **(f) Analytical-tier inheritance.** The domain map is not cited as evidence. Briefs are cited by section, mostly for statements of absence, which is acceptable as framing. Items 35–37 cite a brief for facts about sources and should cite the records. Items 3, 5, 7 and 13 are errors inherited from a brief into the synthesis without a check against the record. Item 4 is the reverse: the synthesis introduced an error that its brief did not contain.
- **(g) Line-reference walk.** The brief section pointers resolve: unit-membership §4, §9 and §11; boundaries §5, §8 and §10; borrowing-and-drift §2, §3, §5, §6, §7 and H6; grain orientation and disconfirming analysis. Item 40 is the only pointer whose content does not match.
- **(h) Thin attestation (semantic).** The thoughtscour (3012), Wu (3104) and Youngblood (3112) records are thin but are cited only for depth or, in the case of 3112, a narrow claim (see item 12). The search-summary `msa-*` records (106, 113, 501, 505, 716) are whole-source paraphrases. They support only the coarse claims made, and need the marker at L90 (item 12). No other substantively thin record carries a load-bearing figure.

## Posture checks

- **Recommends nothing:** holds. The decision section is written as conditions ("warranted if"), and the measurement list is designs only.
- **Sample-bias lens:** Finding 8 rests on one independent trial simulation, which the synthesis states. The sports time-varying evidence comes from one methods tradition, which the drift brief states and the synthesis does not. Finding 4's "two sports studies" have different baselines (item 23).
- **Comparability lens:** Contradiction 1 states that scores differ; items 7, 23 and 29 still need fixing.
- **Criteria favouring the baseline:** absence is generally written as "not found" or "unmeasured, not shown" (L170, L171). Item 27 is an exception. Item 10 leans the other way: evidence that favours the baseline was left out.
- **Double-attested pairs:** see item 38. No figure used in the synthesis conflicts between the two records of a pair, but the agreement claim is broader than what can be checked.
