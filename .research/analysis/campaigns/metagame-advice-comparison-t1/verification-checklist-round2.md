---
provenance: agent-verification
updated: 2026-12-20
gate: adversarial-read
round: 2
assessed_input: parent.md after correction 1; acquisitions.md; first-pass checklist and evaluation; about 45 attestations
discipline_sha256_echoed: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
verdict: NEEDS-REVISION
---

# Adversarial read, second pass: metagame-advice-comparison-t1/parent.md (correction 1)

**Verdict: NEEDS-REVISION.** The correction resolves every first-pass finding except B1, which is partly resolved. It introduces two medium-severity overstatements in the new "Against the commission's hypothesis" passages (N1, N2) and several low-severity items. Each one can be fixed in a sentence or two at the lines given, and none needs a reversal. I edited no files.

**What I read:**
- All of `parent.md` (980 lines), `acquisitions.md`, `verification-checklist.md`, `campaign-evaluation.md` and `lint-parent.txt`.
- The Contradictions and Revisions sections of the specialist briefs.
- About 45 attestations, including every one named in the task.

All line numbers refer to `parent.md` unless I say otherwise.

## 1. First-pass findings

**(a) Citation chain**

| Item | Status | Where | Reason |
|---|---|---|---|
| A1 | RESOLVED | L314–317 | "remain state-of-the-art" is gone. The replacement wording is in the attestation (see §2). |
| A2 | RESOLVED | L463–472, L616–622 | "linearity of expectations" is removed. CMS is no longer credited with the posterior-expectation rule. Hall is now cited, and its quote is attested. |
| A3 | RESOLVED | L372–376 | Henke [1106] and Karsten [1109][1111] are now named as different authors. "a muddy statistic" is verbatim in 1109. |
| A4 | RESOLVED | L27, L480–483 | The text now says "a narrow score interval over 25,165 games … with no statement of when it first excluded zero". |
| A5 | RESOLVED | L297–298 | Now reads "ordered the two best predictions differently", which matches the trps attestation. |
| A6 | RESOLVED | L98–113 | The heterogeneity condition is kept ("Under heterogeneity … 48.0%"). The AKM bias reduction is stated. Roelofs moved to its own sub-bullet. |
| A7 | RESOLVED | L329–336 | The method note "late-round opponents skew toward whatever is doing well" is added. The repository is now shown on both sides. |
| A8 | RESOLVED | L554–558, L454–458 | The null-schedule and "changes little" results are now used. The text no longer claims nothing exists. |
| A9 | RESOLVED | L681–683 | The separate resampling is acknowledged, and "are not propagated through" is attested. |
| A10 | RESOLVED | L612–614 | Now "a stated win rate the most-played deck would need against unmodelled archetypes to reach 50% overall". |
| A11 | RESOLVED | L646–647 | Now `{inferred}`, with no Rockafellar citation. |
| A12 | RESOLVED | L572–573 | The absence is stated with no citation. Abousamra is now cited only for where errors concentrated. |
| A13 | RESOLVED | L272–273, L216, L236, L367–368 | Ban scenario: delays only. AKM: "one experiment's data". KZ18: "observational study scored on a randomised trial". Metsamaa: "relatively weak to moderate" correlation. |

**(b) Unmarked composed statements**

| Item | Status | Where | Reason |
|---|---|---|---|
| B1 | PARTLY | L24 | The body passage is now marked `extends` and covers the bootstrap case. Frontmatter key finding 3 is still an unmarked composed mathematical claim, which the first pass flagged by name. Add `extends` or "(composed)". LOW–MEDIUM. |
| B2 | RESOLVED | L629–637, Q8 L852–853 | There are now three checks, including dependence. |
| B3 | RESOLVED | L163–165 | Now `{inferred}`. |
| B4 | RESOLVED | L149, L171–172, L301–304, L152–153 | The new wording carries no "the one source" superlative, and the metric for item 3 is named (L118–119). |

**(c) Smoothed contradictions and dropped caveats**

| Item | Status | Where | Reason |
|---|---|---|---|
| C1 | RESOLVED | L286–289, L368–371, L451–453 | The replicator result is restored, and contradiction 9 has `qualifies`. |
| C2 | RESOLVED | L383–406, L378–380, L432–433 | Restored: 12 (BGK against MMR), 14 (Brown against DeMiguel), 15 (PBO against DSR) and 16 (battle royale against Vigna). The ICM prior studies are in 11. Carhart is listed as a qualification within one source. See N2 on 15. |
| C3 | RESOLVED | L319, L100–101, L361–362, L354–355, L380 | Restored: Kvarven's premise, Höhle's comparator, Walsh's second half, and ICM's equal-skill assumption. |

**Remaining first-pass items**

| Item | Status | Where | Reason |
|---|---|---|---|
| (d) | RESOLVED | | Hall and the replicator result are both cited now. |
| (e) LOW items | RESOLVED | | Covered by A6, A9 and C3. |
| (f) authoring history | RESOLVED | | No "specialist", "by the lead" or "domain map" provenance remains in the body. The new "commission/commissioner" wording is task context, but it is the commissioned deliverable and restates each expectation inline. INFO. |
| (h) Kwakkel | RESOLVED | L201, L511, L947–948 | Now "designed" and "case studies not read", with a Limits entry. |
| (h) evidence levels | RESOLVED | L518–529, L243, L715–717 | Nowcast is "partly independent", Blum's real submissions are included, and the Roelofs/Hardt overlap is disclosed. See N12. |
| R1 | RESOLVED | acquisitions.md | I checked all four items in "Enriching, with the naming recorded" (§2). The unrecorded items are quarantined, Wunderlich is gone, and "Blocking" is retitled "escalation not tried". |

**R2 (dates).** The explanation is consistent with what I see. The local clock is 2026-12-19 23:09 MST, which is 2026-12-20 06:09 UTC. One cosmetic point (N11, LOW): `parent.md` mixes the two conventions within one file. The frontmatter says `updated: 2026-12-19` (local), while its own Revisions entry says 2026-12-20 (UTC). `acquisitions.md` also says 2026-12-19. Pick one convention.

## 2. Checks on what the correction introduced

**Contradiction 1 and McShane [1000].** The attestation says: "the p-curve approach performs 6% to 15% worse and the p-uniform approach performs 4% to 9% worse than the Hedges (1984) approach" on RMSE. So "two newer estimators did 4% to 15% worse on error" is supported. The conclusion about sensitivity analysis is also attested.
- N6, LOW: the attestation scopes that result to Simulation 1 (q=0, τ=0: only significant results published, no heterogeneity), and the parent drops that condition. Simulation 2 (q>0) and Simulation 3 (τ=.20, where the selection model under-covers) are different. Add "with no heterogeneity and only significant results published".

**Repository quotes [1120].** All of these are verbatim in the attestation:
- "late-round opponents skew toward whatever is doing well" (meta_shift docstring)
- "is a null result" and "Swiss pairs everyone into much the same field" (§5 review)
- "changes little (naive vs adjusted r = 0.97)"
- "only beats a do-nothing baseline by 20 log-likelihood over 17,123 held-out players", "only visible above 0.5% share"
- the skill audit: "Audit: FAIL under the rule fixed beforehand"

Two problems:
- N9, LOW: the attestation adds "with three decks moving significantly" to "changes little", and the parent drops it in two places, L557–558 and L456–458.
- L556 says "The one self-reported test" and then cites two results (the schedule correction and the cut comparison). Change it to "the self-reported tests".

**Rücker [1206].** The attestation reads "the treatment with the greater point estimate wins, regardless of the variances". The ellipsis in the parent removes only "wins,". Supported.

**Hall [1212].** The attestation reads "maximises net benefit (NB) for the expected mean of theta". Supported.

**CMS [1203].** Both quotes are verbatim: "the plug-in and Bayes rules are asymptotically equivalent" (Corollary 1) and "may perform poorly under finite-sample minimax regret criteria". The second is a cite-through: the attestation attributes it to Manski (2021, 2023) in footnote 2. "reported through the same paper" (L468) discloses that, though naming Manski would be cleaner. INFO.

**Ramos [1103].** "what if a card is banned?" — I did not open this attestation. The first pass did not dispute it, and the lint resolves the handle.

**Contradiction 12.** Supported. BGK: "optimize against worst-case realizations within this set". Manski: "maximum distance from optimality across states".

**Contradiction 14.** Supported. DeMiguel: "none of the 14 models is consistently better than the 1/N rule". It is marked `{confidence: search-summary}`.

**Contradiction 15.** Both quotes are attested. PBO: "Hiding trials will lead to an underestimation of the overfit", with complete disclosure of trials required. DSR: "carefully planned in advance, so as to avoid running an unnecessarily large number of trials". See N2: as attested, the two positions are compatible.

**Contradiction 16.**
- Vigna is supported.
- N7, LOW: for battle royale, the attestation says NDCG "demonstrated more reliable performance and more flexibility" and "seems to be the best metric". "Most discriminating of six" (L403) is not the authors' criterion; use "most reliable".

**The five qualifications.** All supported:
- Ramos: 96.5–98.3% core and 2.1% exact support.
- CMS: fully differentiable against directionally differentiable risk.
- Croushore: 2.38 against 2.40, and "can diverge".
- Henzi–Ziegel: "generally achieves a higher power", and qualitatively the same result in the case study.
- Carhart: the correction works in the multiple regression and not in the simple ones.

**BGK [1009].** "cannot prove" is verbatim in §10. The i.i.d. assumption is attested.

**HSReplay [1311].** "second-to-worst" is verbatim in footnote 4.
- N8, LOW: the same footnote adds "With the Other column included, Egg Warrior is still among the most underplayed." The parent (L669–671) drops this, which makes the example look more decisive than it is.

**Ramos [1310].** "are not propagated through" is verbatim in §VI.B.

**Depth statement.** Verified. There are 110 `mac1-*` attestation files. 102 have `substrate_confidence: source-direct`. Seven have `search-summary` (kvarven, demiguel, cochrane, palacios, levitt, wooders, arnold-calibration) and one has `snippet` (marketshare), which makes 8. Every reduced-depth handle cited in the body carries a confidence marker (L321, L391, L395, L911, L915), and arnold-calibration is not cited.
- INFO: Kwakkel is counted as source-direct although it was read at abstract and introduction only. That is consistent with "in the sections each record names", and Limits L947 discloses it.

**acquisitions.md, "Enriching, with the naming recorded".** All four are confirmed:
- Vevea & Woods 2005 is in mcshane p.734.
- Manski 2021/2023 is in cms-plugin footnote 2.
- Harvey, Leybourne & Newbold 1997 is in coroneo-iacone §1.
- The separate 10,000-iteration resampling script is in pokemon-nash-lean §VI.B.

N10, INFO: the quarantine section is conservative to a fault. Several items listed there as "not in the source record" are in fact named in their records:
- Lynden-Bell's estimator (efron-petrosian)
- Seel–Strack published JET version (seel-strack-wp header)
- Worlds code and notebook ("code and notebook linked but not read")
- rank-biased overlap and AP correlation (vigna)
- Giacomini–White 2006 (choe-ramdas, Table 2)

They could be moved up. This is not a grounding violation.

## 3. The linear-utility bullets (L624–637)

**(i) Correct in substance; one sentence is unclear (N4, LOW).** For a fixed-weight linear statistic, E[Σ wᵢpᵢ] = Σ wᵢE[pᵢ]. For a nonparametric bootstrap of sample proportions, the bootstrap mean equals the raw estimate. The problem is the closing clause "so 'averaging' changes nothing only if the inputs are already posterior means". In the bootstrap case, which is the subject of that sentence, averaging changes nothing relative to the raw plug-in regardless. The sentence means that a posterior average equals the plug-in rule only when the plug-in inputs are posterior means. Say that explicitly.

**(ii) Wrong as a necessary condition (N3, LOW).** E[Σ wᵢpᵢ] = Σ E[wᵢ]E[pᵢ] + Σ Cov(wᵢ, pᵢ). Equality holds whenever the covariance sum is zero, so uncorrelatedness suffices and independence is sufficient but not necessary. "Holds only when … independent" should read "holds when weights and win rates are uncorrelated (for example independent)". For ranking, what matters is whether the covariance term differs across options. Key finding 3 (L24) says "fixed or independent weights … coincide", which is correct as a sufficient condition.

**(iii) Correct.**
- min is concave, so by Jensen E[min θ̂ᵢ] ≤ minᵢ E[θ̂ᵢ] = minᵢ θᵢ for unbiased estimates. That is "tends to read below the true minimum".
- minᵢ E[θᵢ | data] ≥ E[minᵢ θᵢ | data] always holds. That is "at or above the posterior expectation of the minimum".
- "Mirror of the proved maximum case" is loose: Smith–Winkler prove the bias of the selected option's estimate, not of the maximum against the true maximum. It is acceptable for an `extends` passage.

**Minor consistency point.** The rule "Against" passage (L689–690) says the worst-pairing case is "left open", while bullet (iii) gives a composed direction. Phrase it as "direction composed here; size open".

## 4. "Status of the conditions" and the "Against" passages

**Status paragraph (L499–504).** No problems. It does not recommend, it marks every condition `{inferred: aggregate}`, it disclaims thresholds, and it agrees with Limits L935–936.

**Rule Against (L685–692).** It does not recommend or overstate, and it agrees with Contradictions 4 and 5 and with Limits.

**N1, MEDIUM. Field Against (L575–583) understates the in-domain evidence and overstates what is unavailable.**
- "practitioners assert the distortion and no source measures it for tournament data." Cross-facet 3 (L115–125) in this same document computes measured Day 1→Day 2 shifts of 17.8, 13.5 and 5.0 pp from official tables, and calls the post-cut field and the top-finisher subset "two views of one filter". The passage should either limit the absence to "published-list against full field", as "Revisit if" (L956) does, or name the Day 1/Day 2 shifts as the nearest measured analogue.
- It lists "the unpublished count" among inputs "the sources do not show to be available for tournament results". The cited official reports give entrant totals: 457 [1109], 151 [1110][1111], and 198 and 243 [1108]. They also give full Day 1 composition. The availability gap is real for top-N-only releases (magicmeta [1005]: "MTGO Challenges publish the top finishers rather than the whole field"). It is not established for tournament results in general. Reword so the passage does not lean toward "unworkable" further than the sources do.

**N2, MEDIUM. Validation Against (L779–781) and contradiction 15 (L398–401) assert a disagreement the attested positions do not contain.**
- The PBO position as attested is: report every trial, because hiding trials understates overfitting.
- The DSR position is: plan in advance to avoid unnecessarily many trials.
- These two pieces of advice are compatible. Neither source recommends running many trials. The hygiene brief's original side A ("test as many configurations as feasible", validation-hygiene.md L144) is not in the PBO attestation. When the parent was correctly re-grounded, the substance of the tension went with it, but the `tension` label stayed.
- The validation Against passage then cites "how many trials to run (contradiction 15)" as one of three disagreements showing the protocol's shape is only partly settled.
- Fix: relabel 15. Either move it to the qualifications list or state it as complementary requirements. Then drop it from L780–781. The argument still stands on contradictions 6 and 17 and on the validity/power trade-off.

## 5. Other new or remaining defects

- **N5 (= B1 partly), LOW–MEDIUM.** Key finding 3 (L24) is composed and unmarked.
- **N12, LOW.** ICM validation [1308] is a third-party evaluation of the ICM against realised outcomes, which by the parent's own definitions (L51–54) is "independently measured" (of the ICM's accuracy, not of choice quality). The rule section's evidence list (L607–608) places it under "Demonstrated". This understates rather than overstates; consider moving it, or note that the qualifier "on choice quality" (L610) is why it sits lower.
- **Pre-existing, LOW, not introduced by the correction.** L267–268 says "ties that distorted two rank metrics early". The battleroyale attestation names only Kendall's tau as distorted by new players ("some metrics were highly impacted"). Either name tau or say "some metrics".
- **Checked, no defect found.** I found no new unmarked composed claims beyond N5, and no figure or quotation missing from its attestation. Specifically I checked: 34.3→23.8 and 8.2→24.5 with "one week after … dominated two events" (in 1108 and 1110); 0.61 to −0.18 and 0.65/0.64 against 0.61; "explains approximately 20%"; "relatively weak to moderate"; "only under certain"; 900, 400 and 50; ECE 0.2 with zero loss; "little to no signs", small test sets and non-i.i.d. splits; the agreement with the two earlier ICM studies; and the Croushore and Henzi–Ziegel figures. The evidence levels in Decision relevance now match the tables for bounds, sets, nowcast, truncation, selection models and the repository. No recommendation appears anywhere.

## Verdict: **NEEDS-REVISION**

Must fix:
- **N1** (L575–583): scope "no source measures it" and the "unpublished count" unavailability claim against cross-facet 3 and the entrant totals in 1108–1111.
- **N2** (L398–401, L779–781): contradiction 15 is not a disagreement as attested. Relabel it and remove it from the validation Against passage.

Same pass, all LOW:
- N3: bullet (ii) should say uncorrelated, with independence as a sufficient case.
- N4: the bullet (i) sentence on bootstrap averaging.
- N5: mark key finding 3.
- N6: the McShane simulation condition.
- N7: "most reliable" for the battle-royale result.
- N8: Egg Warrior still underplayed.
- N9: "three decks moving significantly", and "one test" should be "tests".
- N11: the date convention.
- N12: the ICM evidence level.
- N10: optional reshuffle of acquisitions.md.

Re-checking these needs only the lines cited, not a full re-read.

Files: `.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md`, `.research/analysis/campaigns/metagame-advice-comparison-t1/acquisitions.md`, `.research/analysis/campaigns/metagame-advice-comparison-t1/specialists/validation-hygiene.md` (L144, source of N2), attestations under `.research/attestation/`.
