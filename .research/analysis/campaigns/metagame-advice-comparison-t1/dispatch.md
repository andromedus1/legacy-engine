---
intent: calibrate-external
output_kind: [synthesis-brief, questions-list]
consumer: methodology-revisers
verification_rigor: standard   # multi-path walk: lint, adversarial-read, evaluate and spot-check all fire
temporal_contract: re-engage-on-trigger
primitives_extends: []
primitives_opts_out: []
decision_relevance: "Three operator decisions of a methodology review may change: how the field is modelled (if result-dependent or delayed publication materially distorts a field built from published lists and a correction or bound is workable with public data); which decision rule is used (if ranking by point estimates is optimistic in a way another rule handles better for a one-event choice); and what the validation protocol must score (if decision-level evaluation, ranking validation, risk-coverage reporting, vintage reconstruction or overfitting accounting detect failures that probability scoring at rolling origins cannot)."
scope_authority: mixed
analytical_artifact_type: per-campaign-brief
provenance: agent-synthesis
---

# Comparison, tranche 1: field model, decision rule and validation for strategy advice from sparse public results

Commissioned by the methodology review whose loop record is
`.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`; the commission packet
is that file's section "Commission packet — methodology-review-deck-rankings-taxonomy-eras/tranche-1
(D2, D3, D4)". Domain map used as lens and source index:
`.research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md` (refresh 2).

Declared portion: the three decisions, the sampled families and baselines, the required
non-recommending "Decision relevance" section, and the evidence-level and evidence-feasibility
asks. Emergent portion: the facet decomposition in `decomposition-rationale.md`.

Dials confirmed by the operator on 2026-12-19; depth research authorised on 2026-12-20; the
decomposition confirmed on 2026-12-20.

## Verification record (tranche 1 synthesis)

Dates are UTC (2026-12-20); the machine's local date was 2026-12-19, which a hook writes into
frontmatter `updated:` fields.

Gates required (multi-path walk, standard rigor): lint, adversarial-read, evaluate (isolated),
spot-check.

| Round | Assessed input | Lint | Adversarial read | Isolated evaluation | Correction applied |
|---|---|---|---|---|---|
| 1 | `parent.md` as first composed | 330 citations, 0 broken, 0 thin | NEEDS-REVISION (`verification-checklist.md`) | NEEDS-REVISION (`campaign-evaluation.md`) | correction 1 |
| 2 | after correction 1 | 364, 0, 0 | NEEDS-REVISION: first-round items resolved; two medium items in new passages (`verification-checklist-round2.md`) | NEEDS-REVISION: seven material items in new passages (`campaign-evaluation-round2.md`) | correction 2 |
| 3 | after correction 2 | 373, 0, 0 | APPROVED, eight minor items (`verification-checklist-round3.md`) | NEEDS-REVISION: two material sentences, ten minor items (`campaign-evaluation-round3.md`) | correction 3 |
| 4 | after correction 3 | 377, 0, 0 | not re-run | NEEDS-REVISION: one material point (trial count listed among failures a score cannot reveal), seven minor items (`campaign-evaluation-round4.md`) | correction 4 |
| after correction 4 | current `parent.md` | 378, 0, 0 | not re-run | not re-run | |

- Discipline: adversarial readers by read handshake (hash echoed and matched each round);
  evaluators with the bundle inlined verbatim, reading only `parent.md` and the seed. The seed
  given to the round 1 and round 2 evaluators omitted the commissioned decision-rule
  hypothesis; round 3's seed restored it.
- Lead spot-check: about 80 figures and quotations checked against source records before
  round 1 (one unrecorded quotation found and removed); every quotation introduced by
  corrections 1 and 2 checked against its record; pattern flags reviewed as false positives.
- Specialist briefs corrected where they originated an error (`observation-process`,
  `choice-under-estimate-error`, `encounter-and-dynamics`, `decision-level-validation`), each
  with a revisions note. `acquisitions.md` rewritten after round 1.
- **Gate closed by operator decision, with a limitation.** The isolated evaluation never
  returned APPROVED (rounds 1 to 4 all NEEDS-REVISION; material items 7, 7, 2, 1). After round
  3 the stop rule was met and the choice was put to the operator, who answered on 2026-12-20
  UTC: "accept on your check. run one more isolated eval, then continue". The lead checked
  correction 3's changed passages against their source records (bound widths, the cut
  comparison, the posterior-mean result, the publication quotation; all matched). Round 4 then
  found one material point, which correction 4 fixed, with the cited figure checked against
  its record; seven minor items are listed in the synthesis's revisions log as known and
  unfixed. Correction 4 has not been evaluated.
- `verification_status` in `parent.md` is `attested` on that basis. All four evaluators agreed
  the synthesis recommends nothing, leaves contradictions standing, and that its arithmetic
  and linear-utility answer are correct.
