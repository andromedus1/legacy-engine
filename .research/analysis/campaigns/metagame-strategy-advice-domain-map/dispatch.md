---
intent: survey-landscape
output_kind: [landscape-brief, vocab-capture]
consumer: methodology-revisers
verification_rigor: standard   # multi-path walk: lint, adversarial-read, evaluate and spot-check all fire (reachability)
temporal_contract: re-engage-on-trigger
primitives_extends: []
primitives_opts_out: []
decision_relevance: "The landscape is the alternative space from which a methodology review draws its comparison sample for six decisions (pairwise-strength estimator and priors; field model; decision rule; validation protocol; unit of analysis; admissible history). A family absent from it cannot be sampled, so a missing family could leave any of those decisions unchallenged."
scope_authority: mixed
analytical_artifact_type: per-campaign-brief
---

# Domain map: advising a strategy choice from sparse public head-to-head results in a changing metagame

Seed: from public, incomplete, sparse head-to-head tournament results of a competitive game whose
player-chosen strategies form a changing metagame, advise a competitor which strategy to bring to
an upcoming event.

Jobs mapped: group entries into units of analysis; estimate current and upcoming field
composition; estimate pairwise strength from small samples; decide which history remains valid
after rule changes; turn field and pairwise estimates into a choice under uncertainty; validate
that advice holds on later results.

Declared portion (pre-registered): the six jobs, the domain-map section shape, the map scope
(most important genuinely different families per job) and the requirement for independent
search routes beyond card-game vocabulary. Emergent portion: the facet decomposition, recorded
in `decomposition-rationale.md` once confirmed.

Dials confirmed by the operator on 2026-12-19.

## Verification record

Assessed output: `parent.md` as corrected twice on 2026-12-19 (see its Revisions section).
Resolved rigor: standard; the walk is multi-path, so all four gates were required.

| Gate | Scope and inputs | Result | Evidence |
|---|---|---|---|
| lint | five specialist briefs before the cross-join; `parent.md` after each correction | no high findings; final run 183 citations, 0 broken, 0 thin, 17 pattern flags judged false positives; reduced-depth attestations noted throughout | `lint-parent.txt` |
| adversarial-read | parent, briefs, attestations, lint, rationale | NEEDS-REVISION (27 findings, one high) then NEEDS-REVISION on re-check 1 (10 small items) then APPROVED on re-check 2 | `verification-checklist.md` |
| evaluate | parent and seed only, isolated | NEEDS-REVISION (18 findings, three high) then APPROVED on re-evaluation 1 with residual items, which correction 2 addressed; correction 2 itself was spot-checked by the adversarial reader, not re-evaluated in isolation | `campaign-evaluation.md` |
| spot-check | lead, sampled load-bearing claims against attestations after correction 2 | no discrepancy in the sample; two low wording items from re-check 2 applied afterwards | this record |

Checkpoint B was surfaced and proceeded without a separate operator turn: the specialist
contradictions are field-level disputes inside single facets, recorded side by side in the
parent's Contradictions section; none required an operator choice before the cross-join.

Standing limits: every source was read at abstract, extract or search-result depth; acquisition
escalation beyond the first fetch tool was not attempted (`acquisitions.md`); all specialists and
verifiers ran on one model family. Queue promotion of acquisition candidates has not been proposed
to the operator yet.

## Refresh 1 (2026-12-20)

Trigger: an independent cross-model completeness challenge (recorded by the consuming review)
named families absent from the map. Registration unchanged except: change mode refresh,
`input_state: ard-native`, prior artifact `parent-v1.md` used as lens and never cited. Three
specialist dispatches for the named gaps: `gap-observation-field`, `gap-pilot-history-units`,
`gap-choice-validation` (bibliography blocks 600-699, 700-799, 800-899). Checkpoint A for the
refresh was not a separate operator turn: the facets were the challenge's named gaps, grouped by
job. Checkpoint B: contradictions inside the refresh briefs are carried side by side in the
parent.

Verification of the delta (the first-pass entries are grandfathered, as recorded in the
parent's `refresh_verification`):

| Gate | Result | Evidence |
|---|---|---|
| lint | three refresh briefs: no high findings; parent final run 276 citations, 0 broken, 0 thin, pattern flags judged false positives | `lint-parent.txt` |
| adversarial-read | NEEDS-REVISION (five medium findings) then APPROVED after correction 3, with five low items applied as correction 4 | `verification-checklist.md` |
| evaluate | NEEDS-REVISION (minor, sixteen items) on the refreshed text; its items were applied in correction 3 and that text was re-checked by the adversarial reader, not re-evaluated in isolation | `campaign-evaluation.md` |
| spot-check | lead: counts recomputed from the tables (85 entries, 26 with a game-data application); correction 4 edits are wording changes inside attested content | this record |

Standing limits: refresh sources were read in part from extracted text; the refresh investigated
named candidates and did not search afresh for further families; several candidates were found
only as analogues and are labelled partly found; all specialists and verifiers ran on one model
family.

## Refresh 2 (2026-12-20)

Trigger: a second cross-model completeness challenge left four candidate principles bearing on
the consuming review's decisions; the operator ordered a small refresh. One delegated specialist
(`gap-refresh2`, bibliography block 900-949). Its nine attestations lacked section headings and
were restructured by the lead (headings only, no content change) to clear the lint's
thin-attestation check.

| Gate | Result | Evidence |
|---|---|---|
| lint | brief and parent: 0 broken, 0 thin; parent final run 289 citations | `lint-parent.txt` |
| adversarial-read | fresh reader on the delta: NEEDS-REVISION (two medium) then APPROVED after correction 5; five low items, four applied | `verification-checklist.md` |
| evaluate | fresh isolated evaluator on the whole text: NEEDS-REVISION (light), applied in correction 5; not re-run after it. Its dispatch carried a condensed statement of the discipline, not the verbatim bundle; recorded as a deviation from the orchestrator's dispatch rule | `campaign-evaluation-refresh2.md` |
| spot-check | lead: restored caveats checked against attestations 900, 901, 905, 907, 908; counts recomputed (89 entries, 26 with a game-data application, ten partly found) | this record |

Open low item left unapplied: the tension inside source 900 is not in the Contradictions table.
Acquisition candidates have not been proposed to the operator for queue promotion.
