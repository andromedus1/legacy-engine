---
description: Start here next session. Read before designing or building anything on Deck Rankings — the methodology review's findings, what was decided, and the build choices still open.
type: design
kind: planning
status: active
nav_priority: high
updated: 2026-12-22
summary: |
  Entry point to the December 2026 methodology review of Deck Rankings, deck grouping and
  history windows. Round 1 of 5 ended "awaiting change": nine major findings, five design
  items filed, nothing built. The next session reviews the findings and decides what to
  build first.
decisions:
  - "Next session starts by reviewing the findings below and choosing which of the five design items to design and build first; no item is authorised beyond design."
  - "The method, the page and the sealed benchmark artifacts are unchanged by the review. Every remedy goes through feature design and a pull request."
  - "Both published priorities (performance and matchup floor) are kept for now; the field model is retained."
  - "Stated limits accepted without remedy: floor call not checkable against later results (METH-006), player mix (010), results-dependent pairing (011), pre-boundary values (015), uncalibrated boundary detection (016, calibration study deferred)."
  - "Whether the pairing layer improves on a deck's pooled record (METH-009) is unresolved; no design may assume either answer."
  - "The review record in .work/ owns findings, decisions and assessments; this page only points to it."
---

# Deck Rankings methodology review — where it stands and what to decide next

**Next session: review the findings here, then decide what to build first.** Nothing below is
built. Each item is authorised for design only.

The review compared the Deck Rankings method with outside practice and with its own data, over
six decisions: estimator and priors, field model, decision rule, validation, deck grouping and
labelling, and which history counts. An independent assessor (Codex) checked every finding.

- Review record (findings, evidence, decisions quoted verbatim, all assessments):
  `.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`
- Round 1 assessment: `scripts/methodology_review/codex_assessment_7_round1.md`
- Analysis scripts and outputs: `scripts/methodology_review/README.md`
- Research: `.research/analysis/campaigns/metagame-strategy-advice-domain-map/` and
  `metagame-advice-comparison-t1/`, `-t2/`, `-t3/`

## Status

Round 1 of 5 complete. Outcome: awaiting change. Round 2 runs when a remedy is delivered or
new evidence exists.

## Major findings

| Finding | What it says | Where it goes |
|---|---|---|
| METH-001 | The floor value and its named worst opponent are presented more strongly than the evidence allows; many deciding pairings have no matches. | `feature-deck-rankings-call-honesty` |
| METH-002 | The headline performance leader is biased upward by selection and its interval is too narrow for thin decks. | `feature-deck-rankings-call-honesty` |
| METH-005, 008 | The validation panel lacks simple baselines; the matchup model is not shown to beat a deck's overall record; the sealed confirmation covers top-eight online matches only. | `feature-deck-rankings-call-honesty` |
| METH-006 | The floor call cannot be checked against later public results. | Stated limit, accepted |
| METH-013 | The two directions of a pairing do not sum to 100%, and both calls are sensitive to it. | `feature-deck-rankings-reciprocal-pairings` |
| METH-014 | The floor pick exists as a candidate only because of fallback-pile labels, and the page does not show it. | `feature-deck-rankings-fallback-label-disclosure` |
| METH-017 | History the ban policy excludes from direct evidence still reaches the page through priors, and changes the floor pick. | `feature-deck-rankings-excluded-history-in-priors` |
| METH-018 | The same event published under two URLs is counted twice; counting it once reverses the comparison the page cites for its prior strength. | `feature-deck-rankings-evaluation-event-identity` |

None of these shows that a specific replacement picks better decks. They show where the page
claims more than its evidence supports, or where a call depends on a choice the page hides.

## Decisions for the next session

1. **Order of work.** The five items overlap: four touch the floor call, and the duplicate-event
   fix feeds evidence counts in two others. Suggested order: event identity (smallest, others
   depend on clean counts), call honesty, fallback-label disclosure, excluded history,
   reciprocal pairings.
2. **Intent for METH-017.** Should ban-exposure matches be allowed to inform a prior? This is
   the first step of `feature-deck-rankings-excluded-history-in-priors` and must cover both
   pairing rows and overall-record contributors.
3. **Whether to fix duplicate events at ingestion first.** The parked bug
   `bug-mtgo-event-url-alias-duplicates` would make the evaluation fix simpler.
4. **Housekeeping to accept or schedule:** the scheduled refresh status has been stale since
   2026-10-09 with nine release candidates pending; one family is missing from the research
   map (correcting downstream numbers for label error); sources the research could not fetch
   are listed in each campaign's `acquisitions.md` and are not yet in the acquisition queue.

## Not decided by the review

- Which estimator to use for reciprocal pairings: needs a comparison declared before fresh
  outcomes are scored.
- Whether to keep the pairing layer at all (METH-009).
- Any change to deck grouping, the classifier or candidacy rules.
