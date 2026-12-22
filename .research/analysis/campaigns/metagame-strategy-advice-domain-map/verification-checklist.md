---
provenance: agent-synthesis
updated: 2026-12-19
stage: adversarial-read
target: .research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md
discipline-sha256: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
---

# Verification checklist: adversarial read of `parent.md`

Read in full: `parent.md`, all five specialist briefs, `lint-parent.txt`, `decomposition-rationale.md`,
`dispatch.md`, `acquisitions.md`, the `references.md` entries that were needed, and all 85
`.research/attestation/msa-*.md` files. Every msa attestation has `substrate_confidence:
search-summary` or `snippet`. None was read as full text.

Severity: **High** means the parent states the opposite of, or materially more than, its source.
**Medium** means drift, a dropped caveat or contradiction, or an unmarked composed claim that a
downstream reader would take as source-attested. **Low** means precision, relevance or hygiene.

## Findings register

| # | Location in parent.md | Problem | Evidence | Sev. | Minimal correction |
|---|---|---|---|---|---|
| F1 | L205-206, Disconfirming, "Does shrinkage or borrowing always help? It did worse on homogeneous subsets [208]" | The source is inverted. In [208] a *newer* nonparametric EB procedure did worse than *familiar* methods on homogeneous subsets, and the unshrunk naive predictor did worst everywhere. On this source, shrinkage beat no shrinkage. | Attestation `msa-estimation-brown-batting`: "performs best on the full dataset but less well on more homogeneous subsets, where more familiar methods do better. The naive predictor (current average) performs worst in every situation." The sparse brief keeps the caveat ("though the naive current-average predictor was worst everywhere"). | High | "On homogeneous subsets a newer nonparametric EB procedure did worse than familiar methods, and the naive current-average predictor did worst in every setting [208]." |
| F2 | L188-191, Evidence by level, "Independently measured was found **only** for …" | This exclusivity claim drifts from the briefs. The temporal brief's IM column also lists drift detection (an independent critique, [406]), windowing (comparisons in cited work, [405], search-summary), paired forecast tests ("critiques exist", [415]) and forecasting tournaments ("comparability disputed", [418]). | `temporal-validity-validation.md` evidence table, rows A, B, K, M. | Medium | Drop "only" and add H3-as-drift-detection [406], H2 [405] `{confidence: search-summary}`, V4 [415] and V6 [418]. Alternatively, state the criterion that excludes them. |
| F3 | L195-196, together with key_finding 5 (L25) | The "no competitive-game application fetched" list is incomplete and inconsistent with KF5. Missing: **C3** (genomics only, [203]); **U8** (malware only, [504-506]); **U9** (biology only, [511]; KF5 names "species delimitation" but L196 omits it); **H3** (the series in [400][401][402] are not game data); **V1** and **V2** ([409][418][410][411] have no game data); **D9** (the only game source [301] uses assumed rates, not data). KF5's parenthetical reads as an exhaustive list and leaves out malware labelling, variant-growth nowcasting and change-point detection. | The attestations named. The choice brief rates D9 "argued, not demonstrated on data". | Medium | Recompute the list from the per-family sources and make KF5 say "including" or match the recomputed list. |
| F4 | key_finding 2 (L22) | (i) This is a composed generalisation across [204] and [401] with no `{inferred: convergence}` marker. (ii) "short data" is unsupported: [401] does not characterise its 37 series as short. (iii) It is selective. Counter-instances in the same corpus: the naive predictor was worst everywhere [208]; the pooled nowcast matched or beat single-country at every location [203]; the counter table gave large gains on dense data [213]; the richest B-DARMA led [209]. The sparse brief recorded the rich-versus-simple question as `{incommensurable: sparsity regime}`. (iv) Neutrality: in a map meant to seed a methodology review, "simple baselines were hard to beat" works as an implicit ranking. | `msa-estimation-elo-sparsity` ("in dense regimes Elo2k/Pairwise can win"); `msa-temporal-vandenburg-cpd`; `msa-estimation-brown-batting`; `msa-estimation-hier-variant-nowcast`; sparse brief §Contradictions. | Medium | "{inferred: convergence} In two comparisons a simpler method matched or beat richer ones: sequential ratings on sparse data [204], and a no-change baseline against detectors at default settings [401]. In others, pooled or shrunk estimators beat naive ones [203][208], and richer pair models gained on dense data [213]." |
| F5 | L112, family C6 "Endogenous field … [104]" | (i) Neither cited brief has this family. The sparse brief lists joint composition/strength feedback as *outside* the six jobs and says joint estimation "was not surfaced". (ii) No attested source uses an equilibrium as a *forecast* of the coming field: HSReplay compares equilibrium with actual usage to label decks over- or under-played. (iii) [104] does not record the population ("the mix describes the field") interpretation; [300] does. | `sparse-estimation.md` L118 and L137; `msa-choice-hsreplay-gametheory` ("a population interpretation is also offered"); `msa-practice-hsreplay-game-theory`. | Medium | Either remove C6 as a family (keep "endogenous" as a value of dimension H plus the cross-reference to D6-D8; count becomes 51), or keep it marked `{inferred: composed by synthesis; no fetched source uses equilibrium as a field forecast}` and re-point to [300]. |
| F6 | Families H4 and P4, C2 and P7, P8 and U7, D10 and D5 | **Family identity.** H4 (strength follows a transition process [403]) and P4 (Glicko: deviation rises with inactivity [210]) express the same principle in jobs 4 and 3. C2 and P7 are one principle (weight or stratify by player skill) applied to two jobs, and both are values of dimension G. That conflicts with the parent's own rule at L139 that per-unit versus global boundaries is "a dimension (K), not a family". P8 and U7 are the "none" values of dimensions E and A. D10 has no source of its own: its only citation [309] is D5's CVaR source, and its distinguishing content ("across events or a line-up") is the brief's extension. | `msa-estimation-glicko-wiki`; `msa-temporal-glickman-dynamic-pc`; choice brief F10 ("whether sources apply it to strategy choice is unknown"). | Medium | Add a one-line cross-job note per pair (as C6 does with "see D6 to D8"). Either apply the K rule consistently or state why P7, C2, P8 and U7 are families and not dimension values. Mark D10 `{extends}` or fold it into D5 as a variant. |
| F7 | Summary (L15), count of 52 | The arithmetic is correct (U9 + C7 + P9 + H5 + D13 + V9 = 52), but it counts job-by-family cells. Several principles recur across jobs (F5, F6, and C7/P9 both from [109]), so the number of distinct principles is lower. One coverage gap: dimension C's value "entity fixed at selection" (character or hero as the unit, [115]; in-domain brief job-1 row and dimension list) has no U-family. | `in-domain-practice.md` L15 and L26; parent L74. | Medium | Say "52 job-family entries; some principles recur across jobs (listed)". Either add U10, "unit fixed by the selection itself (no construction step)" [115], or state that job 1 is trivial there. |
| F8 | L93, family U1 "it is **the** reference the statistical families validate against [501][502]" | This overgeneralises from two studies. U5 [507] and U7 [514] do not validate against experts, and [513] deliberately *avoids* expert role categories. It also drops the units brief's contradiction `{contested: whether expert categories are a valid reference}` and its caveat that a rule-based taxonomy's own workflow is "unknown (not fetched)". | `unit-of-analysis.md` L37 and L94; `msa-units-dota-roles` ("deliberately avoiding pre-existing expert role categories"). | Medium | "Used as the validation reference in several statistical studies [501][502]; one role study avoids expert categories [513]. No source documenting a taxonomy's own workflow was fetched." Add the contradiction to the table. |
| F9 | L101 (U9), L154 (D9), L155 (D10), KF3 (L23), L180 | **Composed claims without markers.** U9's second clause is the brief's `{inferred: transfer by analogy}`. D9: [316] is "by analogy only" (`{extends}` in the brief), and the family is "argued, not demonstrated". D10: "Diversify across events or a line-up" is not in [309]. KF3 is the choice brief's organising lens, not a finding attested by any source. L180: "once others responded" is causal attribution; [109] records the before/after collapse and, separately, counter-picking. | `choice-under-uncertainty.md` L16, L59 and L62; `unit-of-analysis.md` L61; `msa-practice-magicgg-big-data`. | Medium | Restore `{inferred: transfer by analogy}` on U9, `{extends}` on D9's [316] and D10, and `{inferred: lens from choice brief}` on KF3. Write L180 as "{inferred: attribution} … once the field shifted". |
| F10 | L178, scenario "New unit appears. C3 borrows growth from other groups [203]" | Drift. In [203], pooling is across *regions* for the *same* variant. A unit new everywhere gets no borrowing. The sparse brief states it correctly ("a sparse region borrow growth advantage from others"). | `msa-estimation-hier-variant-nowcast` ("drawing each country's variant fitness from Normal(shared mean, sigma)"). | Medium | "C3 lets a unit's growth advantage in a sparse region or event series borrow from regions where the unit is observed [203]." |
| F11 | L179, "H3 may detect nothing on a short series [401]" (also "short" in KF2) | Not in the attestation. [401] reports that no detector beat a no-change baseline at default settings; the only mention of a "short" series concerns *annotator* agreement. | `msa-temporal-vandenburg-cpd`. | Medium | "At default settings, no detector beat a no-change baseline in one benchmark [401]." Remove "short" from KF2. |
| F12 | L209-210, "Its **one** deck-choice instance concedes … [104]" | Internally inconsistent: D6 (L151) cites a second deck-choice equilibrium instance, the Pokémon matrix [105], which reports resampling stability. The "one instance" claim comes from the choice brief, which did not see [105]. | `msa-practice-pokemon-nash-arxiv`; `choice-under-uncertainty.md` L10. | Medium | "One of two fetched deck-choice instances concedes … [104]; the other reports resampling stability, abstract only [105]." |
| F13 | L215-227, Contradictions | (i) Dropped brief contradictions: role clusters versus expert roles `{contested}` (units); Simpson partition, causal versus non-causal, still open [510]; minimax regret and the value of information (Savage, Parmigiani, Sadler) [308]; info-gap as maximin, one-sided [307]; rich versus simple models `{incommensurable: sparsity regime}` [204] versus [213]; calibration pays versus context-dependent scoring, *qualifies* [417] versus [418]; win rate as the core signal versus excluded at elite tier [101][112] versus [106][107]; neutral 50% fill versus no fill rule [112] versus [114]. (ii) The Windowing row drops the brief's "partly incommensurable: econometric regression forecasts vs stream classification". The Holdout row drops "they address different selection settings". | Each brief's §Contradictions; temporal brief L124 and L126. | Medium | Add the dropped rows, or state a selection criterion and list the omitted ones by pointer. Restore the two frame qualifiers in the relationship column. |
| F14 | L233, "**Advice changes the field it describes** [111][300]" | This is asserted as fact. [111] is a forum assertion, marked `{contested: forum assertion, no test}` in the in-domain brief. [300] does not claim that advice shifts the field. The temporal brief flags reflexivity as "not sourced here". | `msa-practice-blizzard-hsreplay-accuracy` ("Nobody in the thread tested …"); in-domain brief L68 and L108. | Medium | "Concern: published advice may change the field (forum assertion, untested [111]; equilibrium framed as a mix the field approximates [300])." |
| F15 | L235, "Selection into **who plays what** and which results are published [211][115]" | "Who plays what" has no attestation. [211] is about *who meets whom* (non-random pairing). [115] is about unrecorded disconnects. The temporal brief's "who picks a hero" source was a snippet "not attested at source level". | `msa-estimation-mnar-ranking`; `msa-practice-ewgf-about`; temporal brief L91 and L148. | Low-Med | "Non-random pairing and selectively missing results [211][115]; selection into strategy choice raised only from an unattested snippet." |
| F16 | key_finding 4 (L24); L49, L231 "independently" | This overstates independence. `decomposition-rationale.md` self-flags that all specialists ran on one model family with correlated retrieval priors. | `decomposition-rationale.md` L18-21. | Low-Med | "flagged by three or more specialists (all one model family, so not independent searches)". |
| F17 | L180, "equilibrium shares are **reported to shift** over time [104]" | The source states an expectation ("certain to change significantly over time"), not an observed shift. | `msa-practice-hsreplay-game-theory`. | Low | "the author expects equilibrium shares to change significantly over time [104]". |
| F18 | L148 (D3), L157 (D12), L171 (V8), L125 (P7), L200-201 | Dropped caveats. D3: "with tournament results given and fixed, this adaptive-sampling lever may be unavailable"; D3 also reappears at L237 as an outside-job concern from the same source. D12 and V8 import a developer-side framework that the in-domain brief says is "not for a competitor choosing a pick" and concerns "balance changes, not competitor advice". P7: [212] is "informal… only a community forum analysis". L201: "some dense sets were built by duplicating games". | `choice-under-uncertainty.md` L41; `in-domain-practice.md` L52, L90 and L127; `sparse-estimation.md` L73-75 and L103. | Low-Med | Add a short caveat clause to each row or line. Resolve D3's double placement by keeping the family and cross-referencing the concern. |
| F19 | L133 (H1, [408]); bibliography | Three sources carry duplicate handles: {104}={300} (HSReplay), {107}={408} (Riot update), {206}={302} (Zuparic). H1 cites [408], whose attestation records predicted-versus-actual checks but not segmentation by patch. The relevant support is [106] ("Framework operates patch to patch") and [113] ("Filtered to current set and patch"). | `references.md` lines 6/36, 9/61, 26/38; the attestations named. | Low | Re-point H1 to [106][113]. Note the handle aliases in `references.md` so that no count of supporting sources double-counts. |
| F20 | L56-61, "Field's own terms" | Quotation marks present terms as quoted, but several are absent from the cited attestations: "hero" and "deck type" ([101][115]); "meta share" and "presence" ([103][203]); "matchup spread" ([114]); "tier", "Nash mix" and "counter-pick" ([101][104]). "counter-picks" is in [109]; "tier" is in [113][108]; "presence" is in [106]. | Attestations named. | Low | Re-point to [109], [113], [106] and [513], or drop the quotation marks and say "in-domain brief vocabulary". |
| F21 | L110, C4 "Shares follow a **Dirichlet process**" | Technical misnomer. The source has Dirichlet-distributed compositions with a log-ratio VARMA mean, not a Dirichlet process. | `msa-estimation-bdarma`. | Low | "Each period's shares are Dirichlet-distributed with an autoregressive log-ratio mean [209]". |
| F22 | L96 (U4), L226 (Membership row) | Read but not attested. [501] records archetypes as distributions over cards and topics that "mix existing archetypes". It does not record per-deck mixed membership. [515] (each card fits several archetypes) is nearer. | `msa-units-pfr974-lda`; `msa-units-dena-lda`. | Low | Extend the attestation if the blog states per-deck mixtures. Otherwise mark `{extends}` and add [515]. |
| F23 | L18-19, L40-41 ("Almost every / Nearly every"); L249 ("not readable") | Understated and overstated respectively. *Every* msa attestation is search-summary or snippet depth. `acquisitions.md` states that escalation beyond the first fetch tool was not attempted, so "not readable" is inadequate-attempt blocking, not unavailability. | `acquisitions.md` L23-24; attestation frontmatter. | Low | "Every source was read at search-summary or snippet depth" and "full texts were not obtained with the first fetch tool; escalation not attempted". |
| F24 | KF3 (L23), "not in how they compute it" | The map itself contradicts this. D4 and D5 answer the same question and differ in computation (set versus distributional ambiguity), as do D6, D7 and D8. The list also drops the brief's sixth question (the human decides), and D12 and D13 fit none of the five questions. | `choice-under-uncertainty.md` L16. | Low | Write "differ first in which question they answer (…)" and delete "not in how they compute it". Add "what should the person decide given trade-offs". |
| F25 | U7, U9, C5, V7 rows; L100 (U8) | Four families rest *solely* on search-result text (snippet): [514], [511], [214][215], [412]. The sparse and temporal briefs carried inline `{confidence: snippet}`; the parent drops it. U8's "open label set" is in [504], not [506][505]. | Attestation frontmatter; `sparse-estimation.md` L69; `msa-units-motif`. | Low | Add `{confidence: snippet}` to those four rows and add [504] to U8. |
| F26 | L237-240, "Raised by one specialist" | Outside-job categories from the briefs were dropped: information-sharing and secrecy [109]; developer versus competitor as decision-maker; measurement or definition drift of outcome data; unit by player intent versus observed list; label provenance; data-provenance classification. | `in-domain-practice.md` L125-128; `unit-of-analysis.md` L112; `temporal-validity-validation.md` L149; `sparse-estimation.md` L138. | Low | Add them to the list (no new claims needed). |
| F27 | L135, H3 | This silently merges temporal brief families A (drift detection *and adaptation*, including keep/forget) and C (change-point). Adaptation by forgetting has no explicit boundary and sits nearer H2. | `temporal-validity-validation.md` L53 and L57. | Low | Add a note: "H3 merges the brief's A and C under the same-family rule; drift *adaptation* by forgetting is a variant of H2." |

## Per-job findings (role-brief jobs a-h)

**(a) Semantic citation-chain walk.** I sampled 60 citation sites across all six jobs, including
every family row and every scenario, disconfirming and contradiction line. Supported as stated:
U2, U3, U5, U7, C1, C2, C5 (snippet), C7, P1-P6, P8, P9, H3, H4, H5, D1, D2, D4-D8, D11, D13, V1-V9,
L176, L181, L206 ([404]), L208, L211, L221 and L234. Not supported as stated: F1 (High), F10, F11,
F12, F14, F15, F17 and F20. Partially supported: F8 (U1), F5 (C6), F22 (U4), F19 (H1), and P7 ([106]'s
audience split serves balance flagging per audience; it is not a separation of pilot skill from
strategy strength).

**(b) Claim shapes the lint missed.** The exclusivity claim at L188 (F2). The composed
generalisation in KF2 (F4). The composed families and clauses without markers (F9). An absence
stated as a count-like fact at L209 (F12).

**(c) Coherence and smoothed contradictions.** F13 (eight brief contradictions dropped and two frame
qualifiers removed). F8 (the expert-reference contradiction smoothed into a "the reference" claim).
F4 (the sparsity-regime incommensurability turned into a one-directional key finding).

**(d) Noise domination and relevance weighting.** F19: [408] is cited for H1 where [106] and [113] are
the relevant attestations. F25: [504] is the relevant source for U8's "open label set". F20: in the
field-terms table, [109], [113] and [106] carry the terms, not the cited handles.

**(e) Quote-context walk.** The parent contains few verbatim quotes. The quoted field terms
(F20) are the only quote-shaped content, and the issue there is attribution, not stripped
qualifiers. F17 is a qualifier strip in paraphrase ("certain to change" became "reported to
shift"). F14 strips a `{contested}` marker.

**(f) Analytical-tier inheritance.** The lint shows 156 citations resolved to attestations and none
intra-program-resolved. No brief is cited as a source. Inherited lens framings presented as findings:
KF3 (the choice brief's organising lens), U1 ("the reference") and U9's analogy clause (F8, F9, F24).
The `{inferred: aggregate}` marker on the dimensions table and `{inferred: convergence}` at L231
are correctly applied.

**(g) Line-reference walk.** The parent cites no line or section ranges. There was nothing to check.

**(h) Thin-attestation check (semantic).** All 85 attestations are search-summary or snippet depth,
and many are a single paragraph. Substantively thin as sole support: [514] (U7), [511] (U9),
[214][215] (C5), [412] (V7) (F25). [408] largely duplicates [107] and does not carry H1's specific
(F19). [409] and [413] are snippet-only co-supports for V1 and V3. None of these is mechanically
broken; the risk is that the family rows read at uniform confidence.

## Engagement-focus summary

- **Source support (≥25 sampled):** 60 sites were sampled. One inversion (F1). Seven claims not in
  the attestation or exceeding it (F10, F11, F12, F14, F15, F17, F20). Four partial (F5, F8, F19, F22).
  Depth markers were dropped where the briefs carried them (F25).
- **Cross-synthesis drift:** F1, F2, F5, F8, F10, F12, F13, F14, F18, F26 and F27.
- **Neutrality:** No explicit ranking or recommendation. Two neutrality risks: KF2's "simple
  baselines were hard to beat" (F4) and the exclusivity "only" at L188 (F2). The lint
  comparative-superlative flags at L46, L94 and L148 are false positives (scope statement and
  descriptive "most probable" / "best option"). The version-number flags at L164-172 and L196 are
  false positives (family IDs).
- **Family identity and job assignment:** F5 (C6 composed), F6 (H4≈P4, C2≈P7, "none" values as
  families, D10 on D5's source), F7 (no family for a unit fixed at selection), F18 (D3 placed both
  inside and outside the jobs; D12 and V8 developer-side), F27 (A+C merge).
- **Key findings:** KF1 is supported and correctly hedged. KF2 needs a marker, loses "short" and
  needs its counter-evidence (F4, F11). KF3 is a lens that overclaims (F9, F24). KF4 overstates
  independence, and one of its three concerns is unsourced as phrased (F14, F15, F16). KF5's list is
  incomplete and inconsistent with L195-196 (F3).
- **Count of 52:** The arithmetic is correct. It counts job-family cells, not distinct principles
  (F6, F7).
- **Composed claims without markers:** F4, F9 and F10. F14 drops a contested marker.

## Verdict

**NEEDS-REVISION**

The High inversion (F1) and the Medium findings F2-F14 must be fixed before `evaluate`. F15-F27 are
Low or Low-Medium and can be fixed in the same pass. None of them requires new acquisition:
each correction re-points a citation, restores a brief's caveat or marker, or narrows the prose
to what the attestation records. F22 is the exception, where the attestation would be extended if
the source supports it.

---

## Re-check 1 (2026-12-19)

This re-check is against the corrected `parent.md` (343 lines, with a `## Revisions` section) and the
refreshed `lint-parent.txt`. The lint reports 182 resolved citations, 0 broken and 0 thin. Its 16
pattern flags are false positives: family IDs read as version numbers, descriptive "most probable"
and "best options", the quoted source phrase "among the worst" at L205, and "decimal-with-attribution"
at L178. Same discipline bundle, same hash.

### Status of F1-F27

| # | Status | Where now | Remaining fix |
|---|---|---|---|
| F1 | Resolved | L236-238 | One residual wording point; see R5. |
| F2 | Resolved | L214-220 ("only" removed; [406], [415] and [418] added; independence defined) | none |
| F3 | Partially resolved | KF3 (L23); L221-223; Game-data column | The list is recomputed, but H2 is wrongly marked "no"; see R1. |
| F4 | Resolved | KF2 (L22) is now non-directional; the rich-versus-simple contradiction is restored (L261) | none |
| F5 | Resolved | C6 retired with a note (L137-139); "strategic response anticipated" is now a value of dimension H | none |
| F6 | Resolved | Frame L56-59 names the recurring principles; D10 marked `extends` | Residual scope conflict for D10; see R3. |
| F7 | Resolved | Count stated as 51 job-by-family entries (L15, L56); unit fixed by selection handled at L111-112 | none |
| F8 | Resolved | U1 (L116) and contradiction row L272 | none |
| F9 | Resolved | U9, D9 and D10 marked `extends`; KF3 lens removed; L205 has no causal claim | none |
| F10 | Resolved | L201 | none |
| F11 | Resolved | L202; "short" removed | none |
| F12 | Resolved | L246-249 | none |
| F13 | Resolved | L258-274: all eight dropped contradictions restored, and the windowing and holdout qualifiers restored | none |
| F14 | Resolved | L281-284, `{contested}` restored | none |
| F15 | Resolved | Moved to dimension G and to L295-296 as unattested | none |
| F16 | Resolved | L53-55 and L278-279 | none |
| F17 | Resolved | L205 | none |
| F18 | Resolved | D3 (L171), D12 (L180), V8 (L194), P7 (L151), L234 | none |
| F19 | Resolved | H1 now cites [106][113]; duplicate handles noted at L225-226 | Optional: mirror the alias note in `references.md`. |
| F20 | Resolved | L65-72; terms now carry attesting handles | none |
| F21 | Resolved | C4 (L133) | none |
| F22 | Resolved | U4 (L119): `extends` plus [515] | none |
| F23 | Resolved | L18-19, L40-44, L308 | none |
| F24 | Resolved | KF removed | none |
| F25 | Resolved | U7, U9, C5 and V7 carry `{confidence: snippet}`; U8 cites [504] | none |
| F26 | Resolved | L288-296 | none |
| F27 | Resolved | H2 (L160) and H3 (L161) | none |

### New-content check

**Family-table columns.** I checked all 51 rows' Values, Evidence and Game data cells against the
briefs' evidence tables and the attestations, well above the 15-row minimum. 45 rows are consistent.
The exceptions are R1-R4, R7 and R8 below.

**Dimension table (L79-98).** The values now cut across families, and R and G are useful additions.
See R8 for a labelling point on L.

**Count statements.** "51 entries" is correct: 9 + 6 + 9 + 5 + 13 + 9 = 51 after retiring C6.
"22 with a game-data application" matches the "yes" cells, but one cell is wrong (R1), so the true
figure is 23.

**Retired C6 note (L137-139).** Accurate. "No fetched source" is properly an absence in the sources
read.

**Disconfirming analysis (L228-252).** It is now two-directional and faithful to the attestations,
except for R5.

**Contradictions (L254-274).** Faithful. Relationship types are appropriate. Single-source rows are
labelled as such.

**Key findings.** KF1, KF2 and KF5 are supported and hedged. KF3 has two problems (R1 and R6). KF4
has one (R7).

### New findings

| # | Location | Problem | Evidence | Sev. | Minimal correction |
|---|---|---|---|---|---|
| R1 | H2 row (L160), Game data "no"; L221-223; KF3 (L23) | A fetched game-data instance of H2 exists. Smogon's old usage system combined three months with weights 5/6, 1/8 and 1/24, which is a weighted, decaying window over competitive-game strategy (team-usage) data. That makes the count 23, not 22. | `msa-practice-smogon-weighted-stats`: "Old system: count Pokemon on OU teams, combine three months with weights 5/6, 1/8, 1/24". The in-domain brief's F5 records the same. | Medium | Set H2 Game data to "yes [msa-practice-smogon-weighted-stats]{103}" and add H2 to the L221-222 list. Change "Twenty-two" and "22" to 23 at L221 and in KF3. |
| R2 | P6 row (L150), Evidence "demonstrated once" | This rests on the sparse brief's "one empirical application (not attested here)". The attestation records theory, an example and power limits, but no empirical application. | `sparse-estimation.md` L95; `msa-estimation-mnar-ranking`. | Low-Med | "documented; one empirical application reported but not attested". |
| R3 | D10 row (L178) against Frame "Scope" (L48) | The scope rule admits "families a specialist found described in at least one fetched source". D10 "has no source of its own", so it fails the parent's own inclusion rule. | parent L48 and L178. | Low-Med | Either amend the scope sentence ("…or carried by `extends` from a fetched source in another field, marked as such") or fold D10 into D5 as a variant. If folded, the count becomes 50. |
| R4 | U7 row (L122), Evidence "advocated" | The units brief rates U7 "demonstrated: challenge entries". The Game data "yes" is also bot play: AAIA'18 decks were "played by AI bots". | `unit-of-analysis.md` evidence table, F7 row; `msa-units-aaia18-hearthstone`. | Low | Evidence: "demonstrated (challenge entries)". Game data: "yes (AI-bot games)". |
| R5 | L237, "did worse than familiar **shrinkage** methods" | Over-specified. The attestation says "more familiar methods" and does not say they are shrinkage methods. | `msa-estimation-brown-batting`. | Low | "did worse than more familiar methods on homogeneous subsets". |
| R6 | KF3 (L23), "the rest come from sport, chess, surveys, genomics, finance, clinical trials, software security, biology and laboratory games" | The enumeration is incomplete. It omits econometrics and ML streams (H2, H3), AI-agent benchmarks (D7), public planning (D11), a rental market (C4), geopolitical forecasting and meta-science (V1, V3, V6), decision theory (D2-D5), and argument without data (D9). | The Game-data column itself. | Low | "the rest come from other fields (as marked in each row) or are argued without data". |
| R7 | KF4 (L24); L301 | "No fetched family addresses truncated publication" is the synthesizer's composition. No brief uses the term or separates selection on the outcome from covariate selection, and C5 does address self-selected samples. The key finding carries no marker. | Sparse brief L117 and L138; in-domain brief L128. | Low-Med | Add `{inferred: absence in sources read}` and qualify: "C5 reweights self-selected samples on covariates; no fetched family addresses publication that depends on the result itself." |
| R8 | D6 and D7 Values (L174-175); dimension L label (L92) | "L stability against deviation" is assigned to D7 (α-Rank, long-run support under dynamics), but it is D6's defining property ("the mix no one gains by leaving"). Dimension L is called "risk attitude", yet two of its values (stability, rank attainment) are not risk attitudes. | `msa-choice-wellman-egta-survey` (regret = gain from unilateral deviation); `msa-choice-omidshafiei-alpharank`. | Low | Give D6 "L stability against deviation" and D7 "L long-run support". Rename L to "Objective". |
| R9 | L204, "V4's tests have limited power in finite samples [415]" | This is a cite-through: the power statement is McCracken's, attributed by search summary in [415] and not read. | `msa-temporal-zhu-timmermann`: "McCracken power statement is search-summary attributed". | Low-Med | "[415] attributes to McCracken that finite-sample power is limited unless the out-of-sample period is large `{confidence: search-summary}`". |
| R10 | H4 (L162) "no (American football, chess)" against P4 (L148) "not established in sources read" | Player-level chess and sport data is treated inconsistently. Both rows rest on player or team ratings, not strategy data. | Rows themselves; `msa-estimation-elo-sparsity` (datasets include Hearthstone, level unstated). | Low | Use the same wording for both, for example "no (player or team ratings: chess, sport)", and keep P4's Hearthstone caveat. |

### Verdict for the current text

**NEEDS-REVISION**

F1-F27 are resolved, apart from F3, which R1 leaves partly open. R1 makes a key-finding count
wrong (22 should be 23), so it must be fixed. R2, R3, R7 and R9 are Low-Med marker and scope
corrections. R4, R5, R6, R8 and R10 are Low. All are text-level edits; none needs a new
acquisition. Once R1 is applied and the Low-Med items are corrected, a spot-check of those rows is
enough; a full re-read is not needed.

---

## Re-check 2 (2026-12-19)

This spot-check covers correction 2 to `parent.md` (see its `## Revisions` entry). The refreshed
lint reports 183 citations, 0 broken and 0 thin. All 17 pattern flags are false positives: family
IDs read as version numbers, and descriptive or quoted phrases. I checked only the rows and lines
affected by R1-R10 and by the evaluator's residual items.

### Status of R1-R10

| # | Status | Evidence in current text |
|---|---|---|
| R1 | Resolved | H2 Game data is now "yes". The new sentence cites [103]. H2 appears in the Evidence-by-level list, which reads "Twenty-three". KF3 says 23. I recounted the "yes" cells: U1-U7 (7), C1, C2 and C7 (3), P1, P5, P7, P8 and P9 (5), H1 and H2 (2), D1, D6, D12 and D13 (4), V8 and V9 (2). The total is 23. |
| R2 | Resolved | P6 Evidence: "documented; one application reported but not attested". |
| R3 | Resolved | The Scope sentence now admits "entries carried from another field's source and marked `extends`". D10 is marked `extends`. |
| R4 | Resolved | U7 Evidence: "demonstrated (challenge entries on AI-bot play)". |
| R5 | Resolved | The batting sentence now reads "did worse than more familiar methods". |
| R6 | Resolved | KF3 now reads "the rest come from other fields as marked in each row, or are argued without data". It adds "applies … not that it works there". |
| R7 | Resolved | KF4 now separates covariate reweighting (C5) from publication that depends on the result. The absence is hedged as "in the sources read". |
| R8 | Resolved | Dimension L is renamed "Objective" and has a new value, "long-run support". D6 carries "L stability". D7 carries "L long-run support". |
| R9 | Resolved | The scenario now reads "one paper attributes to McCracken … [415] {confidence: search-summary}". |
| R10 | Resolved | P4 and H4 both read "not established in sources read" with their field noted. |

### Checks of new wording

- **H2 sentence against [103].** "An older usage system weighted three months of usage with
  declining weights." The attestation records "combine three months with weights 5/6, 1/8, 1/24".
  It does not record which month gets which weight, so "declining" adds an ordering the attestation
  does not state. This is Low (S1).
- **The 23 count and KF3.** Consistent with the table, and correctly hedged.
- **KF4.** Supported as hedged. P6 covers non-random pairing (bounded as a set) and C5 covers
  covariate reweighting.
- **Evaluator items.** The evidence scale with "anecdotal" matches the in-domain brief's
  "anecdotes" for C7 and P9. Drift-aware learning is now an outside critique, not an
  independently-measured case. The competitor-side scenario carries a hedged absence ("No fetched
  account shows…"). The vocabulary section is marked `{inferred: aggregate}`. D3 is marked
  `{inferred: from the framework's sampling assumption}`, which the choice brief and attestation
  support. The note on duplicate handle 408 matches its source URL.
- **Contradiction labels.** "Which partition is right" is now labelled
  `{ambiguous: causal structure unknown}`. The SEP attestation describes a standing dispute between
  causal and non-causal analyses, which "the entry says is still open". That is a field-level
  dispute, so `{contested}` is the closer marker. This is Low (S2).
- **New unsupported claims.** None found in the edited lines.

### Remaining items (non-blocking)

| # | Location | Problem | Sev. | Minimal correction |
|---|---|---|---|---|
| S1 | H2 row | The attestation does not state that the weights decline. | Low | Write "unequal weights (5/6, 1/8, 1/24)", or extend the attestation if the source states the ordering. |
| S2 | Contradictions, "Which partition is right" | The marker misnames a standing dispute as an ambiguity. | Low | Use `{contested: causal versus non-causal analysis}`. |

### Verdict for the current text

**APPROVED**

F1-F27 and R1-R10 are resolved. S1 and S2 are Low wording points that can be fixed in the next
routine edit; they do not block `evaluate`.

---

## Refresh 1 read (2026-12-20)

**Scope.** The delta in the refreshed `parent.md` (434 lines; the prior verified text is kept as
`parent-v1.md`). That covers:
- the 35 new entries and their Values, Evidence and Game-data cells;
- dimensions S, T, U, W, X and Y, and the new values on C, E, L and M;
- the frontmatter: summary, key findings, `supersedes` and `refresh_verification`;
- the Frame and the depth paragraph;
- Evidence-by-level;
- five new scenarios and six new Contradictions rows;
- Open questions and the Revisions entry.

**Read in full:** the three refresh briefs (`gap-observation-field.md`, `gap-pilot-history-units.md`,
`gap-choice-validation.md`) and all 49 `msa-gapobs-*`, `msa-gappilot-*` and `msa-gapchoice-*`
attestations, including what each says was read. Lint: 257 citations, 0 broken, 0 thin. The 29
pattern flags are false positives: family IDs read as version numbers, plus grandfathered lines.

**Checked and correct:**
- **Counts.** 35 new entries: U 2, C 9, P 4, H 5, D 7, V 8. With the 51 earlier entries that makes 86.
  The new "yes" game-data cells are C15, P11 and P13, so 23 + 3 = 26. The list at L285-286 matches
  the table.
- **Citations.** I walked every new citation against its attestation. Most specifics are recorded,
  and the search-summary sources carry markers.
- **Key findings.** KF3, KF4 and KF5 are correctly hedged as absences in the sources read, and are
  supported by the briefs' "Applied to game data: not found" lines and by [607][608].
- **Neutrality.** No ranking, recommendation or composed superlative was introduced.

### Findings

| # | Location | Problem | Evidence | Sev. | Minimal correction |
|---|---|---|---|---|---|
| G1 | Contradictions (L341-346) | Four of the refresh briefs' contradictions were dropped. (1) Model-based adjustment against bounds-only, `{contested: how much untestable assumption is acceptable}` ([600][601] against [602]). This bears directly on C8, C9 and KF4. (2) Point estimate against sensitivity analysis, *tension* ([600] against [601]). (3) Constant against strength-dependent order effects, `{incommensurable}` ([702] against [701][703]). (4) Accuracy against log loss on completed matrices, `{incommensurable: different scoring rules}` ([711] against [710]). | `gap-observation-field.md` L121-122; `gap-pilot-history-units.md` L156-157. | Medium | Add the four rows with the briefs' relationship labels. |
| G2 | Scenario "An old environment returns" (L267): "H5 would discount it for disagreeing with the intervening period [404]" | Composed, unmarked, and against the attested mechanism. In [404], weight depends on agreement between the historical data and the *current* data, not an intervening period. A returned regime agrees with current data, so H5 would borrow from it. | `msa-temporal-hobbs-commensurate` ("precision tau measuring commensurability"; "commensurate methods shrink toward no-borrowing when data conflict"). | Medium | "H5 would borrow from the stored period in proportion to its agreement with current data [404] {inferred: application}." Alternatively, drop the H5 clause. |
| G3 | Scenario "A strong pilot inflates a strategy" (L266) | "Needs pilots observed on several strategies [703]" carries over a person/firm identification result to pilots and strategies. The brief marks this `{inferred: analogy}`; the parent drops the marker. | `gap-pilot-history-units.md` L33 and L145; `msa-gappilot-abowd-mixed-effects` (movers link firm effects). | Medium | Add `{inferred: analogy}`: "in the labour analogue, separation needs movers [703]". |
| G4 | Frame L73-74 ("Five refresh entries … partly found"); D20 (L231); V14 (L250) | **"Partly found" labelling is incomplete.** The brief's status for candidate (f) is "found in part", but D20 is not labelled. V14's candidate as posed (negative controls against leakage in predictive evaluation) was "not found"; the fetched use is confounding in observational studies, and the row has neither a "partly found" label nor `extends`. | `gap-choice-validation.md` summary table rows f and k, L98 and L153. | Medium | Label D20 "(partly found)". Either label V14 the same way or add "use for predictive validation is `extends`". Update the count in the Frame to six or seven. |
| G5 | H10 (L206) against H3; Frame L72 | **Family identity.** H10 differs from H3 only in dimension K (hierarchical scope); both infer the boundary from data. Under the parent's own same-family rule (L60-61: values describe families; differences in values are variants), H10 is a variant of H3, not a new family. The Frame lists "H3 and H10" as a recurring principle, but recurrence was defined *across jobs*, and both are in job 4. | parent L60-61 and L72; `msa-gappilot-fan-mackey-basic`. | Medium | Fold H10 into H3 as the hierarchical-scope variant (count becomes 85; game-data count unchanged), or state why joint inference is a different principle. |
| G6 | L291-292, duplicate-handle note | Two more handles alias earlier sources: **609** is the Zuparic paper (arXiv 2008.07663), already 206 and 302; **613** is the magic.gg big-data article, already 109. Not noting them undermines the note's own "must not be counted twice" rule. C15 cites 609 as a game application, and C16 cites 613. | Same `source_url` in `msa-gapobs-zuparic-hearthstone`, `msa-estimation-hearthstone-archetype` and `msa-choice-zuparic-entropy`; and in `msa-gapobs-magicgg-data` and `msa-practice-magicgg-big-data`. | Low-Med | Extend the note: "206, 302 and 609; 109 and 613". |
| G7 | D17 (L228) | **Wrong job.** Minimum-sample suppression is a reporting gate on cell estimates (job 3 output; dimension Q), not a rule for picking a strategy. The fetched instances are confidentiality and reliability display rules in official statistics. The brief groups it with the reject option only by "outward behaviour", and stresses that the two have different principles. | `gap-choice-validation.md` L58 and L67-73; `msa-gapchoice-oregon-small-numbers` ("will not address the reliability issue"). | Low-Med | Move D17 to job 3 as P14 (a reporting rule), or keep it in job 5 with the note "acts on what estimates are shown, upstream of the choice". |
| G8 | C13 (L166) | The job assignment is acceptable as a "partly found" entry, but the principle overstates the sources. Both papers simulate formats to measure *ranking accuracy* [607] or *gambit gains* [608]; neither reads off a distribution of who meets whom. | `msa-gapobs-szikla-swiss`; `msa-gapobs-cseh-gambit`. | Low | "Simulate a format's pairing rule on assumed strengths to study what it produces (ranking accuracy, gambit gains); in Swiss pairing a weaker record generally leads to weaker opponents [608]." |
| G9 | C15 (L168) | "Adoption responds to what others chose **and how it performed** [611]" over-attributes. The Bass attestation records imitation of others' decisions only. Performance-responsiveness comes from [609]. | `msa-gapobs-langrene-bass`. | Low-Med | "Adoption responds to what others chose [611]; in one card game, choice was modelled on the previous period's frequencies and win rates [609]…" |
| G10 | C8 (L161) and scenario L263, "proponents" | McShane et al. evaluate selection methods proposed by others (Hedges and others), so they are reviewers, not proponents. Calling them proponents also conflicts with counting [600] as *independent* measurement at L281. | `msa-gapobs-mcshane2016`. | Low-Med | Replace "proponents of one review" and "its proponents" with "the authors of one simulation review". |
| G11 | P13 (L191) | "Both fetched proposers state their agents are weak proxies" is overstated. [713] calls its agent "sub optimal" but "sufficient"; [712] says its proxy is a greedy heuristic not trained on human traces. The row also drops the brief's caveat that [713]'s purpose is designer-side balancing, not competitor advice, and the open question that no source tests simulated tables against human results. | `msa-gappilot-silva-hearthstone-meta`; `msa-gappilot-chen-qdeckrec`; `gap-pilot-history-units.md` L64, L166 and L177. | Low-Med | "Both proposers note limits of their agents (greedy heuristic [712]; 'sub optimal' but sufficient [713]); [713] serves designer-side balancing; no fetched source validates simulated tables against human results." |
| G12 | V16 (L252) | A dropped caveat that matters for a validation family: SBC validates the *computation under the assumed model*, not whether the model describes the data. | `msa-gapchoice-sbc-talts` ("correctly distributed under the assumed model"); brief L168. | Low-Med | Append "It checks the computation under the assumed model, not the model itself [806]." |
| G13 | Contradictions rows "Capture-recapture" (L341) and "Lineage trees" (L342) | **Capture-recapture.** The first position paints [603] as claiming identification, but [603] itself says the identifying assumption is untestable. The brief labels the relation `qualifies` ("different treatments of the same untestability"), not `tension`. **Lineage trees.** The "robust" side [716] concerns simulated *language* data, not artifacts. The brief's "different evidence (simulated language data vs archaeological artifacts)" caveat and its locus label were dropped. In U11 (L149), "trees are robust" also mis-describes [717], which concerns comparative methods. | `msa-gapobs-binette-mse` (Remark 1); `msa-gappilot-greenhill-horizontal`; `msa-gappilot-currie-horizontal`; `gap-observation-field.md` L123; `gap-pilot-history-units.md` L155. | Low-Med | Capture-recapture: write position 1 as "Overlap identifies the unseen under an untestable assumption [603]" and relabel the relation `qualifies`. Lineage trees: add "(simulated language data)" and use `{contested: validity of tree models for designed artifacts}`. U11: write "tree topologies or comparative methods robust under stated conditions". |
| G14 | Frame L68-72, cross-job recurrences | Recurrences in the new entries are not listed. **Reweighting to a target distribution:** C5, C16 and H7 (and the [707] reweighting the brief cites for P11). **Low-rank pair structure:** P12 and P5 (multidimensional Elo is a low-rank cyclic term [201]). | `msa-gappilot-lu-importance-weighting`; `msa-estimation-reevaluating-evaluation`. | Low-Med | Add these to the recurrence sentence. |
| G15 | Vocabulary (L391-406) | This section is not refreshed. It is still "composed across the five briefs", while vocab-capture is a declared output kind and all three refresh briefs carry vocabulary sections (e.g. selection model; multiple systems estimation; nowcast; occupancy; Swiss gambit; transportability; plus-minus/movers; matrix completion; reject option/coverage; SUCRA; vintage; e-process). | `dispatch.md` output kinds; refresh brief Vocabulary sections. | Low-Med | Add rows or terms from the three briefs and update the sentence to "eight briefs". |
| G16 | Depth paragraph L51-52 | It says search-result entries carry `{confidence: snippet}`, but the refresh entries use `{confidence: search-summary}` (C12, U11, C16, D17, D19, D20, V11, V14). | parent rows named. | Low | "carry `{confidence: snippet}` or `{confidence: search-summary}`". |
| G17 | Value cells: P11, H6, P13, C9, V12, V17 | **P11:** assigned "U unit for a target pilot population", which is the part *not* found. The found part conditions on pilot experience. **H6:** "K per unit" comes from the not-found named-component scoping; the analogue is per feature-space region. **P13:** "D own testing" conflates simulation with human testing. **C9:** "demonstrated" rests on empirical examples the attestation says were not read. **V12:** drops the in-field AURC critique. **V17:** drops the brief's gap on non-i.i.d., shifting data. | Attestations [704], [706], [712], [602] ("NLSY examples not read"), [803]; brief L177. | Low | P11: "U unit given pilot experience". H6: "K per region". P13: add a dimension-D value "simulation". C9: "demonstrated (examples not read)". V12: add "evaluation summary itself disputed [803]". V17: add a brief caveat. |
| G18 | Frontmatter `supersedes` | The change was made in place as a refresh, with the prior text kept at `parent-v1.md`. In the discipline's vocabulary, `supersedes` marks a *reversal* published at a new path. | `discipline.md` §8. | Low | Name the mode as refresh in `refresh_verification`, for example `mode: refresh`, and keep the pointer as `previous_version` (or keep `supersedes` with that mode stated). |
| G19 | Open questions (L370-389) | Dropped brief absences: no fetched source tests simulated matchup tables against observed human results; no fetched account of how rank metrics behave when the ranked items are strategies whose shares change. | `gap-pilot-history-units.md` L177; `gap-choice-validation.md` L224. | Low | Add the two bullets. |

### Per-job notes (a-h)

- **(a) Citation-chain walk:** G2, G8, G9, G10, G11 and G13 (claims exceed the attestation). All
  other new citations are supported at the depth recorded.
- **(b) Missed claim shapes:** G3 (dropped analogy marker), G2 (composed mechanism claim).
- **(c) Smoothed contradictions:** G1 (four dropped), G13 (relationships and loci changed).
- **(d) Relevance weighting:** G9 ([609] carries the performance clause, not [611]).
- **(e) Quote context:** G11 ("weak proxies" strips "sufficient").
- **(f) Analytical-tier inheritance:** none; no handle resolves to a brief.
- **(g) Line references:** none cited.
- **(h) Thin attestations:** the search-summary attestations [606], [716], [717], [813], [815], [816],
  [817] and [814] are marked in their rows. [613] duplicates [109] (G6).

### Verdict for the delta

**NEEDS-REVISION**

G1-G5 are Medium: dropped contradictions, two unmarked or incorrect composed scenario claims,
incomplete "partly found" labelling, and a variant counted as a family. G6-G15 are Low-Med and
G16-G19 Low; all can be fixed in the same pass. All are text-level corrections, and none needs a
new acquisition. After the fixes, a spot-check of the touched rows, scenarios, Contradictions,
Frame and counts is enough. The count changes only if H10 is folded into H3 (to 85) or D17 is
moved (the total is unchanged; the per-job counts shift).

---

## Refresh 1 re-check (2026-12-20)

This spot-check covers correction 3 to `parent.md` (see its `## Revisions` entry). Lint: 276
citations, 0 broken, 0 thin. The 32 pattern flags are false positives (family IDs read as version
numbers, and grandfathered quotes).

**Counts.** 85 family rows in the tables. Refresh 1 added 2 U, 9 C, 5 P (including P14), 4 H, 6 D
and 8 V entries, which is 34; with the 51 earlier entries that makes 85. I recounted the
Game-data cells: 26 "yes" (U1-U7, C1, C2, C7, C15, P1, P5, P7, P8, P9, P11, P13, H1, H2, D1, D6,
D12, D13, V8, V9). This matches the summary, KF3, the Frame and Evidence-by-level. The frontmatter
`refresh_verification` list is consistent with this (34 entries plus the H3 joint-boundary variant).

### Status of G1-G19

| # | Status | Evidence in current text |
|---|---|---|
| G1 | Resolved | Four rows were added: "Adjusting for unseen results", "Reporting an adjustment", "Order effects" and "Scoring a completed table". Each carries the brief's relationship label. |
| G2 | Resolved | The H5 scenario now reads "borrow … in proportion to its agreement with current data … {inferred: application}". |
| G3 | Resolved | The P10 scenario states the labour-market form and marks the transfer `{inferred: analogy}`. |
| G4 | Resolved | D20 and V14 are labelled "partly found"; V14 adds `extends` for leakage use. The Frame lists seven partly-found entries. |
| G5 | Resolved | H10 is folded into H3 as a variant (K per unit or hierarchical). The count is now 85. |
| G6 | Resolved | The duplicate-handle note now lists "206, 302 and 609; 109 and 613". |
| G7 | Resolved | Moved to job 3 as P14 (Q sample count). The near-neighbour sentence separates it from D16. |
| G8 | Resolved | C13 now states the studies' actual purposes ([607] ranking accuracy, [608] gambit gain); "Reading off who meets whom is `extends`". |
| G9 | Resolved | C15 attributes only imitation to [611]. |
| G10 | Resolved | C8 and the scenario now say "authors of one evaluation" and "one evaluation". |
| G11 | Resolved | P13 now reads "greedy heuristic [712]; sub-optimal but sufficient, designer balancing [713]; no fetched source checks simulated tables against human results". |
| G12 | Resolved | V16 now carries the assumed-model caveat [806]. |
| G13 | Resolved | Capture-recapture now reads "under an assumption the data cannot test", relation `qualifies`. Lineage trees now reads "simulated language-like data", locus "whether tree-like descent holds for artifacts". U11 is reworded for [716] and [717]. |
| G14 | Resolved | The Frame adds the cross-job recurrences C5/C16/H7 and C9/P6/V11, and P5 against P12 within job 3. See N4 for one residual. |
| G15 | Resolved | The vocabulary now says "eight briefs" and has 11 new rows. See N1 for one residual. |
| G16 | Resolved | The depth paragraph now names both `{confidence: snippet}` and `{confidence: search-summary}`. |
| G17 | Partly resolved | P11, H6, P13, C9 and V12 are fixed. V17's non-i.i.d. caveat was not applied; the coordinator judged it Low, and I accept that. |
| G18 | Resolved | `change_mode: refresh`, `prior_version: …parent-v1.md`. |
| G19 | Resolved | Open questions now include simulated-versus-human tables and rank metrics for shifting strategies. |

### New content check

I checked the new Disconfirming items, the "Near neighbours within a job" sentences, the new
Vocabulary rows, the dimension-scope paragraph (T, U, W), the reworded C13, P13, U11, V12 and V16
rows, the new scenarios and the frontmatter against the attestations and briefs.
- The near-neighbour sentences are supported by [708], [404], [802], [812], [813], [612], [214] and [215].
- The T/U/W scope statement is an accurate methodological note.
- C13, P13, U11, V12 and V16 now stay within their attestations.
- The new disconfirming items on selection models [600][601][602] and capture-recapture [603] are
  supported.

Residual items, none blocking:

| # | Location | Problem | Evidence | Sev. | Minimal correction |
|---|---|---|---|---|---|
| N1 | Vocabulary row "Results that never appear" | "survivorship" appears in no brief and no attestation. The section claims to be composed across the eight briefs, so this term comes from recall, not substrate. | grep of the eight briefs and all `msa-*` attestations: no match. | Low-Med | Delete "survivorship" (the other terms in the row are sourced). |
| N2 | Disconfirming "Is probability of being best a sound criterion? … no fetched source defends it"; Contradictions row "Rank-probability summaries … no defence fetched" | Both sources are collapsed onto one side. [800] accepts rankings if read with certainty assessments, and its own framing presents ranking as a way to show which option is likely best. [801] proposes a ranking score (P-score) while finding no major advantage over intervals. The brief records that the two "do not agree on whether to use them". | `msa-gapchoice-mbuagbaw-sucra`; `msa-gapchoice-rucker-pscore`; `gap-choice-validation.md` L204. | Low-Med | Disconfirming: "neither source supports it used alone". Contradictions: "Usable if read with certainty assessments [800]" against "No major advantage over intervals [801]", `{contested: whether they add information}`. |
| N3 | Disconfirming "Does rebuilding past information sets matter?" | One direction only, against the section's own rule ("both directions where both were found"). The same source cites earlier studies with large effects and suspects its result may not generalise. | `msa-gapchoice-croushore-vintage` (Diebold & Rudebusch; "may not generalize"). | Low | Append "the same paper cites studies finding large effects and suspects its result may not generalise [810]". |
| N4 | Frame, "P12 assumes low rank without one" (a transitive part) | One fetched P12 variant is Bradley-Terry-Luce ratings with a low-rank MAP, which does keep a transitive part. | `msa-gappilot-massion-tennis-lowrank` ("Bradley-Terry-Luce ratings with a low-rank MAP"). | Low | "P12 assumes low rank, with or without a ratings part". |
| N5 | Scenario "An old environment returns", "H2 has already forgotten it" | A composed, unmarked claim. Weighted windows down-weight old data rather than necessarily discarding it. | H2 row definition. | Low | "H2 has down-weighted or dropped it, depending on the window {inferred: application}". |

### Verdict for the current text

**APPROVED**

G1-G16, G18 and G19 are resolved. G17 is resolved apart from the accepted V17 omission. No edit
introduced a Medium-severity problem. N1 and N2 are Low-Med and should be fixed in the next routine
edit; N1 is a one-word deletion. N3-N5 are Low. None blocks `evaluate`.

---

## Refresh 2 read (2026-12-20)

**Scope.** The refresh-2 delta in `parent.md` (497 lines): rows U12, C17, P15 and H11 with their
Values, Evidence and Game-data cells; the new dimension values "decision relevance" (C) and
"scenario set" (H); the counts and Frame text (89 entries, 26 with game data, ten partly found);
summary, key findings, the three new Vocabulary rows, the new Open-questions line, the Revisions
entry and `refresh_verification`.

**Read in full:** `specialists/gap-refresh2.md`, `gap-refresh2.refs.md`, all nine `msa-gap2-*`
attestations (including what each says was read), `references.md` 900-908 and `lint-parent.txt`.
Lint: 285 citations, 0 broken, 0 thin, 34 pattern flags. The two flags on delta lines are false
positives: L83 reads family IDs as version numbers, and L190 reads "worst case" as a superlative.

**Checked and correct:**
- **Counts.** 89 family rows: U 12, C 16, P 15, H 10, D 19, V 17. There are 26 "yes" Game-data
  cells (U1-U7, C1, C2, C7, C15, P1, P5, P7, P8, P9, P11, P13, H1, H2, D1, D6, D12, D13, V8, V9), and
  none of the four new rows is "yes". That is correct: no gap2 attestation records a game or
  tournament application. The summary, KF3, the Frame and Evidence-by-level agree. Ten rows carry
  "(partly found)", and they match the Frame list.
- **Status fidelity.** The brief gives (a) "found" and (b), (c) and (d) "found in part". The parent
  labels H11 as found and U12, C17 and P15 as partly found. The Revisions entry ("three of the
  four") agrees.
- **Citation walk (a).** Each new citation's specific is recorded in its attestation:
  - [907]: merging on similar optimal values, and a loss bounded in epsilon.
  - [908]: permutation twins, and the gain coming from structure rather than similarity.
  - [902]: worst case over a set; the set as a test's confidence region; portfolio and queueing
    experiments.
  - [903]: hedging against the worst case without a distribution.
  - [904]: no forecast; impossible to attach probabilities; numerical exactness; mirrors
    expectations.
  - [905]: METs; G, E and GEI decomposition; the response read per genotype.
  - [906]: event-level weather model, no per-athlete curves.
  - [900]: tau predictive prior; vague prior on mu.
  - [901]: zero-centred mu and fitted tau priors.
- **Markers.** The two search-summary attestations ([904], [906]) carry `{confidence:
  search-summary}` where cited. P15 and H11 mark their transfers `extends`.
- **Handles and acquisitions.** No 900-series source URL duplicates an earlier handle. The brief's
  unattested retail-reconciliation paper is correctly not cited in the parent.
- **Neutrality.** No ranking or recommendation was introduced, and [902]'s "significantly
  outperform" claim about its own sets is not carried.
- **Dimension values.** "decision relevance" and "scenario set" are in the table, and the Values
  cells' base values all exist in it. Two qualifiers are not table values; see K5.

### Findings

| # | Location | Problem | Evidence | Sev. | Minimal fix |
|---|---|---|---|---|---|
| K1 | U12 (L169), second sentence | **A not-found part is presented as an instance of the principle.** The row reads "Group items only as finely as the decision needs: … In forecasting, middle levels … are built by clustering series". This presents [908] as decision-relative partitioning. The brief's caveat "Grouping here follows series similarity, not decision relevance" was dropped. Under the same-family rule, [908]'s principle is similarity clustering (U3's). Its only decision link was also dropped: reconciliation was motivated by coherent decisions across levels. | `gap-refresh2.md` L52; `msa-gap2-zhang-hierarchy-clustering` ("built from series similarity …, not from decision relevance"). | Medium | Append: "Grouping there follows series similarity, not decision relevance [908]; it is the nearest described approach to choosing a level." |
| K2 | C17 (L190); Frame recurrences (L79-82) | **Job-5 principle folded into a job-2 entry.** The principle includes "hedge against the worst case in it", which is D4's principle (optimise over a declared set of states, without a prior) and D5's. The job-2 contribution is representing the coming field as a set or scenario list, and building that set from data [902]. The Frame's cross-job recurrence list is not updated: C17 supplies the set that D4 and D5 optimise over. It also does not separate C17 from C9 (an identified set for a present quantity, against a set of possible futures) or from D11 (scenario-based trade-off presentation). | `msa-gap2-bgk-datadriven-ro` (set construction is the contribution; worst-case optimisation is the existing robust-optimisation rule); parent D4 and D5 rows; Frame L79-82. | Medium | C17: "Represent the coming field as a set of possible realisations rather than one forecast, built from data as the confidence region of a test [902] …; optimising against the worst case in such a set is D4's rule [903]." Frame: add "C17 supplies the set that D4 and D5 choose over; C9 bounds a present quantity the data cannot identify, while C17 spans possible futures." |
| K3 | U12 (L169) | **Dropped source caveats.** Abel et al. note three limits. (1) The exact criteria "often require solving for optimal behavior, thereby defeating the purpose". This bears directly on grouping strategies by the values being estimated. (2) The bound is meaningless once it exceeds the maximum value. (3) The conditions are sufficient, not shown necessary. The brief keeps all three (L51 and L75). | `msa-gap2-abel-approx-abstraction` (Intro; Theorem 1; Conclusion). | Low-Med | Append: "The exact criteria need the optimal values first, which the authors note can defeat the purpose, and the bound becomes vacuous at loose tolerances [907]." |
| K4 | Frame, "Near neighbours within a job" (L86-89) | **Close pairs are not separated.** (i) U12 against U10: one of Abel's approximate types merges on model similarity (rewards and transitions), which is U10's behaviour-equivalence principle. U12's distinct part is merging on optimal *value*. (ii) H11 against H5: what is borrowed (spread only) differs from how much is borrowed (weight set by agreement). (iii) P15 against P11 (the modifier is the environment, not the pilot) and against P8 (an alternative to the pair layer). | `msa-gap2-abel-approx-abstraction` (four approximate types); H5, P8 and P11 rows. | Low-Med | Add one sentence per pair. For example: "U12 merges units with similar decision value, while U10 merges by similar behaviour. H11 borrows only the spread from history, while H5 borrows the estimate in proportion to agreement. P15 varies a unit's effect with the environment, P11 with the pilot." |
| K5 | Values cells of H11 (L229) and P15 (L214) | **Qualifiers that are not table values, and a value that does not distinguish.** H11: "W whole environment" is the default the scope paragraph assigns to unmarked entries, and "on spread only" is not a table value. The brief's distinguishing dimension ("What is borrowed from history: specific estimates / distribution properties only") was not adopted. P15: ", with the environment" is not a value. E's "interaction term" was introduced by P5 for a unit-by-unit (cyclic) term and now also covers unit-by-environment. | Dimension table L114-132 and scope paragraph L136-140; `gap-refresh2.md` L59 and L63. | Low-Med | Add a W value "distribution properties only" (or a dimension "What is borrowed") and use it for H11. Add an E value "one per unit plus a unit-by-environment interaction" for P15, or move the qualifiers into the principle text. |
| K6 | H11 (L229) | **Dropped caveats and a slight misdescription.** The row omits: Röver et al.'s "should not be understood as a recommendation of any generality"; the relevance condition and the robustification (a wider scale, or a mixture with a vague prior, when history may be unrelated); and that the spread differs several-fold by topic. Also, "the new analysis's own effect gets a vague or zero-centred prior" hides that Bartoš et al.'s zero-centred prior on mu has a width fitted from history, so the effect's magnitude scale is borrowed too. The brief says so at L22. | `msa-gap2-roever-heterogeneity` (Sec 2, Sec 4); `msa-gap2-bartos-empirical-priors` (Methods; "six times wider"). | Low-Med | "… while the effect's prior is vague [900] or zero-centred with a width fitted from history [901]. Relevance of the past analyses is assumed; one source widens the scale or mixes in a vague prior when in doubt and disclaims generality for its example [900]." Evidence: "demonstrated; one example and one held-out split". |
| K7 | Contradictions (L347-377) | **The brief's two contradictions were not carried.** (1) Röver et al. say summarising a collection of tau estimates "will not target the actual problem", yet may approximate the predictive distribution. This is a tension within one source, and the parent's convention includes such rows ("(both reported by one source)"). (2) Zhang et al.: clustered hierarchies beat two-level hierarchies, but the gain is not from grouping similar series (`qualifies`). U12 keeps the second half, but not as a relation. | `gap-refresh2.md` L78-81; `msa-gap2-roever-heterogeneity` (Summary). | Low-Med | Add two rows: "Summarising past tau estimates" ([900], both reported by one source, tension) and "Clustered hierarchies" ([908], gains versus their source, `qualifies`). |
| K8 | Vocabulary rows "Option by environment" and "How finely to split" (L453-454); missing H11 terms | **Unsourced terms.** "reaction norm" and "aggregation level" appear in no attestation and are not in the brief's Vocabulary section. They occur only in the brief's not-found lines (L46 and L54), so they come from recall (the same shape as N1, "survivorship"). H11's attested terms (heterogeneity prior, empirical prior, predictive prior, mixture prior) appear in no row. | grep of all `msa-*` attestations: no match; `gap-refresh2.md` L100. | Low-Med | Replace "reaction norm" with "multi-environment trial, crossover interaction, GGE biplot" [905]. Replace "aggregation level" with "forecast reconciliation, natural hierarchy" [908]. Add "empirical or predictive prior, heterogeneity prior" to the Borrowing row. |
| K9 | Open questions (L403-425) | **Dropped brief absences.** (1) None of the four has a fetched game application, and the sport source is event-level only. The existing bullet still lists only C8-C12 and C16. (2) Stress testing with scenario sets, and independent evaluations, were not fetched. (3) AMMI/GGE uncertainty treatment was not read. This bears on job 3's "honest uncertainty" outcome, and the P15 row is silent on uncertainty. (4) [900] and [901] are preprints. | `gap-refresh2.md` L90-96. | Low | Extend the refresh-2 bullet with these four items, or extend the C8-C16 bullet to "C8 to C12, C16, C17, P15, U12 or H11". |
| K10 | C17 (L190), quote context (e) | "can suggest false exactness" drops the source's qualifier: *quantitative* scenarios can suggest numerical exactness. | `msa-gap2-pbl-scenario-pitfalls`. | Low | "… warns that quantitative scenarios can suggest false exactness …". |
| K11 | P15 (L214) | The brief's qualifier on the `extends` contrast was dropped: the GGE biplot can also compare any pair of genotypes across environments [905]. Separately, "response profiles" collides with U10's and the Open questions' "grouping strategies by response profile" (response against opponents). | `msa-gap2-pouraboughadareh-gei` (3.2.14); `gap-refresh2.md` L41. | Low | Append "the biplot can also compare any pair across environments [905]". Optionally rename the entry "Unit-by-environment interaction profiles". |
| K12 | Frontmatter `refresh_verification.delta_reverified` | It records the refresh-2 delta as re-verified before this read concluded. `verification_status: draft` is consistent with that, but the field is premature. | Frontmatter L15-17. | Low | Set the field after the revision passes its spot-check, or word it as the delta's scope. |

### Per-job notes (a-h)

- **(a) Citation-chain walk:** every new citation is supported at its recorded depth. K1 and K6
  are framings that exceed what the sources say.
- **(b) Missed claim shapes:** K1 (a not-found part read as found) and K2 (a job-5 rule inside a
  job-2 principle). No composed superlatives or effort estimates.
- **(c) Smoothed contradictions:** K7 (two dropped). Zhang et al.'s disconfirming result is kept
  in U12.
- **(d) Relevance weighting:** nothing surfaced; each row cites its most relevant attestation.
- **(e) Quote context:** K10; Röver et al.'s generality disclaimer (K6).
- **(f) Analytical-tier inheritance:** none; no 900-series handle resolves to a brief.
- **(g) Line references:** none cited.
- **(h) Thin attestations:** [904] (pitfalls section only) and [906] (tool extract) are
  search-summary depth and marked. The other seven record sections read, with anchored passages
  adequate for the claims made.

### Verdict for the delta

**NEEDS-REVISION**

K1 and K2 are Medium. K1 presents a similarity-clustering study as an instance of decision-relative
partitioning. K2 folds D4's worst-case rule into a job-2 entry without stating the recurrence.
K3-K8 are Low-Med and K9-K12 Low. All are text-level corrections in the four rows, the Frame, the
dimension table, Contradictions, Vocabulary and Open questions; none needs a new acquisition. The
counts are unaffected: 89 entries, 26 "yes", ten partly found. A spot-check of the touched text is
enough afterwards.

---

## Refresh 2 re-check (2026-12-20)

**Scope.** A spot-check of correction 5 in `parent.md` (516 lines; lint: 289 citations, 0 broken,
0 thin). Checked: rows U12, C17, P15 and H11, and the P11, D20 and V13 cells that were also
touched; the Frame; the dimension table, including the new E value and dimension Z; the
retired-identifier note; Contradictions; Disconfirming analysis; Vocabulary; Open questions;
Evidence-by-level; Revisions; frontmatter. Each new or changed citation was checked against its
`msa-gap2-*` attestation.

**Counts.** There are 89 family rows. 26 Game-data cells begin with "yes": U1-U7, C1, C2, C7,
C15, P1, P5, P7, P8, P9, P11, P13, H1, H2, D1, D6, D12, D13, V8 and V9. P11 now reads "yes (for the
nearest approach)", which is correct, because [704] is a game source. Ten rows carry "(partly
found)" (U10, U12, C13, C17, P11, P15, H6, D20, V13 and V14), matching the Frame. The summary,
KF3 and Evidence-by-level agree.

### Status of K1-K12

| # | Status | Evidence in current text |
|---|---|---|
| K1 | Resolved | U12 states the candidate as posed. [908] is now described as "grouping follows series similarity, not decision relevance". |
| K2 | Resolved | C17 is narrowed to representation and says "Choosing against such a set is the rule of D4 and D5". The Frame adds the C17/D4/D5 recurrence and the C17-against-C9 near-neighbour sentence. D11 is not separated; that is acceptable. |
| K3 | Resolved | The [907] caveats on needing optimal values first and on loose tolerances are restored. "Sufficient only" was not added, which is minor. |
| K4 | Resolved | Near-neighbour sentences now cover H11 against H5, U12 against U10, P15 against P11 and P8, and C17 against C9. D16 against P14 is moved to "Across jobs", which is correct. |
| K5 | Resolved | New dimension Z ("specific estimates; spread only") is used by H11, with the default stated in the scope paragraph. P15 uses its own E value, "one per unit plus a unit-by-environment term". |
| K6 | Resolved, with an accepted residual | The relevance condition, the non-recommendation disclaimer and [901]'s fitted width are present. [900]'s scale-widening and mixture remedy and the topic differences were not applied; they are Low and the coordinator's judgement is accepted. |
| K7 | Partly resolved | The "Clustered hierarchies" row was added (`qualifies`, both from one source; supported by [908]). The tension within [900] (a collection of tau estimates "will not target the actual problem" yet may approximate the prior) is still absent. Low. |
| K8 | Resolved | "reaction norm" and "aggregation level" are removed. The "Prior for the spread" row is added; all its terms are in the brief's vocabulary and the attestations. |
| K9 | Mostly resolved | The game-application absence, scenario construction and stress testing, independent evaluation, and the preprint status are now in Open questions. Still missing: AMMI/GGE uncertainty treatment was not read, and the P15 row says nothing on uncertainty, although job 3's outcome is "honest uncertainty". Low. |
| K10 | Resolved | "quantitative scenarios can suggest false exactness". |
| K11 | Resolved | The pairwise-comparison qualifier from [905] is restored. The entry is renamed "Option-by-environment performance profiles", so it no longer collides with U10's wording. |
| K12 | Resolved, if this verdict holds | `delta_reverified` now says "verified 2026-12-20 after correction 5". That is accurate given the verdict below. |

### Check for new unsupported claims

Supported by the attestations or correctly marked:
- U12's "the bound loses meaning at loose tolerances" ([907] Theorem 1).
- C17's two "nearest approaches" ([902], [903], [904] with its marker).
- P15's "the same display can also compare any pair" ([905] 3.2.14), with `{ambiguous}` on what
  "environment" would mean.
- H11: "vague prior [900]" (Intro), "zero-centred … width fitted from history [901]" (Methods),
  "must be relevant" ([900] Sec 2), "not a general recommendation" ([900] Sec 4), and "across
  earlier studies, not across periods" (marked `extends`).
- The new Disconfirming item and Contradictions row ([908] Abstract and Sec 3).
- The corrected carriers of "strategic response anticipated" (C7, C15, D6 and D8), which match
  those rows' Values cells.
- C16's removal from the reweighting recurrence. This is defensible, because the near-neighbour
  sentence keeps the C16-against-C5 distinction.

The "Posed:" sentences are statements of the candidates, not source claims, and are labelled as
such. Neutrality holds.

Residual items, none blocking:

| # | Location | Problem | Sev. | Minimal fix |
|---|---|---|---|---|
| M1 | Contradictions | The tension within [900] was not added (K7 remainder). | Low | Add the row "Summarising past tau estimates", from one source, as a tension. |
| M2 | Open questions; P15 | The AMMI/GGE uncertainty treatment was not read, and this is not stated (K9 remainder). | Low | Add it to the refresh-2 "Not found" bullet. |
| M3 | Revisions, correction 5 | The log does not list several edits outside the four new rows: P11, D20 and V13 evidence cells set to "for the nearest approach"; P11's game-data qualifier; C16 dropped from the reweighting recurrence; the "strategic response" carriers corrected; a Disconfirming item and Open-questions lines added. The refresh-2 entry's "No other entry changed" no longer describes the current text without this. | Low | Add one clause naming these edits. |
| M4 | U12, "which is U3's principle"; Frame, "P8 uses no strength model at all" | The first is a composed same-family judgement with no marker. The second overstates P8, which uses usage, placement or presence instead of pair estimates. | Low | Add `{inferred: same-family rule}`, and change the P8 phrase to "uses no pair estimates". |
| M5 | Vocabulary, "Pair strength" row: "spread" | "Spread" there means a matchup table; for H11 and dimension Z it means variation between analyses. A reader may conflate the two. | Low (optional) | Write "matchup spread" in the Pair-strength row. |

### Verdict for the current text

**APPROVED**

K1, K2, K3, K4, K5, K8, K10 and K11 are resolved. K6 is resolved apart from an accepted Low
residual, and K12 is resolved given this verdict. K7 and K9 are partly resolved, and their
remainders are Low. No edit introduced a new unsupported claim or a Medium problem. The counts
hold: 89 entries, 26 "yes", ten partly found. M1-M5 can go in the next routine edit.
