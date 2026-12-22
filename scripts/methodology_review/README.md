# Methodology review analyses, Deck Rankings (2026-12-20)

Read-only analyses run for methodology review `methodology-review-deck-rankings-taxonomy-eras`.
The review record, with results, three independent assessments and the operator's decisions, is
`.work/active/features/methodology-review-deck-rankings-taxonomy-eras.md`. The design item that
cites this evidence is `.work/active/features/feature-deck-rankings-call-honesty.md`.

These are records of what was run, not maintained tools. The scripts are kept exactly as run and
still point at the session scratch folder; to rerun one, change those paths to the local copies
listed below.

| Path | What it is |
|---|---|
| `first_pass/expanded_eval.py`, `expanded_eval.json` | Frozen served-model predictions scored against the round records held on 2026-12-20, with constant and row-marginal references. |
| `first_pass/simulate.py`, `sim.json`, `show.py` | First known-truth simulation. It approximates the served estimator; its floor conclusions and its reference scenario were withdrawn after assessment. Kept for the record. |
| `second_pass/run_real.py` | Runs the production projection on a database; reproduces the published page. |
| `second_pass/worker.py` | One replicate: rewrites match results from a known truth and runs the production projection. |
| `second_pass/aggregate.py`, `aggregate.json` | Decision rules scored over 97 replicates. |
| `second_pass/gradient.py`, `gradient.json` | Relation between a deck's list volume and its strength, from match records. |
| `second_pass/expanded_eval2.py`, `expanded_eval2.json`, `power.py`, `power.json` | Opponent-independent baseline and resolving power. |
| `codex_assessment_*.md` | The three independent assessor reports, verbatim. |

Large inputs and per-replicate outputs are local only (`data/` is not tracked):
`data/benchmarks/methodology-review-deck-rankings-2026-12-20/` holds the database snapshot the
analyses read, the published page's data object, and `replicates/` (97 files).

## tranche2/

Read-only measurements for the tranche 2 (D1) findings, run 2026-12-21 on the 2026-12-20
snapshot through the project's own inputs.

- `shape2.py`, `shape.json`: shape of the deck-against-opponent table (empty and thin pairings,
  field weight on them, connectivity, closed three-deck sets).
- `weight.py`, `weight.json`: how much of each deck's performance number comes from pairing data
  against priors, and how closely it tracks the shrunk overall record.
- `served.py`, `served.json`: the same measurements on the cells and field shares the page
  actually serves, plus the reciprocity check. These supersede `shape2.py` and `weight.py`,
  which measured the legacy ledger and are kept only as run.
- `../codex_assessment_4_tranche2_drafts.md`: the independent assessment that found the error.

- `ablation.py`, `ablation.json`: six predictions built from the same frozen cells (served,
  reconciled, direct-evidence-ablated, pooled record, two-deck strength, constant) scored on the
  same later matches at the six benchmark origins. Takes the snapshot path and an output path.
- `../codex_assessment_5_pairing_ablation.md`: the independent assessment of that analysis.

## tranche 3

- `tranche3_shape.py`, `tranche3_shape.json`: where each served cell gets its evidence, how
  many serve a pre-boundary value, and their weight in field and floor. Kept as run; its source
  totals include 85 cells facing a non-candidate opponent and its "window start differs" count
  is a bug (see the review record's adjudication).
- `tranche3_gaps.py`, `tranche3_gaps.json`: how many served pre-boundary values rest on pairing
  history inside localized-ban exposure gaps (host reproduction of the assessor's counts).
- `codex_assessment_6_tranche3_drafts.md`: the independent assessment.


- `tranche3_label_kinds.py`, `tranche3_label_kinds.json`: re-runs the classifier read-only to recover how each list's label was reached (rule, variant, conflict, fallback pile, unknown). Per-list output is local only (`label-kinds.json` beside the snapshot).
- `tranche3_labels.py`, `tranche3_labels.json`: METH-014 label and grouping sensitivity (authorised 2026-12-22). 49 scenarios, each a relabelled throwaway copy of the snapshot re-run through the served pipeline; reports whether either call changes. Usage: `tranche3_labels.py <scratch-dir> [workers]`.
- `codex_assessment_7_round1.md`: round 1 whole-charter assessment (2026-12-22). Note its correction: the label scenarios keep stored boundaries; they do not re-run boundary detection.
