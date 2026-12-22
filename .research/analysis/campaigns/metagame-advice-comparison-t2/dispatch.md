---
intent: calibrate-external
output_kind: [synthesis-brief, questions-list]
consumer: methodology-revisers
verification_rigor: standard   # multi-path walk: lint, adversarial-read, evaluate and spot-check all fire
temporal_contract: re-engage-on-trigger
primitives_extends: []
primitives_opts_out: []
decision_relevance: "One operator decision of a methodology review may change: whether pairwise strength is estimated cell by cell with independent shrinkage toward each unit's overall rate, replaced by a pooled structure (one strength per unit, a non-transitive or low-rank structure, joint unit-and-pilot effects, a partially identified set), or not estimated at pair level at all; and how unobserved cells and interval width are treated. If outside evidence shows a structure extracts pair information at comparable sparsity, replacement is on the table; if such structures need far more data than a table with about 80% empty cells allows, the choice narrows to independent cells against no pair layer."
scope_authority: mixed
analytical_artifact_type: per-campaign-brief
provenance: agent-synthesis
---

# Comparison, tranche 2: estimating pairwise strength from sparse public results

Commissioned by the methodology review whose loop record is
`.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`; the commission packet
is that file's section "Commission packet — methodology-review-deck-rankings-taxonomy-eras/tranche-2
(D1), draft". Domain map used as lens and source index:
`.research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md` (refresh 2).

Declared portion: the decision, the sampled families and baselines, the required
non-recommending "Decision relevance" section, the evidence-level and evidence-feasibility asks.
Emergent portion: the facet decomposition in `decomposition-rationale.md`.

Dials and decomposition confirmed by the operator on 2026-12-20 ("i confirm, let's do it").
Gates required (multi-path walk, standard rigor): lint, adversarial-read, evaluate (isolated),
spot-check.

## Verification record

Required gates (multi-path walk): lint, adversarial-read, evaluate (isolated), spot-check.

| Gate | Assessed input | Result | Corrections | Open |
|---|---|---|---|---|
| lint, specialist briefs | four briefs after bibliography merge | 241, 223, 187, 179 citations; 0 broken, 0 thin (`lint-specialists.txt`) | none | none |
| Checkpoint B | six disagreements and one proposal put to the operator | operator: "yes, please proceed" (2026-12-21) | n/a | none |
| lint, synthesis | `parent.md` after correction 3 | 304 citations; 0 broken, 0 thin; 52 pattern warnings (`lint-parent.txt`) | superlative phrasings reworded | none |
| adversarial-read, round 1 | first composition; 78 source records opened | NEEDS-REVISION: 18 material, 26 minor (`verification-checklist.md`) | correction 1, all items; three source records extended from fetched texts | none |
| adversarial-read, round 2 | correction 1, affected scope | NEEDS-REVISION: 1 material (inherited from a specialist brief and from a round-1 proposed wording), 15 minor (`verification-checklist-round2.md`) | correction 2, all items | none |
| evaluate, round 1 | correction 1 and the seed only; bundle inlined | NEEDS-REVISION: 14 recommendations (`campaign-evaluation.md`) | correction 2, all; drift, history and label error answered by scoping | none |
| evaluate, round 2 | correction 2 and the seed only | APPROVED; 8 minor items (`campaign-evaluation-round2.md`) | correction 3, all | not re-run on correction 3 |
| adversarial-read, round 3 | correction 2, affected scope | NEEDS-REVISION: 1 material introduced by correction 2 (finding 4 narrowed further than the records support), 13 minor (`verification-checklist-round3.md`) | correction 3, all items | **correction 3 has not been re-read** |
| spot-check (lead) | corrections 1 to 3 | three disputed specifics walked to the fetched source texts (pair-rate baseline definition and data sizes; a results table; a passage on unseen compositions); new citations of correction 3 checked against their records; duplicate records compared | records extended; one specialist reading found wrong (baseline described as unshrunk) | specialist briefs are not corrected; three of their statements are superseded by `parent.md` (the unshrunk label, a football interval, three variance estimators) |

Stop rule: two successive revisions each introduced one new material error (rounds 2 and 3), so
the adversarial gate is surfaced to the operator and not looped. State at surfacing: the last
material item is corrected and cited to the records; that correction is unverified by a fresh
read. The gate is not closed.

Correction 4 (2026-12-21), after the review's independent assessor read the findings against the
source records: finding 3 now says that the tested opponent-blind predictor uses both units'
overall rates and a non-chronological match order. Lint after it: 305 citations, 0 broken, 0
thin. It has not been read by a fresh adversarial reader.

Operator decision, 2026-12-21, verbatim "i approve, let's keep going", in answer to a packet
whose first recommendation was to accept the gate on the host's check and not run a fourth
fresh pass. The synthesis is treated as verified with this recorded limit: corrections 3 and 4
were checked by the lead against the source records and, for the claims the review's findings
rest on, by the review's assessor; neither was re-read by a fresh adversarial reader.
