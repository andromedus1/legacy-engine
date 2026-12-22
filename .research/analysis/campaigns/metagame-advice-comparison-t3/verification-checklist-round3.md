---
provenance: agent-synthesis
updated: 2026-12-22
---

# Verification checklist, round 3: correction 2

This round re-reads the scope that correction 2 changed:
- `parent.md`, as of 2026-12-22 08:22
- the `## Corrections` notes and edited passages in the four specialist briefs

Line numbers refer to the current files.

`discipline-sha256: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae`

No attestation has changed since round 1: the latest modification is 2026-12-21 21:31. The figures below are therefore checked against my round-1 and round-2 reads of the same files.

This round I opened one attestation, `mac3-bound-zhang-keegan-psi`, by searching it for a quotation.

**Verdict: APPROVED.** The parent synthesis has no material items. There are 9 minor items: 4 in `parent.md` and 5 in the briefs.

---

## Part 1. Status of the open items

| Item | Status | Evidence |
|---|---|---|
| R2-1 | resolved | L84 and L165 now say "demonstrated". L172 now says "demonstrated", and notes that an independent study found the expanding window most often best (3302). L126 notes Tian's independent comparison. |
| R2-2 | resolved | The unsupported sentence is gone from contradiction 7 (L184). |
| R2-3 | resolved | L213 now gives one-step 0.1%, bias-adjusted 3.5% and modal 22.5%. It says draws not conditioned on the analysis variables had 29.9%, which matches nPCD in 3006. |
| R2-4 | resolved | L135 gives 1.014 to 1.032 with no break, and 1.020 to 1.034 with variance only. This matches 3301 experiments 1 and 7. L172 and L225 say 1.4% to 3.2%. |
| R2-5 | resolved | L194 adds ARI 0.88 and NMI 0.95 from 3111. It adds 36 of 44 from 501, with its marker. |
| R2 minor 1 | resolved | L135 now names the marginal coefficient. See new item 2 for a dropped sample-size qualifier. |
| R2 minor 2 | resolved | L223 |
| R2 minor 3 | resolved | L141 and L171 |
| R2 minor 4 | resolved | L119 and L197 |
| R2 minor 5 / round-1 item 31 | resolved | L119 no longer says which series set Table 2 was computed on. The record cannot settle that question, and the current wording does not overstate it. |
| R2 minor 6 / round-1 item 39 | resolved | Both lists are complete: 6 records at abstract depth, 18 for selected sections, and the summary matches. See new item 4 for the list heading. |
| R2 minor 7 | resolved in `parent.md` | L181 says `qualifies`. The boundaries brief still says `tension` (new item 6). |
| R2 minor 8 | resolved | L186 says `qualifies`, citing 3112 with its marker. The record's introduction supports this reading. |
| R2 minor 9 | resolved | L233 matches 3315: known weights, with the second moment bounded. |
| R2 minor 10 | resolved | L26, L115, L169 and L231 |
| R2 minor 11 | resolved | L41 |
| R2 minor 12 | resolved | L126 |
| R2 minor 13 | partly resolved | All four briefs now carry a dated Corrections note. Several superseded passages are still in the body text (new items 5 to 8). |
| R2 minor 14 | resolved | L72 |

---

## Part 2. Sentences changed by correction 2, checked against the records

- **Level tags.**
  - Finding 4 (L84): demonstrated, because each group tested its own method. Correct.
  - Finding 7 (L126): Tian (3207) compares WMLE, Bong et al.'s estimator, with static estimates. That is an independent comparison. Hännikäinen (3302) is independent of Pesaran and Timmermann. Correct.
  - Table rows L165, L172 and L169: consistent with the definitions at L43.
- **Membership evidence (L213).** The figures match 3006 Table 5 at poor entropy. "Random draws of the class that do not condition on the analysis variables" correctly describes nPCD as the record defines it.
- **Relative errors (L135).** "1.014 to 1.032 when nothing broke, and 1.020 to 1.034 when only the error scale rose" is correct as a range over the three panel-A columns. See new item 1 on how the sentence names those columns.
- **Finding-3 disconfirming bullet (L194).** Correct against 3111 and 501.
- **"Modified power prior" (L141, L171).** The name and the figures 0.076 and 0.102 match 3314.
- **Depth lists (L18–20, L49–51).** The counts are right and the members are right. See new item 4.
- **Contradictions 4 and 9.** The relationship types fit the positions that are now stated.
- **Cortes condition (L233).** Correct.
- **The `{ambiguous}` marker (L54).** Using the marker fits the case. Its claim that no figure here depends on the experiment count is slightly too broad (new item 3).

The synthesis still recommends nothing, and its contradictions are still left unresolved. Correction 2 introduced no new unmarked compositions in `parent.md`.

---

## Part 3. New minor items

### In `parent.md`

**1.** L135 says pooled and cross-validated windows scored "about 0.74 … 1.014 to 1.032 … 1.020 to 1.034".
- 3301 panel A has three columns: cross-validation, weighted average and pooled.
- 1.014 (no break), 1.020 (variance up) and 0.744 are weighted-average values.
- The cross-validation and pooled columns alone give 1.030 to 1.032 and 1.030 to 1.034.

Proposed: write "cross-validated, weighted-average and pooled windows", or narrow the ranges to the two named columns.

**2.** L135 says that in four other two-break experiments a cross-validated or pooled window was best. 3206 says the best method "at sample size 100" in experiments 9–12 was the cross-validated or pooled window with an unknown break date.

Proposed: add "at sample size 100".

**3.** L54 attaches `{ambiguous: … no figure used here depends on it}`. However, L135's "four other two-break experiments" and "two breaks in the marginal coefficient" depend on 3206's sixteen-experiment account, which 3301's eight-experiment account does not contain.

Proposed: "the two-break statements at finding 7 rest on the sixteen-experiment record [3206] only".

**4.** The L50 heading says "Read for selected sections (design and results, not method or theory)". That is wrong for three of the eighteen records:
- 3111: results sections not read
- 3011: results tables not read; only the abstract and conclusion are recorded
- 3010: results of the tuned method not read

The cited specifics for all three come from sections that were read, so no claim is affected.

Proposed: "Read for selected sections (named in each record)".

### In the specialist briefs

These are not material to `parent.md`, which supersedes the briefs. They do bear on the discipline §8 rule that a correction is only discharged once it is reflected in the artifact it corrects.

**5.** `borrowing-and-drift.md`, L115 and L116. The passages still say "Spans differ (up to 72 years against one season)" and "the expanding window usually best". The brief's own Corrections note (L187) states the opposite on both points.

Proposed: correct the two passages in place: "up to 110 years" and "most often best (52 of 108)".

**6.** `boundaries.md` L78. Contradiction 1 still ends "Relationship: `tension` …", while the brief's Corrections note (L163) says it is now a qualification.

Proposed: change the label to `qualifies`.

**7.** `boundaries.md` L22 still says "The study that treats patches as an exogenous mechanism says players' behaviour changes 'in order to remain competitive' [mac3-bound-zhang-keegan-psi]{3209}".
- That description is the one the Corrections note says is superseded.
- The quotation "in order to remain competitive" is not in the 3209 record. I searched the file to confirm.
- This makes it a third quotation in the briefs with no attestation behind it. It predates correction 2, and `parent.md` does not use it.

Proposed: re-check the source and, if the passage is there, add it to 3209. Otherwise remove the quotation and the exogeneity wording from L22.

**8.** `unit-membership.md`:
- The Corrections note (L204) refers to statements that a three-step method stayed "at or below 3.5%". No such statement remains in the brief.
- The unsupported statement that does remain is at L115: "one-step and bias-adjusted three-step estimates were within a few percent bias of each other at all separations". 3006 records the bias-adjusted figure only at poor separation.
- The note's phrase "hold at poor class separation only" also implies a failure at other separations, which the record does not show.

Proposed: L115 "… at poor separation (0.1% and 3.5%); other separations are not recorded for the adjusted method". Note: "are recorded at poor class separation only".

**9.** `borrowing-and-drift.md` L62 says MAP "kept type I error at 0.030 to 0.048 in the three scenarios recorded while borrowing less as heterogeneity grew". The record has no statement about the amount borrowed. MAP's power gain over current data does shrink in the record: 0.066, 0.046 and 0.012 for scenarios 1, 5 and 6. So "borrowing less" is a fair reading, but it is not marked as one.

Proposed: mark it `{inferred: from the shrinking power gain over current data}`, or cite the figures directly.

---

## Part 4. New material errors from correction 2

None in `parent.md`.

Items 5 to 8 show the briefs' correction is incomplete. Item 7 is an unattested quotation that predates correction 2 and is outside the parent's chain. None of the four changes what the synthesis asserts.
