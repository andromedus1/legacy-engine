# MR-DRTE — Independent tranche 1 assessment
**2026-12-20 · D2, D3, D4 · Baseline `2ba217a`**

Step-4 pre-packet assessment. No round counted, no exit determination, no authorized remedies.

## Finding statuses

| Finding | Status | Severity |
|---|---|---|
| METH-001 | Supported, with qualifications | Major |
| METH-002 | Uncertain, needs evidence | Non-major |
| METH-003 | Supported | Operator question |
| METH-004 | Supported for performance sensitivity only | Non-major |
| METH-005 | Supported in part, materially misstates existing evidence | Major, narrowed |
| METH-006 | Supported | Major |
| METH-007 | Supported, with qualifications | Minor |
| OBS-001 | Withdrawn as stated | Incidental |
| OBS-002 | Supported | Incidental |
| Retention note | Supported under current model assumptions | No finding |

## Evidence and corrections

**METH-001 — Floor reliability.** `rank_matchup_rows` and the runbook establish the stated minimum rule. The publisher additionally excludes inactive labels and requires observed candidate presence. No direct support is required in the deciding cell.

Independently recomputed from all 85 eligible page rows:

- 4c (no Red) Midrange leads at 0.475267, three lists, 65 summed nonmirror matches, Cradle Control n=0, fitted prior strength 15.
- Six of eight highest floors have deciding n=0. Overall, 25/85 have n=0 and 36/85 have n<5.
- Spearman correlations with match volume are −0.3075 for floor and +0.1165 for performance. Floor versus empty-cell count is +0.3425. List medians reproduce 9, 62 and 28.
- Of 22,015 cells, 80.66% have n=0, 91.87% have n<5 and 2.57% have n≥20.

**Strongest omitted evidence:** All four Pareto candidates have prior-only deciding cells. Every eligible row shares the same 174 missing Beta(1,1) opponents, representing just 5.11% of field mass. Those draws alone predict a minimum interval of approximately 0.000145–0.02098, explaining nearly the entire reported interval. This is a structural consequence of the missing-cell model and opponent count.

The template correctly distinguishes the named pairing interval from the drawn minimum. Correlation establishes association, without establishing that low volume causes worse actual choices. Major severity follows from the threat to identifying a realistic worst pairing. Research supports the minimum-versus-expectation distinction. **R2 is a known-truth simulation**, whereas the proposed historical replay cannot observe the true minimum.

**METH-002 — Selected maximum.** Necro Storm reproduces at 0.574983, interval 0.534975–0.612931, 26 lists, 125 matches, 0.2676% share and 0.014174 lead. The template exposes estimates through tables and the map, without a dedicated current-leader headline.

Smith–Winkler and the fitted-prior qualifications in contradiction 4 support investigating optimism. They do not establish bias in this posterior ranking. The selected deck's later outcomes also reflect pilot selection, opponent mix and field movement. Keep non-major. Combine the historical ledger with METH-006, retaining R1 as a distinct simulation.

**METH-003 — Objective.** VISION, SPEC and the runbook explicitly establish two independent priorities and Pareto tradeoffs. The unresolved question is the competitor's payoff and priority between them. The Worlds practitioner simulation supports differing orderings, although its author considered the leading finish differences inconclusive. Include an explicit option to retain both objectives without assigning a single utility. No defect established.

**METH-004 — Field sensitivity.** Confirmed 2,196/10,164 league lists, all recorded 5-0, representing 21.61% by count and 19.06% by weight. No transition pseudo-lists apply here.

Reconstructing 28-day shares from dated observations matches the published shares within \(10^{-16}\). Page cells omit mirrors. Restoring structural 0.5 mirrors reproduces performance within \(1.2\times10^{-16}\). The reweighting is exact for fixed cells and global eligibility.

| Alternative | Total variation | Maximum absolute performance change |
|---|---:|---:|
| No leagues | 4.33% | .00406 |
| MTGO | 9.66% | .00668 |
| Paper | 8.69% | .00601 |
| MTGO without leagues | 12.85% | .00842 |
| 14 days | 5.03% | .00312 |
| 56 days | 3.65% | .00269 |
| Uniform | 8.16% | .00607 |

Necro Storm remains first throughout, with nine or ten top-ten survivors. The 110-fold diagnostic reproduces 4.38068, 4.38963, 4.40137 and 4.42024.

Important corrections:

- MTGO without leagues changes the floor leader to Creative combo, whose floor increases from .36486 to .47971. The Pareto frontier shrinks from four to two.
- The reported 95.6% and 55.6% coverage figures are equal-event averages. Entrant-weighted coverage is 97.37% and 70.81%.
- Research requires stronger evidence for retention as a field forecast. These scenarios establish limited performance sensitivity on one date. Publication selection and encountered opponents matter even for mean match performance. F1 need not depend on a finish objective. F2 feasibility is unestablished because `rounds` stores match indices without explicit round numbers.

**METH-005 — Validation resolution.** Independently joined frozen source rounds to deck labels, applied recorded quarantine exclusions and rescored all four frozen methods at all six origins. Scores reproduce.

| Phase | Weight | Scale 1 log loss / Brier | Scale 2 log loss / Brier |
|---|---:|---|---|
| Development | 347.5 | .696988 / .251759 | .690337 / .248590 |
| Confirmation | 92 | .685469 / .246262 | .686405 / .246695 |
| Constant 50% | — | .693147 / .250000 | — |

**The draft incorrectly claims there are no difference intervals.** `_phase_evidence` and the sealed summaries report equal-event paired bootstrap intervals. Scale 2 minus scale 1 yields development −.00833 [−.01437, −.00248] across 32 events and confirmation +.00079 [−.00609, +.00780] across 14.

The draft's blanket inability-to-distinguish claim is withdrawn. Major uncertainty remains around confirmation resolution and generalization, especially given the source restriction below. The page omits these intervals and the served comparison lacks a constant or marginal baseline. Research supports investigating power, without invalidating this bootstrap specifically. V2 requires dependence-aware simulation.

**METH-006 — Decision validation.** Supported. The evaluator retains complete eligible orders and named-floor follow-up for every method, beyond the page's change counts. Nevertheless, scale 1's named floor leader had **zero observed deciding pairings across six origins**. Only five of 48 top-eight named pairings had follow-up, each exactly one match. Performance leaders had 0, 3, 3, 2, 0 and 3 decisive nonmirror matches respectively.

The suggested replay is severely constrained before any comparison begins. Report unavailable outcomes and coverage explicitly. Comparing against the worst later observed pairing introduces another minimum-selection effect. Research supports these feasibility questions without proving that proper scoring chose poorly. Merge replay work across 001/002/006, preserving separate findings.

**METH-007 — Trial accounting.** The operator-supplied scale-2 selection is sealed before confirmation. The runbook explicitly uses confirmation in retaining scale 1. No evidence establishes repeated adaptive access. Contradiction 6 supports caution, while contradiction 17 compares different outcomes. Trial history matters for development claims. Correction 4 properly distinguishes a genuinely untouched confirmation. Minor fits.

**OBS-001.** Aluren exists in legacy metadata and its quartile ordering is correctly described. The publisher replaces `report_utility.practical_call` with Necro Storm, which the refresh workflow preferentially consumes. Stored scheduled status actually says ReaShow. The template renders neither legacy recommendation. Withdraw the claimed current third operational call.

**OBS-002.** Confirmed corpus through November 29 and stale scheduled evidence dated October 9. Legality unavailable, nine release candidates pending.

**Retention note.** Supported in expectation under independent, correctly centered conditional draws. Finite Monte Carlo draws need not agree exactly. Shared real-world data dependence remains outside that conclusion.

## New major finding — Confirmation population mismatch

**D2/D4, supported.** The frozen confirmation source contains 98 matches across 14 MTGO events. All 196 player appearances belong to standings ranks 1–8. The current database contains 1,745 raw rounds across 37 events for those same dates, including MTGmelee and Topdeck.

Consequently, confirmation provides evidence for a highly selected population. Its generalization to the published field is decision-blocking uncertainty. Distinguish reproducing the sealed study from a newly authorized, separately identified expanded-outcome analysis. The latter cannot restore historical availability.

## Coverage and limits

Compared against the refreshed map, including specialist briefs:

- **D2:** C1–C5, C8–C9, C11, C13–C15, C17.
- **D3:** D1–D2, D4–D9, D11, D14–D16, D18–D19. D19 has thin, indirect evidence.
- **D4:** V1–V5, V7–V12, V14–V17.

Approved sample exclusions cover C7, D3, D13 under public-data constraints and D10/D12 outside the competitor job. Unexamined or held for feasibility are C10, C12, C16, D20, V6 and V13. No separate operator disposition of those families is inferred.

The isolated research evaluation never approved the synthesis. Operator acceptance followed the lead check and fourth evaluation, with correction 4 unevaluated and seven known minor items.

No finding decisions or changes authorized. No remedies to verify. No files changed. External claims were checked against local attestations only. Actual selection bias, prospective performance and historical access counts remain unverified. The task-specific prohibition on invoking peeragent prevented inbox checks.