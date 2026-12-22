---
provenance: agent-evaluation
updated: 2026-12-20
gate: evaluate
assessed_input: parent.md as composed on 2026-12-20, before any correction; seed only
isolation: the evaluator read parent.md and the seed; discipline bundle inlined verbatim
verdict: NEEDS-REVISION
---

# Evaluation: `metagame-advice-comparison-t1/parent.md`

**Verdict: NEEDS-REVISION.** The problems are moderate and all of them can be fixed in place as corrections. None needs a reversal.

**Isolation kept.** I read only `.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md`. I did not read any brief or attestation, search the web, delegate or edit anything.

**Headline answers to your four questions:**
- **Does it recommend?** No. The commission is honoured.
- **Are composed statements marked?** Mostly. The exception is the Decision relevance condition lists, where many composed criteria carry no marker even though that section's own preamble (L409–410) says they are marked.
- **Are contradictions left standing?** In the Contradictions section, yes. But cross-facet finding 2 offers one explanation across contradictions 1, 2, 6 and 9, and several of the 18 entries are not real contradictions.
- **Do the Decision relevance conditions follow from the document's own evidence?** Largely, with three exceptions: the linear-utility answer drops a caveat the document itself raised; the evidence levels don't match the approach tables in several rows; and four alternatives named in the seed get no "what would have to hold" condition.

---

## 1. Coverage

**What is covered.** Every deliverable the seed names is present:
- Decision relevance for each of the three choices, with all four parts (evidence by level, what would warrant an alternative, what retention would need, next evidence).
- 18 contradictions.
- A disconfirming analysis.
- A vocabulary section.
- Experiments F1–F4, R1–R4 and V1–V5.
- 18 questions.
- A reading-depth statement (L56–59, plus Limits).
- Flags for possibly new categories (L735–761).
- All seven scenarios (L236–276).
- All alternatives named in the seed appear as rows in the three tables, which total 44, matching the summary.

**Gaps:**
- **Four alternatives get no "what would have to hold" bullet in Decision relevance:**
- "A set or scenarios in place of one forecast" (the field bullets at L435–457 cover only selection, bounds, delay, dynamics, round/record and reweighting).
- Skill weighting.
- Truncation/survivorship estimators.
- In the decision rule, "presenting trade-offs without a pick" (L510–536 has no bullet for it, though table row L205 exists).

The seed asks for these conditions per choice. As written, those alternatives are compared in the tables but missing from the decision-relevance account.
- **The three yield hypotheses are never reported against.**
- Field: the hypothesis turns on whether a correction or bound "is workable with public data". The document states the preconditions (L436–457) but never says whether public tournament data meets them; it defers to Questions 1–3.
- Validation: the hypothesis turns on alternatives that "detect failures that probability scoring cannot". The pieces are scattered: Walsh L397–399, Kapoor leakage, Dwork, Hu–Wu L577–579. No statement gathers which alternatives have been shown to catch what probability scoring misses, and at what evidence level.
- **"Maximum variation" has no explicit treatment.** The tables give the range of approaches, but nothing is labelled as the maximum-variation cases.
- **The scenarios lean toward the field model.**
- "A local field differing from online results" (L267–269) traces only reweighting, with nothing on the decision rule or validation.
- "A thin pairing" has no validation trace.
- "A ban" has no decision-rule trace.
- **Disconfirming search covers 5 claims, not all load-bearing ones.** Cross-facet findings 2, 3 and 9 and key finding 2 get none. Finding 2 ("both directions, in every facet") is a headline key finding and has no disconfirming entry.

## 2. Coherence

- **The Limits section and the body treat the same source differently.** L767–769 says the public repository [1120] "is carried as documented practice, not as measurement". But the body uses it as measurement in several places:
- Decision relevance lists it under **"Demonstrated"** (L428–430).
- Finding 2 (L89–90) counts its trend-vs-no-change result as a case where the naive version won.
- Finding 4 (L116–118) cites its "~1.2x" self-test.
- Contradiction 3 (L297–298) treats its "null result" as one side of a contradiction.
- Table row L186 gives "Self-reported held-out comparison" as its highest level.
- **The Limits section says an abstract-depth source "bears no load", but it does.** L770–772 says Kvarven [1018] bears no load, yet it is the only real-world leg of Contradiction 1 (L286–287). Without it, the other two legs (McShane's "remain state-of-the-art" and Carter's "no method consistently outperformed") are two simulations whose statements are compatible, so the tension largely rests on the abstract-depth source.
- **Evidence levels in the tables don't match Decision relevance.** The tables give the "highest evidence level found"; the Decision relevance section places the same approaches lower or leaves them out:
- **Bounds:** table L180 says "Demonstrated on survey and public-health data"; Decision relevance L417–418 lists bounds only under "Designed or advocated".
- **Data-driven sets:** table L183 says "Demonstrated by proposers"; L418 says "Designed or advocated".
- **Reporting-delay nowcast:** table L182 says "Multi-team preregistered evaluation, partly independent"; L425 says "Demonstrated".
- **Truncation/survivorship estimators:** table L181 says "Independently measured with known truth"; they are absent from the Decision relevance evidence list (L416–433) entirely.
- **The linear-utility answer drops a caveat the document itself raised.** The Disconfirming analysis (L383–385) says the sources "do not treat a product of uncertain shares and uncertain win rates, or a minimum across pairings", and that the statement "is open for the rest". The Decision relevance answer (L503–508) then says "two checks decide the question": whether inputs are posterior means under a common prior, and whether there is a min/max. The share × win-rate product is the incumbent's own expected-performance statistic. If share and win-rate estimates are dependent (for example, both come from result-dependent publication), the expectation of the product is not the product of expectations. The "two checks" conclusion is stronger than the document's own disconfirming analysis allows. Key finding 3 (L23) has the same narrowing.
- **Key finding 6 is stated more flatly than the evidence supports.** It calls resolving power "the binding quantity for validation" (L26), while the disconfirming analysis records a counter-instance (Walsh: a decision score separated what accuracy could not, L397–399). It also counts Roelofs' overfitting result as a resolving-power fact, which is a different question.
- **The closing statements echo the commissioner's feasibility expectations almost word for word.** "The protocol's shape is described by the literature; its power at a given sample size is not" (L614–615) closely mirrors the seed. Yet the document keeps standing contradictions on parts of protocol shape: holdout reuse (#6), anytime validity against power (#16) and preregistration value (#17), plus "'Validated' has no common meaning" (L611). "Described" is defensible; agreement with the commissioner should be stated as a finding with that tension noted, not adopted silently.

## 3. Contradictions

**What is done well.** The section exists, states plainly that positions "stand side by side", and uses `incommensurable` with care (#3, #7, #9, #10, #17) instead of forcing `contradicts`. #4 records a `{contested:}` locus without adjudicating it.

**Problems:**
- **Finding 2 explains away contradictions the section declines to resolve.** Cross-facet finding 2 (L84–100) gathers the evidence for contradictions 1, 2, 6 and 9 into one account: "the direction depends on whether the assumed mechanism matches the data". It is marked `{inferred: convergence}`, but it is still resolution-by-explanation of contradictions the section says it will not resolve. It also attributes the Akm-winners result (L90–91: corrected median absolute error 0.65/0.64 against 0.61) to mechanism mismatch. Corrections of that kind usually target coverage or median-unbiasedness, not absolute error. Reporting them as "no better or worse" on absolute error may be selective framing, which a spot-check should confirm. Roelofs (holdout reuse) is not a "correction against naive" case at all.
- **Some entries are not substantive contradictions.** They are a single source's own conditional statements or trade-offs, and they pad the list:
- #8: a core against the exact support, within one source.
- #12: one paper's own smooth vs directionally-differentiable condition.
- #15: within one source.
- #16: a validity/power trade-off within one source.

Consider moving them to a "qualifications" list.
- **No contradiction has a `contradicts` relationship.** That may be accurate, but it is worth confirming it is not avoidance.

## 4. Groundedness (as presented; chains not verifiable from here)

**What is done well:**
- Most arithmetic joins are marked, for example the 5× ratio (L93–94), the Day 2 shifts (L106–109), the 0.05–0.80 bound (L131–133) and the cell-density divergence (L164–166).
- The `extends` markers on "late-stage field" (L110–111) and "minimum reads low" (L506–508) are appropriate.
- The four-handle preprint is disclosed as counting once (L61–66).

**Problems:**
- **Composed conditions in Decision relevance carry no marker or citation.** The preamble (L409–410) says "Conditions are drawn from the sources; where they join sources they are marked." The following are composed criteria with neither:
- L448–451, the dynamics-model condition ("beats the window counts tested … handles categories with no history").
- L452–454, the round-and-record condition. This one has no citation at all and only says "No source read shows this in either direction".
- L459–463, the field retention conditions: "evidence that the window or decay in use is not beaten by values chosen on earlier data".
- L542–543, the rule retention conditions: "the expected-performance and finish orderings not disagreeing materially"; "the pair of leaders stable under joint resampling of cells and shares".
- L600–601, the validation retention condition: "That the probability score orders methods as decision value would".
- L609–611: "Whether a proper score alone can support the word 'validated' … depends on resolving power".

The thresholds ("materially", "close enough") are undefined. This is the main groundedness defect: a groundedness check will read these as source-attested.
- **Citations stretched beyond what the source covers:**
- L518–519: "Those rules define different targets, not better estimates of the same one [rockafellar-cvar-text]". This is a general claim about tail, regret *and* attainment rules attributed to a CVaR text.
- L251–252 (ban scenario): "Delay **and selection** mechanisms were not stable across regime changes" cites two delay sources (Höhle, Sangari). As far as the text shows, nothing supports the selection half.
- L465–466: "The count is one of the baselines other studies treat as a reference [abousamra]". That source's baseline is a seven-day average in virus data; extending it to a published-list count is unmarked `extends`.
- L241–242: "A probability-of-best computed from point estimates can still favour the noisier option". The phrasing is odd, since probability of best is computed from distributions, and needs checking against Rücker.
- **A composed narrative across two sources.** L261–264 (field-shift scenario): "One week after a deck dominated two events its Day 1 share fell from 34.3% to 23.8% while a counter-deck rose from 8.2% to 24.5%" cites two event reports [1108][1110]. The "one week after … dominated two events" story may be composed across them without a marker.
- **Specialists named as provenance.** "computed by the encounter specialist" (L107), "by the hygiene specialist" (L585, L612) and "An illustration by the observation specialist" (L131) name analytical-tier briefs as provenance inside `{inferred}` markers. They are not `[handle]` citations, so this is not laundering, but it leans on lens artifacts. Rephrase as the synthesis's own arithmetic on the cited sources.
- **The reading-depth statement is qualitative.** "Most sources" (L56) gives no counts. Limits lists three abstract-depth items plus the "minimax-in-the-field studies"; give a count of sources read in full, read in sections, and read at abstract or snippet depth.

## 5. Recommendations (priority order)

1. **Mark or cite every composed condition in Decision relevance** (L448–454, L459–463, L538–546, L600–612), or reword the preamble at L409–410. Define or drop "materially" and "close enough".
2. **Fix the linear-utility answer (L496–508) and key finding 3.** Add the share × win-rate product and dependence check that the Disconfirming analysis (L383–385) raised, and stop saying "two checks decide the question".
3. **Make the evidence levels consistent** between the tables and Decision relevance (bounds, data-driven sets, nowcast, truncation/survivorship).
4. **Add the missing "what would have to hold" bullets** for sets/scenarios, skill weighting, truncation estimators and presenting without a pick.
5. **Settle how the public repository [1120] is used.** Either carry it as "documented practice" everywhere (Decision relevance "Demonstrated" L428–430, finding 2, finding 4, contradiction 3), or revise the Limits statement.
6. **Restore the separation between finding 2 and the Contradictions section.** Either recast finding 2 as an observation without an explanatory mechanism, or tie the "mechanism" reading explicitly to the contradictions it touches and flag it as `{ambiguous}`. Re-check how the Akm and Roelofs results are framed.
7. **Correct the Kvarven "bears no load" claim** (L770–772), or re-assess Contradiction 1 without it.
8. **Report against each yield hypothesis.** For validation especially, say which alternatives have been shown to detect failures probability scoring misses, and at what level. State whether the document's feasibility conclusions agree with the commissioner's expectations, given contradictions #6, #16 and #17.
9. **Fix the over-extended citations:** Rockafellar (L518–519), the ban-scenario "selection" claim (L251–252), and the Abousamra baseline (L465–466).
10. **Smaller fixes:**
  - Demote #8, #12, #15 and #16 to qualifications.
  - Add disconfirming entries for findings 2, 3 and 9.
  - Extend the local-field, thin-pairing and ban scenarios to the decision rule and validation.
  - Quantify reading depth.
  - Label the maximum-variation content.

## Claims to spot-check against sources

- **L90–91:** Akm-winners median absolute error 0.65/0.64 against 0.61. Check whether the corrections met their own target (coverage or median-unbiasedness).
- **L92, L312:** Roelofs "little to no signs of overfitting" across about 120 competitions, and the exceptions for small test sets.
- **L93–94, L325:** Wolffram "roughly 80%" error removal, and the 5× arithmetic built on it.
- **L105–109:** Day 2 vs Day 1 differences of 17.8, 13.5 and 5.0 percentage points from three event tables.
- **L116–118:** the repository's "~1.2x further apart than reality" and "did not improve the simulation".
- **L159–163:** 10³ samples per profile (Rowland); 1,097 samples at ε = 0.05 (Tuyls); 59% of cells under 5 matches (magicmeta).
- **L241–242:** Rücker on probability of best favouring the noisier option.
- **L251–252:** whether Höhle or Sangari address instability of *selection* mechanisms.
- **L261–264:** 34.3% → 23.8% and 8.2% → 24.5%, the "one week after" framing, and whether one source or two support it.
- **L286–287:** Kvarven "do not substantively improve" (abstract depth).
- **L321–322:** 96.5–98.3% core and 2.1% exact support.
- **L388–390:** "less than a 0.17%" spread across the top four event-win chances.
- **L394–395:** 25,165 games; Brier interval (−0.00265, −0.00062); size of 7.7–19.6% at 40 periods.
- **L442–443:** bound widths of 0.46–0.64 (Manski–Molinari).
- **L513–515:** 0.85, 1.03 and 1.54 SD at k = 3, 4 and 10, and 0.21 at a separation of 2.0, including the erratum's role.
- **L518–519:** whether Rockafellar supports "different targets" for regret and attainment rules.
- **L535–536:** whether dropping the remainder "changed one top recommendation" in HSReplay.
- **L139–141:** HCPE trajectory counts of 900, 400 and 50, and the caveat on the 50-trajectory bound.
