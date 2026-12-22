---
provenance: agent-synthesis
updated: 2026-12-22
---

# Verification checklist, round 2: metagame-advice-comparison-t3 parent synthesis (correction 1)

Re-read of the revised `parent.md` (293 lines) against the attestation tier. Line numbers refer
to the revised file. Discipline: `discipline-sha256: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae`.

The attestations have not changed since round 1: every `mac3-*`, `mac2-*` and `msa-*` file
predates the correction (latest modification 2026-12-21 21:31), so the round-1 readings of the
55 files still apply. Files opened this round: 6.
- In full: `mac3-grain-poli-origami` and `mac3-drift-cortes-importance-weights`, both newly cited.
- Summary sections only, for the new depth list: `mac3-grain-pearce-rankcluster`, `mac3-bound-anderson-ecpf`, `mac3-drift-neuenschwander-mixture-weights` and `mac3-drift-yusupova-adma`.

**Verdict: NEEDS-REVISION.** 5 material, 14 minor. Round-1 items: 38 resolved, 2 partly resolved, 0 unresolved.

---

## Part 1. Status of the 40 round-1 items

| # | Status | Where now / note |
|---|---|---|
| 1 | resolved | L70 carries the record's own review figures (48 studies, 85%, one correction). |
| 2 | resolved | L181 quotes "precise causal identification difficult", which is in 3209. See new item 7 on the relationship label. |
| 3 | resolved | L95 now says tract and block-group level. |
| 4 | resolved | L135 and L183 give 25%, 50% or 75% and unknown break date. |
| 5 | resolved | L184 now restricts the claim to the three scenarios recorded. A new unsupported sentence was added after it (new item R2-2). |
| 6 | resolved | L171. My round-1 wording "estimated-weight power prior" was not from the record (new item 3). |
| 7 | resolved | L178 now says 110 years. |
| 8 | resolved | L26, L119, L169 and L179 restore "significantly" and "default settings". |
| 9 | resolved | L118, L169 and L179 carry Han's rates. Verified against Table 1: MDL 98/99/100/96/99/99, so 96–100%; DPLR 85/87/80/69/90/93, so 69–93%. |
| 10 | resolved | L135, L172, L183 and L198 add the 3206 finding. The quote matches 3206 exactly. See new items 1 and 2 for the wording around it. |
| 11 | resolved | L23 |
| 12 | resolved | L97 and L105 now carry markers. |
| 13 | resolved | L183 |
| 14 | resolved | L66 |
| 15 | resolved | L68 |
| 16 | resolved | L72 |
| 17 | resolved in the synthesis | The six/three wording inside the 3004 attestation is still unreconciled. |
| 18 | resolved | L72. See new item 14 on the heading. |
| 19 | resolved | L182 |
| 20 | resolved | L182 |
| 21 | resolved | L164 |
| 22 | resolved | L91 and L165 |
| 23 | resolved | L88 and L180 |
| 24 | resolved | L91, with an `{inferred}` marker. |
| 25 | resolved | L93 |
| 26 | resolved | L95 |
| 27 | resolved | L97 |
| 28 | resolved | L149 |
| 29 | resolved | L131 |
| 30 | resolved | L132. The bandwidth values 0.6301/0.6341/0.6382/0.6173 check against 3207. |
| 31 | **partly** | L119 now says "42 annotated series, 37 of them real data", but which set Table 2 is computed on is still not recorded (new item 5). |
| 32 | resolved | L107 |
| 33 | resolved | L25, L109 and L181 |
| 34 | resolved | L153 |
| 35 | resolved | L118 and L149 |
| 36 | resolved | L246. 19,158 to 618,934 matches checks against 3305 Table 2 (the record itself marks the column meaning as inferred); 638 and 198 check against 3306. |
| 37 | resolved | L128 |
| 38 | resolved | L54 |
| 39 | **partly** | The depth lists are new but incomplete (new item 6). |
| 40 | resolved | L237 |

---

## Part 2. New or changed material

### Material items

**R2-1. (material; evidence level overstated)** Three places label as "independently measured" evidence that comes from the method's own proposers:
- L84: `Level: independently measured for merged strengths within a period (two groups of authors)`.
- L165, table row "Results-merged strength blocks", Level `independently measured`.
- L172, row "Window pooling", Level `independently measured`.

Record: L43 defines independently measured as "shown by someone else".
- Santi and Friel propose and evaluate the BT-SBM (3101).
- Masarotto and Varin propose and evaluate the ranking lasso (3102).
- Two groups each demonstrating their own method is "demonstrated", twice.
- The 0.74 for window pooling comes from Pesaran and Timmermann (3301), who propose the cross-validation and pooling methods.

The only independent measurement of a pooled window in the records is Hännikäinen's average-window method (3302). There the expanding window was most often best, so it does not carry the 0.74.

Proposed:
- L84: `Level: demonstrated for merged strengths within a period, by two groups each evaluating its own method; ...`
- L165 Level: `demonstrated (two proposer groups)`.
- L172 Level: `demonstrated; independently measured only in one design where the expanding window was most often best [3302]`.

**R2-2. (material; unsupported composition inside a contradiction)** L184: `Both sides agree on failure under a trend; they differ on behaviour under conflict without one.`

Record: only van Rosmalen (3314) tests a time trend. Zhou (3312) varies the concurrent rate against a fixed historical rate. Weru (3311) uses fixed external data with a normal endpoint. Neither record mentions a trend. The sentence gives the second side a position it does not hold. It also partly resolves the contradiction, which the posture forbids.

Proposed: replace with `Only the first source tests a trend; the second side's sources test conflict between fixed external and current data.`

**R2-3. (material; one property asserted of several methods)** L213: `in simulation at n = 5,000, carrying uncertainty removed most assignment-rule bias [mac3-memb-hammerton-latent-class]{3006}`.

Record, Table 5, poor entropy: one-step 0.1%, bias-adjusted three-step 3.5%, inclusive pseudo-class draws 2.0% and updated draws 2.7%. But non-inclusive pseudo-class draws had 29.9%, larger than the 22.5% from modal assignment. Those draws are random draws from the membership probabilities, which is a way of carrying membership as a probability. The discussion says "The greatest bias was found for nPCD". The heading of this alternative is "carry membership as a probability".

Proposed: `in simulation at n = 5,000, one-step, bias-adjusted and outcome-inclusive draw methods kept bias at or below 3.5% at poor separation, while drawing membership from probabilities that ignore the outcome had 29.9%, more than modal assignment's 22.5% [mac3-memb-hammerton-latent-class]{3006}`.

**R2-4. (material; number not in record)** L172 `1.4% to 3.4% worse when nothing broke` and L225 `1.4% to 3.4% worse where nothing broke`.

Record (3301, Table 2 panel A): experiment 1, no break, gives 1.032, 1.014 and 1.030, so 1.4% to 3.2%. The 1.034 belongs to experiment 7, where only the error variance rose. The authors' own wording is "two or three percent".

Proposed: `1.4% to 3.2% worse when nothing broke (up to 3.4% when only the error variance rose)`, used at both places.

**R2-5. (material; counter-case omitted from a new disconfirming bullet)** L194, Finding 3: `no case was found where data-drawn groups were shown stable and valid on game lists`.

Record (3111): Heo and Kim clustered Clash Royale decks into 13 states and report "High clustering stability was confirmed through repeated experiments, yielding an ARI of 0.88 and an NMI of 0.95". This is the one game-domain case of the repeat-fit stability that finding 3 asks for. Validity against outcomes was not checked in the sections read. Pfr974 (501) adds a second case: 36 of 44 topics matched an external archetype list, at search-summary depth. Leaving both out makes the data-drawn alternative look less supported than its records are, which favours the baseline.

Proposed: `... no case was found where data-drawn groups on game lists were shown valid against outcomes; one deck clustering reported repeat-run stability (ARI 0.88, NMI 0.95) [mac3-grain-heo-clashroyale]{3111}, and one topic model matched 36 of 44 checked topics to an external archetype list {confidence: search-summary} [msa-units-pfr974-lda]{501}.`

### Minor items

**1.** L135: `with two breaks in one coefficient the post-break window was best [3206]`. The record says the post-break window was best for breaks in the marginal coefficient (experiments 13–14). In experiments 9–12, also two breaks, the cross-validated or pooled window with unknown date was best. "One coefficient" does not distinguish the two cases. Proposed: `with two breaks in the marginal coefficient the post-break window was best, while in four other two-break experiments a cross-validated or pooled window was` (cite 3206).

**2.** L223: `post-break-only estimation generally performed well where the break was located`. In the record, the approach pre-tests for the break, so the break date is estimated. 3301 adds that for a "relatively small" break it is better to treat the timing as unknown. Proposed: `post-break-only estimation after a pre-test for the break generally performed well, though for small breaks treating the date as unknown was better (finding 7)`.

**3.** L141 and L171: `A power prior whose weight is estimated reached 0.076 and 0.102`. The 3314 record names the modified power prior (MPP) and its figures but does not describe how its weight is set. The "estimated" wording came from my round-1 item 6 and is not from the record. Proposed: `A modified power prior reached 0.076 and 0.102`, or add the mechanism to the attestation from the source.

**4.** L119 and L197: `this did not hold with settings tuned per series`; `With per-series tuning, detectors did beat reporting no change`. The record defines Oracle as the best score over a grid for each series, which needs the annotations. The authors say it "is not necessarily a realistic measure of practical algorithm performance". Proposed: add `(tuned against the annotations; the authors call this not a realistic measure)` at L197.

**5.** L119: it is still unclear whether the reported Table 2 result covers the 37 real series or all 42. Proposed: check the source and record it in 3205, or write `on a benchmark of real annotated series (37; 42 with quality-control series)`.

**6.** L18–20 and L49–51: the depth lists say the rest "were read for their main text" and the summary says "all are named". Several cited records were read for selected sections only and are not in the list:
- `mac3-memb-magsarjav-lda-recovery`: abstract, set-up and conclusion; results tables not read. It is cited at L80 without a marker; the quoted claim is from the abstract, so the claim itself is unaffected.
- `mac3-memb-agrawal-lda-order`: results sections not read.
- `mac3-memb-battaglia-generated`: sections 4–6 not read.
- `mac3-grain-larson-aggregate`: derivations and Monte Carlo not read in full.
- `mac3-bound-han-pscare`: sections 2–4 skimmed.
- `mac3-bound-pesaran-window`: MSFE tables not transcribed.

Proposed: add these to the selected-sections list.

**7.** L181, contradiction 4 (`tension`): now that the unattested quote has been replaced, the three positions no longer conflict. All say a patch is not a clean exogenous treatment; they differ only in the quantity studied. Proposed: relabel as `qualifies`, or fold the item into finding 5.

**8.** L186, contradiction 9 (`contradicts` in part): the Youngblood record (3112, introduction) attributes the difference to domain: horizontal transmission is lower in language and higher in material culture. That makes the relationship `qualifies` by domain. Proposed: relabel and cite `[mac3-grain-youngblood-dyncomm]{3112} {confidence: abstract and introduction}` for the domain reading.

**9.** L233: `an unchanged outcome given the inputs and stable weights [mac3-drift-cortes-importance-weights]{3315}`. The record says the weights are assumed known, and that unbounded weights need a bounded second moment. The conditional-outcome assumption is not stated in the record. Proposed: `known importance weights with bounded second moment [3315]`. Mark any covariate-shift definition `{inferred}`.

**10.** L26 and L169: `an independent rerun of one method`. Han's design follows Li's convention but uses different sizes (10 to 50 items, 400 to 650 per segment), so it is not a rerun of Li's settings. Proposed: `an independent simulation in the same design family`.

**11.** L41 says briefs are cited only for statements of what a search did not find. The vocabulary list (L264–267) cites briefs for vocabulary. Proposed: add `and for vocabulary` to L41.

**12.** L126: `no independent measurement found` is an underclaim against the record. Tian and Shi (3207, cited in the same finding) compare Bong et al.'s kernel-weighted MLE (WMLE 0.6192 to 0.6355) with static estimates (0.5927, 0.5946); that is an independent measurement of another group's time-varying method. Proposed: `demonstrated by proposers; one independent comparison of another group's kernel estimator on basketball [3207]`.

**13.** Process. Discipline §8 says a correction is not discharged until it is reflected in the artifact it corrects. The revision log states that the briefs are superseded, which is transparent. But the two unattested quotations remain in `specialists/unit-membership.md` L133 and `specialists/boundaries.md` L78, the unit counts at `specialists/unit-basis-and-grain.md` L88, and the other inherited errors. The direction rule also prefers extending an attestation when a quote may be true against the source: re-check 3002, 3209 and 3107 against their PDFs before the briefs are reused. This is an open obligation, not a defect in parent.md.

**14.** L72 heading: `Cases where correction made little difference` now includes the 10% subsample, where correction changed 0.227 to 1.054. Proposed: `Cases where correction made little difference, and one where the answer depended on sample size`.

---

## Part 3. Checks requested by the coordinator

- **Evidence-level tags and the Level column:** see R2-1 (overstated three times) and minor 12 (understated once). Other rows check:
  - expert labels: documented
  - probabilistic membership: independently measured; the cited one-step, BCH and modal figures are not the proposers' own method
  - audit sample: demonstrated
  - consensus: designed (theory)
  - counter categories: demonstrated
  - no grouping: demonstrated
  - detected boundary: demonstrated, with the independent rerun noted
  - time-varying strength: demonstrated
  - heterogeneity-estimating borrowing: independently measured
  - finding 8: independently measured in one simulation
- **Depth-of-reading lists:** the six abstract or extract-level records are correct, and 3012, 3303, 3304 and 3310 are not cited elsewhere. The selected-sections list is incomplete (minor 6). The reused-record depths are correct (106, 113, 501, 505, 716, 403 and 404 are search-summary; 715, 908 and 2010 are source-direct).
- **Relationship types on contradictions:**
  - 1, 3, 6 and 8: appropriate.
  - 2 (`incommensurable` and `qualifies`): appropriate.
  - 5 (`incommensurable`, then `contested`): acceptable.
  - 4: see minor 7.
  - 7: correct label, unsupported added sentence (R2-2).
  - 9: see minor 8.
- **Per-alternative conditions in Decision relevance:** see R2-3, R2-4, and minors 2 and 9. The remaining conditions are designs or restatements of the findings, and none recommends.
- **Measurement 8 match counts:** correct (item 36).
- **New disconfirming bullets:**
  - Finding 1: Poli 0.701 against 0.723 checks against Table 5.1, a proxy loss; the overlap with the ban study checks.
  - Finding 3: the quote "may lead to lower power" checks, but the bullet omits a counter-case (R2-5).
  - Finding 9: honest absence.
  - Finding 10: honest absence.
  - Finding 6: the new sentence needs the oracle qualifier (minor 4).
  - Finding 7: the quote checks.
- **"1.4% to 3.4% worse":** wrong for "nothing broke" (R2-4).
- **Han rerun figures:** correct (item 9); wording is minor 10.
- **Quoted Pesaran passage from 3206:** exact, including "that treat the size of the break as unknown". The sentence that follows it needs the coefficient specified (minor 1).
- **Added `{inferred}` markers:** L74 (×2), L91, L107, L118, L149, L153 and L237 are honest compositions or structural readings. Two compositions were added without a marker: R2-2 and R2-3.
- **New material errors introduced by the revision:** R2-1, R2-2, R2-3 and R2-4 are new. R2-5 is a new bullet that leaves out a counter-case.
- **Recommends nothing:** holds. **Contradictions unresolved:** holds, except R2-2.
