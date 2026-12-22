---
description: "Isolated evaluator verdict on the tranche-3 comparison synthesis (units of analysis and admissible history). Read before revising parent.md or before relying on its key findings."
type: brief
kind: research
content_type: campaign-evaluation
slug: metagame-advice-comparison-t3
provenance: agent-evaluation
verdict: NEEDS-REVISION
updated: 2026-12-22
summary: |
  Isolated evaluation of parent.md against the engagement seed, read with no access to specialist
  briefs, attestations or decomposition rationale. The synthesis is coherent, non-recommending and
  candid about the absence of game-domain measurements, but it defines evidence levels without
  applying them, breaks its own reduced-depth marking convention, overstates one key finding, backs
  several factual source claims with specialist-brief pointers instead of source handles, and leaves
  its contradictions untyped. Verdict NEEDS-REVISION.
---

# Campaign evaluation: metagame-advice-comparison-t3

Evaluated artifact: `parent.md` in this campaign directory. Inputs read: the inlined discipline
bundle, the evaluator role brief, the engagement seed, and `parent.md`. No specialist brief,
attestation, reference or decomposition rationale was opened. Where resolving a question would have
required one, the question is recorded below as a groundedness concern instead.

## 1. Coverage

The seed asks for six things. How each was handled:

| Seed requirement | Status | Notes |
|---|---|---|
| (a) grouping and labelling vs one hard expert-anchored label per list | Covered | Findings 2–4, the approaches table and Decision relevance › Units. Embedding-based grouping, concept-first definition and the residual "fits no unit" group are acknowledged as unsourced (Limits; Question 11). |
| (b) admissible history vs hard per-unit cuts at declared and detected boundaries, earlier evidence only through a prior | Covered | Findings 5–8 and 10, Decision relevance › History. The "only through a prior" clause is handled in finding 8 with an `{inferred}` marker and in the retention conditions. |
| Non-recommending | Met, with framing slips | There are no recommendations. A few headings carry evaluative weight (see Groundedness). |
| **Report evidence by level** | **Largely unmet** | Four levels are defined (line 43): designed/advocated, documented, demonstrated, independently measured. They are applied only twice ("Documented practice" in finding 5; "authors independent of the methods" in finding 8). The approaches table has a "Strongest evidence read" column but no level column, and no finding assigns levels. A reader cannot tell which results the proposers showed (for example the block, fusion, change-point and Gaussian-process papers seem to be the proposers' own evaluations) and which someone else measured. |
| Disconfirming cases and contradictions side by side | Met | There is a `## Contradictions` section with 9 entries, plus `## Disconfirming analysis`. Disconfirming analysis is missing for findings 1, 3, 9 and 10. |
| What must hold for each alternative and for retention | Partly met | Retention conditions are explicit for both choices. Alternatives are grouped together: "Redraw the units" covers seven distinct options under one condition, and "Soften the cut" covers windows, decay and agreement-weighted borrowing under one condition. Scoped transfer, covariate-shift reweighting, multi-hypothesis weighting and spread-only borrowing appear in finding 8 but get no conditions. "Decision-relative" units appear only in Decision relevance and are never defined. |
| Next evidence that would settle each choice | Met | There are 8 measurement designs plus "Revisit if". The designs are not mapped to the options they would settle, but the mapping is mostly inferable. |

Facets the synthesis does not acknowledge as omitted: none of consequence beyond those listed. The sparsity of the setting (about 80 units, most pairings unobserved) is engaged through the "no source at these counts" disclaimers. It is not engaged through any source on incomplete comparison graphs, because the change-point sources are on complete graphs. That last point is stated, so it is not a hidden gap.

## 2. Coherence

The document holds together well. The cross-facet structure (findings 1–10 → table → contradictions → disconfirming → decision relevance → designs) follows logically, and finding 1's "one absence" composition is correctly marked. Join-seam inconsistencies found:

- **Key finding 2 overstates the body.** The frontmatter says "in several real analyses correcting for label error changed nothing". The body supports this for one source: Hahn–Xia, where 2 of 3 outcomes showed no significant difference. In Battaglia, one of two corrections moved 0.405 to 0.474, which is a change. The prediction-powered example (40 vs 35 labelled points) is about the efficiency of using surrogate predictions, not about whether correcting for label error changes an estimate, so it sits awkwardly among "disconfirming cases" for finding 2.
- **Inconsistent effect-size ranges.** Key finding 6, finding 7 and Contradiction 1 give 0.003–0.062 log loss. Design 8 gives "0.001 to 0.06" and attributes it to "the sports papers". The 0.001 appears to be a Brier difference (0.451 vs 0.450), so two metrics are merged into one range. "Long sports histories" also includes a chess subset.
- **Shared vs per-unit boundary.** Decision relevance says "Which case a game's changes resemble is not known from the sources". The body cites two sources that bear on exactly this, both from other games: He {3210} (changes reach unnamed elements, which looks global) and Saravanan {3213} (single bans moved few strategies, which looks local). The statement should be reconciled with them, for example as "informed only by other-game evidence that points both ways".
- **Classification of probabilistic membership.** The table lists it as an "assignment rule" change, while Decision relevance files it under "Redraw the units". It also overlaps with "Add label uncertainty".
- **Contradiction 7 vs finding 8.** "Held error near nominal in all six scenarios" sits beside "under a steady trend none of the methods showed adaptive borrowing". If the trend scenario is one of the six, say so, so the reader does not read these as conflicting.
- **Lineage sources** (Gabora {715}, Greenhill {716}) appear only in Contradiction 9 and are not developed anywhere in the body.

## 3. Contradictions

The section is present and substantive. Positions stand side by side, and most entries name the difference in frame. Contradiction 8 (within-source tension between the abstract and the fits) is a good catch. Nothing appears smoothed into convergence. Finding 5 explicitly keeps the counter-case that one patch separated cleanly.

The deficiency is that **no entry carries a relationship type**, which discipline §5 requires (`contradicts` / `tension` / `qualifies` / `incommensurable` / `sublation`). Several entries describe mismatches in frame rather than conflicts inside a shared frame:

- #1: different spans, baselines and scores.
- #2: simulation from the assumed model vs annotated real series.
- #3: sports within a period vs a dense game dataset.
- #4: behaviour vs win rates.
- #6: break mid-sample vs at the forecast origin.

These read as `incommensurable` or `qualifies`, not `contradicts`. Left untyped, the reader cannot tell real disagreements from artefacts of differing designs. Over-calling them contradictions is the mirror image of smoothing them away.

## 4. Groundedness (citation posture; candidates for downstream spot-check)

Citation posture is generally strong. Numeric claims carry `[handle]{N}`, `{inferred}` markers are used for compositions, and search-summary depth is flagged with `{confidence}` on {501}, {505} and {716}. Concerns, in rough order of weight:

1. **The reduced-depth marking convention is breached.** The summary promises that the 10 reduced-depth records "are marked where cited". Youngblood {3112}, which the document itself names as read at abstract and introduction, is cited in finding 4 with no `{confidence}` marker. Four further reduced-depth records are said to be "named in each brief's limits section" rather than here, so a reader of the parent cannot tell whether any cited handle belongs to them. Candidates include {3001}, {3008} and {3111}. The reading depth of the roughly 30 reused `msa-`/`mac2-` records (for example {106}, {113}, {715}, {908}, {2010}) is also unstated except where marked. Because an absent marker signals full attestation, these unmarked reduced-depth citations would pass as fully read. Wanting to open the briefs to check which records these are is itself the flag.
2. **Factual claims about sources rest on specialist-brief pointers, not source handles** (risk of treating a lens as substrate):
   - Finding 7: the list of baselines used across the time-varying literature → `specialists/borrowing-and-drift.md` §2.
   - Finding 9: the paired-comparison change-point model "has no device to restrict a change to a subset of items" → "H6" of a brief, which looks like a hypothesis-ledger entry. This is a claim about {3201} and should cite it.
   - Design 8: "test sets of thousands to hundreds of thousands of matches" → brief §6. The figures appear nowhere else in the document.
   - Finding 5: the 0.925–0.975 top-40 overlap is "an aggregate the boundaries brief computes from that paper's table". The provenance is disclosed in prose, but it carries no `extends` / `{inferred: aggregate}` marker.
   - Finding 2: the label-error attenuation identity is "the membership brief's own extension". It is disclosed in prose but has no `extends` marker.
3. **Evaluative headings** read as findings stronger than the evidence:
   - "Soft history: the comparator that matters was never used" asserts which comparator matters.
   - "a fixed discount is the documented failure" rests on one clinical-trial simulation.
   - The table header "Strongest evidence read" is a comparative selection with no stated criterion.
4. **Overstatement in key finding 2** (see Coherence). Because key findings propagate into the knowledge index, this one is high-leverage.
5. The Limits bullet says three sources "are not cited", then gives handles {404} and {403}. Clarify that these identify the search-summary records, not citations of the unfetched full texts.

## 5. Recommendations

Verdict: **NEEDS-REVISION**. Priority-ordered; address these before re-entering adversarial-read:

1. **(material)** Apply the four evidence levels that are already defined: add a level column to the approaches table and tag each finding's main results as designed, documented, demonstrated (by proposers) or independently measured. This is an explicit seed requirement that is currently unmet.
2. **(material)** Repair reduced-depth marking. Add `{confidence: abstract-intro}` (or similar) to Youngblood {3112}, name all ten reduced-depth records in the parent's Depth section with markers wherever cited, and state the reading depth of the reused records or mark them.
3. **(material)** Correct key finding 2 so it matches the body: "in one real analysis, correction changed two of three outcomes not at all; in another, one of two corrections moved the estimate noticeably". Re-slot the prediction-powered example under what it actually disconfirms, or drop it from that list.
4. **(material)** Re-point factual source claims to source handles, or mark them. Finding 7's baseline list should carry the handles; finding 9's H6 claim should cite {3201}; design 8's test-set sizes need handles. The Saravanan aggregate should be marked `{inferred: aggregate}` / `extends`, and the attenuation identity `extends`.
5. **(material)** Type every Contradictions entry with a §5 relationship type, and retype frame-mismatch pairs (#1, #2, #3, #4, #6) as `incommensurable` or `qualifies` where that is what they are.
6. **(minor)** Reconcile the effect-size ranges: separate log-loss from Brier differences, make design 8 agree with finding 7, and note that chess is included.
7. **(minor)** Reconcile "which case a game's changes resemble is not known" with He {3210} and Saravanan {3213}, which the body already cites.
8. **(minor)** Give separate warrant conditions for the grouped alternatives: probabilistic membership, results-based blocks, counter categories, no grouping, function/lineage, decision-relative (define it); windows vs decay vs agreement-weighted; and state "no evidence; condition unknown" for scoped, reweighted, multi-hypothesis and spread-only borrowing. Place probabilistic membership consistently.
9. **(minor)** Add disconfirming analysis for findings 1, 3, 9 and 10 (for finding 3, for example: was any stable or reproducible data-drawn grouping found?).
10. **(minor)** Neutralise evaluative headings ("the comparator that matters", "the documented failure", "Strongest evidence read").
11. **(minor)** Clarify Contradiction 7 against the trend scenario, and either integrate the lineage sources into the body or note why they appear only as a contradiction.
12. **(minor)** Map each of the 8 settling designs to the decision options it would settle, and clarify the {404}/{403} wording in Limits.
