---
description: "Isolated evaluation of the metagame-strategy-advice domain map. Read before revising parent.md or before drawing a comparison sample from it."
type: campaign-evaluation
provenance: agent-evaluation
summary: |
  Isolated-context evaluation of parent.md (synthesis plus seed only). The first pass returned
  NEEDS-REVISION: family identity was inconsistent, several dimensions restated the family lists,
  and per-family values and evidence were missing. Re-evaluation 1 of the corrected text: APPROVED.
  Thirteen findings are resolved, four are partly resolved and one (E11) is held by design. The
  remaining corrections are small and don't block use. Refresh 1 evaluation (86 entries; counts
  verified): NEEDS-REVISION, minor. Vocabulary was not extended, the H3/H10 statement conflicts
  with the same-family rule, and dimensions T/U/W map one to one onto the new families.
verdict: NEEDS-REVISION
updated: 2026-12-19
---

# Campaign evaluation: metagame-strategy-advice-domain-map

**Substrate read:** `parent.md` and the seed only. I did not open any specialist brief,
attestation, acquisitions file or project file. Where resolving a question would have needed
one, I list it as a groundedness concern instead.

**Verdict: `NEEDS-REVISION`.** The map covers all six jobs and declares its frame. It keeps
positions separate and is honest overall about reading depth. Its family identifiers are
internally consistent: 9 + 7 + 9 + 5 + 13 + 9 = 52, which matches the summary, and each
handle's prefix matches its `{N}` range. The problem is the stated downstream use: a review
will sample families from this map and challenge it for missing ones. That use depends on
family identity being well-defined and on the parent carrying enough per-family information.
Right now it fails on both counts (findings E1–E4).

## Component assessment

1. **Coverage.** All six jobs have a family table and every required section is present by name.
   Gaps:
   - "Jobs and outcomes" lists terms but no outcomes (E6).
   - No scenarios separate the choice or validation families (E9).
   - Selection into which results get published is filed as outside the six jobs, even though
     the seed's data condition is "public, incomplete" (E5).
   - E11 lists candidate missing families for the blind challenge.
2. **Coherence.** The weakest component.
   - The same-family rule conflicts with several family definitions (E1).
   - Several dimensions restate family lists (E2).
   - The evidence-absence list disagrees with key finding 5 (E4).
   - Key finding 4 is worded more broadly than the body supports (E16).
   - "Its one deck-choice instance" conflicts with D6 also citing a Pokémon Nash source (E13).
3. **Contradictions.** A `## Contradictions` section exists, positions stand side by side and
   nothing is merged by paraphrase. Weaknesses:
   - The relationship column mixes epistemic markers with relationship types.
   - Two rows compare claims about different objects.
   - One row cites the same source on both sides (E12).
   - A separate risk: in Key findings and Disconfirming analysis, the body leans toward
     comparative conclusions that the depth note disclaims (E7).
4. **Groundedness.** Citations cover nearly every family claim. Concerns for spot-check:
   - Principle statements that carry adjacent-field methods into game vocabulary have no
     `extends` marker (E10).
   - Key finding 3 is composed but has no marker (E8).
   - Two "raised by one specialist" items have no citation (E15).
   - Two source pairs may be one source under two handles (E14).
   - Readers cannot tell which citations rest only on search-result text (E18).
5. **Recommendations.** Priority-ordered list at the end.

## Seed-specific checks

- **Answers the seed / six jobs:** yes in structure. Weakest on jobs 2 and 6: job 2 has a single
  dimension (H), which restates its families, and job 6 has no separating scenario.
- **Frame declared:** scope, same-family rule and generators are all stated. "Most important"
  has no selection criterion, and there is no saturation or stopping statement (E17).
- **Dimension values reusable rather than family names:** partly. See E2.
- **Families differ at principle level:** mostly yes. Borderline pairs are C3/C4 (both model
  share dynamics), D4/D5 (D5's "worst-case-over-distributions" overlaps D4's worst case), D1/D2
  (differ only on dimension M) and D5/D10 (the same single source).
- **Hedging versus depth:** the global depth note is honest. It is contradicted in spirit by
  key finding 2 and the Disconfirming answers (E7), and it is not resolved per claim (E18).
- **Reads as a recommendation:** key finding 2 ("simple baselines were hard to beat") and the
  question-and-answer framing of Disconfirming analysis (E7). The U1 line "the reference the
  statistical families validate against" mildly privileges U1.
- **Most likely misreads:**
  1. Reading "independently measured" as measured on competitive-game data. The change-point
     benchmark and consensus labelling look like non-game evidence (E4).
  2. Reading key finding 2 as "use sequential ratings; skip change detection".
  3. Treating the 52 identifiers as equal-granularity units when the family rule is not applied
     consistently (E1).
  4. Treating publication selection as a side concern rather than a property of the data (E5).

## Findings

| ID | Location | Problem | Severity | Minimal correction |
|---|---|---|---|---|
| E1 | Frame, "Same-family rule", against P2, P4, P5, P7, H2 | The rule requires the same principle **and** the same values on every dimension. Several families span more than one value: P2 spans two F values ("pooled mean" / "model prediction"); P4 "with or without a deviation term" spans two Q values; P5 spans two E values (cyclic term / counter table); P7 spans two G values (skill stratification / reweighting to a target); H2 "fixed, sliding or weighted" spans two J values (hard cut / soft weight). Under the rule as written these are several families each. | High | Either restate the rule (same principle; dimension values may vary within a family, and only a principle difference creates a new family) or split the listed families. Then say which dimensions count toward identity. |
| E2 | Decision dimensions H, L, A, P; E value "no pair layer" | Several dimensions restate their job's families. H's values match C1, C2, C3/C4, C6 and C7 one to one. L's values follow D1/D4/D5/D9/D6/D12/D11. A's values follow U1/U2/U3/U8/U7. P's values follow the V families. "No pair layer" is P8. Family identity then becomes circular, and the seed asked for reusable values. | High | For jobs 2, 5 and 6, replace or add dimensions that cut across families, such as forecast horizon (nowcast / next event / long run), handling of unseen units, what the objective is computed over, and number of later outcomes required. Keep H and L only if they are reframed as properties rather than family labels. |
| E3 | Approach families tables (all jobs) | The parent is the sampling frame, but each family row has only a one-line principle. It has no dimension values, no evidence level and no "applied to game data" flag, and native descriptions are left to the briefs. A sampler using the parent cannot apply the same-family rule or stratify by evidence. | High | Add three columns to each family table: dimension values (letters), evidence level and applied-to-game-data (yes/no/unknown). Or state explicitly that sampling must use the briefs. |
| E4 | Evidence by level; Key findings bullet 5 | Key finding 5 names species delimitation (U9) as having no fetched game application, but U9 is missing from the absence list. Several other families look like they come from outside games but are not on the list: U8 (malware labelling), H2 (econometric windows), H3, V1, V2, D7, D9. "Independently measured" also gives no domain, and the change-point benchmark and consensus labelling read as non-game evidence. | Medium-high | Make the absence list complete and consistent with key finding 5. Add the domain of measurement to each "independently measured" entry. |
| E5 | "Concerns outside the six jobs": selection into published results | The seed's data are "public, incomplete". Which results get published (for example, only top finishes) is a property of the input to jobs 2 and 3, not an outside concern. No job-2 family or dimension value handles truncated or selective publication. G covers who-plays-what but not what-is-published. | Medium-high | Add a dimension value for publication mechanism (complete / truncated to top finishes / self-reported / unknown) under G or a new dimension, and bring the concern into scope for jobs 2 and 3. |
| E6 | "Jobs and outcomes" | The section lists terms only. It does not say what a successful output of each job is (for example, a unit label per entry; a share vector with uncertainty for a target event; a pair probability with uncertainty). | Medium | Add an "Outcome" column with one line per job. |
| E7 | Key findings bullet 2; Disconfirming analysis | The depth note says the map "does not support claims about which family performs better here". Key finding 2 and the Disconfirming answers still state directional comparisons, based on what looks like one source each (204; 401). They leave out the counterevidence in the body ("in dense regimes richer models can win"; "large gains in some games"). Read together, they come across as advice. | Medium | Rewrite key finding 2 as reported, source-attributed findings with their regime limits and the counterevidence. Phrase the Disconfirming items as "source X reports…" with `{confidence: abstract}` where relevant. |
| E8 | Key findings bullet 3 | The claim is composed and has no marker or citation. Its five questions do not cover D10–D13 or all seven L values. | Medium-low | Mark it `{inferred: aggregate}` and either complete the question list or say "the main families differ…". |
| E9 | Scenarios | No scenario separates choice families, for example a case where expected-outcome and worst-case rules pick differently, or rank-chance and mean rules diverge. No scenario separates validation families, for example only a handful of later events. The only correction path is a developer balance framework, not a competitor's advice proving wrong and being revised. | Medium | Add one choice-separating scenario, one validation-separating scenario and one advice-level correction path, each citing existing handles. If no source supports one, list it as an evidence absence. |
| E10 | Principle column, D2, D4, D5, D9, D10, C5, P2, H5, V5 | Methods from adjacent fields are described in game terms ("diversify across events or a line-up" cited only to a CVaR paper; "correct for the top estimate being optimistic"). That transposition is the author's work, but it has no marker and so reads as source-stated. D10 and D5 share their only source. | Medium | Add `extends` to principle statements that apply a method to games where the source does not, or reword them in the source's own terms. Give D10 its own grounding or flag it `{confidence: …}`. |
| E11 | Coverage (candidate missing families) | These candidates come from the evaluator's general knowledge. They are not sourced and are listed for the blind challenge to test, not as facts. **Job 3:** matchup estimates from simulation or self-play; dimension D has no "simulation" value. Pair prediction from component or feature covariates, distinct from U7. **Job 4:** content-based admissibility, where history is kept or dropped per unit by whether the changed cards or components touch that unit; dimension I has no "content-derived" value, and the parent says per-unit boundaries are unaddressed. **Job 2:** field-share estimation that corrects for truncated publication (see E5), and cross-source proxy transfer (online or ladder data to forecast a live event field). **Job 5:** posterior-integrated expected utility, for which M has no "integrated over uncertainty" value, and choice adjusted for pilot familiarity. **Job 6:** validation against synthetic ground truth (parameter or recovery studies). | Medium | Run these as blind-challenge probes. Add each one a source supports. List the others under Open questions as unsearched or not found. |
| E12 | Contradictions table | The relationship column puts epistemic markers (`{contested: …}`, `{incommensurable: …}`) where the bundle's relationship types belong. Row 1 sets a synthetic pure cycle against real sparse data, which is a qualification rather than a contest. Row 7 cites a single source (108) on both sides, which describes a debate rather than a contradiction between sources. The Holdout row sets dependence against repeated-search overfitting, which are arguably different questions. | Low | Use relationship types (contradicts / tension / qualifies / incommensurable) in the column and move markers into the cells. Relabel row 1 as `qualifies` and note that row 7 is a single-source report. |
| E13 | Disconfirming analysis, equilibrium item; D6 | "Its one deck-choice instance" (104) conflicts with D6 also citing an arXiv Pokémon Nash source (105), which also looks like a strategy-choice instance. | Low-medium | Qualify it ("one of two instances found") or explain why 105 does not count. |
| E14 | Citations 104/300 (HSReplay game theory); 106/408 (Riot balance framework) | These pairs look like the same source attested under two handles. If they are, the cross-specialist convergence and the evidence counts may be counting one source twice. I can't verify this without attestation access. | Low-medium (spot-check) | Check the attestations. If they are duplicates, merge or cross-reference them, and recount any convergence claims that rely on both. |
| E15 | Concerns outside the six jobs, last two "raised by one specialist" items | "Continuity of a unit as it drifts over time" and "the cost of acting on stale history…" have no citation. | Low | Add handles or mark them `{inferred: …}`. |
| E16 | Key findings bullet 4; section path references | "Three specialists independently flagged concerns" can be read as three specialists per concern. The body supports two per concern, three specialists in total. Brief paths also switch between `specialists/unit-of-analysis.md` and bare `sparse-estimation.md`. | Low | Reword to "each of three concerns was raised by two specialists". Use one path form. |
| E17 | Frame, "Scope" | "Most important" has no stated criterion and there is no stopping or saturation statement. A missing-family challenge can't tell whether a family was left out on purpose or simply not found. | Medium-low | Add one line giving the inclusion criterion and when the search stopped. |
| E18 | Depth-of-reading note and per-claim posture | The parent says several sources were read only as search-result text but does not say which. Specific claims such as "no detector significantly better at default settings" and "concedes pooling over all skill levels" depend on reading depth. | Low-medium | Add `{confidence: snippet}` (or similar) to claims that rest on search-result-only sources. |

## Priority-ordered revision targets

1. **E1 + E2:** fix family identity, either by restating the same-family rule or by splitting
   families, and replace the dimensions that restate the family lists.
2. **E3:** make the parent self-sufficient as a sampling frame (dimension values, evidence level,
   game-application flag per family).
3. **E4:** complete the evidence-absence list, reconcile it with key finding 5, and give a domain
   for each "independently measured" entry.
4. **E5 + E11:** bring publication selection into scope and run the candidate missing families
   through the blind challenge.
5. **E7 + E10:** remove the directional tilt from key finding 2 and the Disconfirming answers,
   and mark transposed principles `extends`.
6. **E6, E9:** add job outcomes, plus choice and validation scenarios and an advice-level
   correction path.
7. **E8, E12–E18:** marker, table and consistency fixes.

---

## Re-evaluation 1 (2026-12-19)

**Substrate read:** the corrected `parent.md` only, including its `## Revisions` entry
("correction 1"). Same isolation as before: no brief, attestation, checklist, acquisitions or
other repository file, and no web.

**Verdict for the current text: `APPROVED`.** The changes resolve the three issues that blocked
use:
- Family identity now rests on a principle-only same-family rule.
- The dimensions cut across families.
- Every family row carries values, an evidence level and a game-data flag.

I recounted both count statements and they check out. Nothing in the current text ranks or
recommends. What remains is listed under "Still open" below. The items are small in-place
corrections; none of them changes family identity, the counts or the no-ranking stance.

### Recounts

- **Entries:** U1–U9 (9) + C1–C5 and C7 (6) + P1–P9 (9) + H1–H5 (5) + D1–D13 (13) + V1–V9 (9) =
  **51**. This matches the summary, the Frame, key finding 3 and the Revisions entry.
- **Game data "yes":** U1–U7 (7); C1, C2, C7 (3); P1, P5, P7, P8, P9 (5); H1 (1); D1, D6, D12,
  D13 (4); V8, V9 (2) = **22**. This matches key finding 3 and the Evidence-by-level list. Two
  entries are neither yes nor no: P4 ("not established in sources read") and D9 ("argued, not on
  data"). See N3.

### Status of earlier findings

| ID | Status | Basis in current text / remaining minimal correction |
|---|---|---|
| E1 | Resolved | The rule is now principle-only, and values describe families as variants. H3 merges drift detection and change-point detection under one principle. Residual, not blocking: "principle" is still a judgement call, and D4/D5 (optimising over a set of states versus a set of distributions) are the pair a blind challenge is most likely to dispute. |
| E2 | Resolved | H (field horizon), L (risk attitude), P (temporal discipline) and E (parameters for strength) now have values that several families share. A ("who defines units") still sits close to the U list, but U3, U4 and U5 share "data" and U1 and U9 share "people", so it works as a dimension. |
| E3 | Resolved | The Values, Evidence and Game data columns are on every family table. New problem with the Evidence vocabulary: see N1. |
| E4 | Partly resolved | U8 and U9 are now marked, every row has a game-data flag, and "independently measured" says outright that it doesn't mean game data. Still open: N2 (an evidence-level inconsistency for H2) and N3 (key finding 3's list of other fields). |
| E5 | Resolved | Dimension G now includes "what is published". Key finding 4 and the Open questions record that no fetched family covers truncated publication. |
| E6 | Resolved | An "Outcome sought" column was added. |
| E7 | Resolved | The directional key finding was replaced with "results cut both ways… no general direction". The Disconfirming items now give both directions where the sources do. Minor residual: N4. |
| E8 | Resolved | The composed key finding on choice-rule questions was removed. |
| E9 | Partly resolved | Choice-separating ("top estimate is optimistic") and validation-separating ("many configurations were tried") scenarios were added. The "competitor-side correction" describes checks made before acting on a number. It is not a correction path after advice fails on later results. Minimal correction: relabel it "Verification before acting", and add to Open questions: "No fetched account of a competitor revising advice after it failed on later results." |
| E10 | Resolved | `extends` was added to U4, U5, U9, D9 and D10. D10 now says it has no source of its own. |
| E11 | Held by design | I accept leaving it out of the map: the candidates are unsourced and belong to the consuming review's blind challenge. The "Revisit if" trigger for a blind challenge covers what follows from that. |
| E12 | Partly resolved | Single-source rows are now labelled, and row 1 is now "qualifies". The relationship column still uses values outside the bundle's set ("open", "one-sided", "tension, partly incommensurable", "tension; different selection settings") and still mixes in markers. Minimal correction: use one relationship type per cell (contradicts / tension / qualifies / incommensurable) and move qualifiers and markers into the position cells. Label rows with one source only, or only one side fetched, as "reported debate", not as a relationship type. Low. |
| E13 | Resolved | The equilibrium item now names two instances (104 and 105). |
| E14 | Resolved; spot-check | Duplicates are now noted: 104/300, 107/408, 206/302. Spot-check: from the handle names, `msa-temporal-riot-balance-framework` {408} reads as the same source as `msa-practice-riot-balance-framework` {106}, not `msa-practice-riot-framework-update` {107}. Check which pair is the true duplicate. If 408 is 107's source, its handle name is misleading. |
| E15 | Partly resolved | The temporal-brief item now says it has no attested source. Several items in the one-brief list still have no handle and no marker: "the rule-maker as a different decision-maker", "drift in how outcomes are measured", "continuity of a unit as it changes", "unit by the player's intent…", "who keeps the taxonomy", "classifying how each result came to be published", "the cost of acting on stale history…". Minimal correction: add one sentence saying that items without a handle were raised in a brief without a fetched source. Low. |
| E16 | Resolved | Key finding 5 was reworded, and the paths now point once to `specialists/`. |
| E17 | Resolved | Scope now states the inclusion criterion and the absence of a formal stopping rule, and says entries are not of equal size or importance. |
| E18 | Resolved | `{confidence: snippet}` was added to U7, U9, C5 and V7, and the convention is stated in the depth note. |

### New or rewritten content

| ID | Location | Problem | Severity | Minimal correction |
|---|---|---|---|---|
| N1 | Evidence column (all family tables) | The column is defined as four levels (advocated, documented, demonstrated by proposers, independently measured), but many cells use other values: "used as a reference; workflow unknown" (U1), "demonstrated in part" (U6), "anecdotes" (C7, P9), "demonstrated once" (P6), "documented; informal" (P7), "documented practice" (H1, V8), "documented theory" (D3), "advocated in finance" (D10), "documented in part" (V7). A sampler that stratifies by evidence level has to guess where these fall. | Medium | Start each cell with one of the four levels and put the qualifier after it, e.g. "documented — anecdotal" for C7/P9 and "documented — used as reference; workflow unknown" for U1. Or add "anecdotal" to the defined scale. |
| N2 | Evidence by level, first bullet, against H2 row | The text lists "drift-aware learning [406]" as an independently measured case. H2, the only row citing 406, gives its evidence as "documented; comparisons reported at search-summary depth". | Low-medium | Make the two agree. Either raise H2's level and qualify it with the search-summary depth, or move 406 out of the independently-measured list. |
| N3 | Key finding 3 | It says "the rest come from sport, chess, surveys, genomics, finance, clinical trials, software security, biology and laboratory games". The tables also give economic programme selection (D2), a rental market (C4), AI-agent benchmarks (D7), public planning (D11) and sports betting (V5), plus several entries with no field named (P6, H2, H3, V1–V4, D3–D5). D9 is argued for a card event without data, so it isn't from another field. P4's game status is not established. | Low-medium | "…the rest are applied in other fields (as marked), are documented as theory only, or (P4, D9) have no fetched application to game data." |
| N4 | Disconfirming analysis, opening line | "Each question lists what the sources show in both directions." The boundary-detection, estimated-value and later-results items each give one direction only. | Low | "…in both directions where the sources read give both." |
| N5 | Jobs and outcomes, preface; Vocabulary table | "Terms are the in-domain brief's vocabulary unless cited" names an analytical-tier artifact as the authority for "archetype, deck type, comp". The first draft cited source handles (101, 115) for these terms. The Vocabulary table has no citations at all, although the Revisions entry mentions re-pointed vocabulary citations. Both lean on the lens rather than the substrate. | Low-medium | Cite source handles for the uncited terms in the Jobs table (e.g. 101 for "archetype"). For the Vocabulary table, either add a handle per community term or state that it is a composed glossary, `{inferred: aggregate}`. |
| N6 | D3 principle cell | "With results given and fixed, that lever may be unavailable" is the author's own applicability judgement, carries no marker, and reads as setting D3 aside for the seed. | Low | Mark it `{inferred: …}` or move it to the Concerns section, where "active data acquisition" already appears. |
| N7 | Retired C6 note | The note is sound: the ID stays retired rather than reused, it gives a source-based reason, and it points to H "strategic response anticipated" and D6–D8 and C7. One gap: the claim "no fetched source uses an equilibrium as a forecast" sits alongside the HSReplay author's expectation that the equilibrium will change (scenario "Field reacts"). That is consistent, but a reader could take it as a contradiction. | Low (clarity) | Optional: add "(104 discusses change in the equilibrium, not its use as a forecast)". |

### Specific checks requested

- **Restated same-family rule:** coherent, and now consistent with variant-spanning families
  (P2, P4, P5, P7, H2). The cross-job recurrences (P4/H4, C2/P7, C7/P9) and the "do not do this
  job" entries (U7, P8) are declared in the Frame, which removes the earlier ambiguity about
  counting.
- **Revised dimensions:** values can now be reused across families. The new dimension R
  (decision-maker served) is useful: it makes the rule-maker scope of D12 and V8 visible instead
  of implying they serve competitors.
- **Values / Evidence / Game data columns:** Values gives only the values that "most distinguish"
  each entry, not full profiles. That matches its stated purpose and is enough for sampling.
  Evidence needs N1. Game data is consistent with the stated count.
- **Key findings against body:** KF1 matches the Disconfirming analysis and Open questions. KF2
  matches the Disconfirming analysis and the "Rich versus simple" contradiction. KF3's count is
  correct, but see N3. KF4 matches dimension G, P6 and the Open questions. KF5 matches the
  Concerns section, including its caveat that the briefs are not independent.
- **New scenarios:** "Top estimate is optimistic" separates D1, D2, D4 and D6. D4's role in it
  (it needs a declared set of states) is about inputs rather than optimism, so D4's link to the
  scenario is loose. "Many configurations were tried" separates V7, V3 and V4. The competitor-side
  correction scenario is covered by E9.
- **Ranking or recommendation:** none found. The scope line says entries are "not units of equal
  size or importance". KF2 says the map supports no direction. Applicability notes (D3, D12, V8)
  mark scope rather than merit, apart from N6's unmarked judgement.
- **Most likely remaining misread:** taking "Game data: yes" as evidence that a family works on
  game data. It only means a fetched source applies it there, and many of those rows are
  "documented" or anecdotal (N1 would make that visible).

### Still open (non-blocking, in priority order)

1. N1: normalise the Evidence column to the four defined levels plus qualifiers.
2. N3 and N2: complete key finding 3's list of fields; reconcile the evidence level for 406 / H2.
3. E9 residual: relabel the competitor-side "correction" and add the evidence absence.
4. N5: cite sources for the Jobs-table terms, or mark the Vocabulary table as a composed glossary.
5. E14 spot-check: which handle duplicates 408 (106 or 107).
6. E12, E15, N4, N6, N7: relationship vocabulary, uncited one-brief concerns, the "both
   directions" line, the D3 marker, and the optional C6 clarification.

---

## Refresh 1 evaluation (2026-12-20)

**Substrate read:** the refreshed `parent.md` only (updated 2026-12-20, "refresh 1" in its
Revisions). Same isolation: no brief, attestation, `parent-v1.md`, checklist, acquisitions or
other repository file, and no web. I evaluated the text as a whole, focusing on the 35 added
entries and dimensions S–Y.

**Verdict for the current text: `NEEDS-REVISION` (minor; in-place corrections only, no new
research needed).** The counts, identifiers and new evidence cells are consistent, and the scale
is now followed throughout. Nothing ranks or recommends. Three things in the delta still need
fixing before the map is complete as requested:
- The required Vocabulary section was not extended to the 35 new entries (R1).
- The Frame describes H3 and H10 in a way that contradicts the same-family rule (R2).
- Three of the new dimensions (T, U, W) repeat the earlier mistake of mirroring the family list
  one to one (R3).

### Recounts

- **Entries:** U1–U11 (11) + C1–C5, C7, C8–C16 (15) + P1–P13 (13) + H1–H10 (10) + D1–D20 (20) +
  V1–V17 (17) = **86**. That is 51 earlier entries plus 35 added (2 + 9 + 4 + 5 + 7 + 8), which
  matches the summary, the Frame, key finding 3 and the Revisions entry. C6 stays retired, and no
  identifier is reused or skipped.
- **Game data "yes":** U1–U7 (7); C1, C2, C7, C15 (4); P1, P5, P7, P8, P9, P11, P13 (7); H1, H2 (2);
  D1, D6, D12, D13 (4); V8, V9 (2) = **26**. This matches key finding 3 and the Evidence-by-level
  list. The cells that are neither yes nor no are P4 and H4 ("not established") and D9 ("argued,
  not on data").
- **"Partly found":** U10, C13, P11, H6 and V13 each carry the label in their row, and the Frame
  lists the same five.
- **Values column against the dimension table:** every value used appears in the table, with two
  meaning mismatches (R9).
- **Evidence column:** every cell starts with a level from the declared five-level scale. The
  earlier finding N1 is resolved.

### Findings

| ID | Location | Problem | Severity | Minimal correction |
|---|---|---|---|---|
| R1 | Vocabulary (and its line "Composed across the five briefs' vocabulary sections") | Vocabulary is a required section, but it covers only the first-pass terms. The 35 new entries bring their fields' own terms, and none appear: for example publication bias / selection model, capture-recapture / multiple-systems estimation, nowcasting / reporting delay, occupancy / imperfect detection, transportability, plus-minus / limited mobility, matrix completion, reject option / selective prediction, rank probability (the D15 source's term), value of information, satisficing, real-time / vintage data, negative control, simulation-based calibration, anytime-valid inference, recurring concept drift, forecast combination. A later review that matches project terms against the map would miss these families. | Medium | Add rows, or extend the existing rows, for the refresh families' terms, and update the preface to "eight briefs". |
| R2 | Frame, "Entries, not principles" | "Refresh entries that recur across jobs: … H3 and H10 (detected boundaries)." Both are job-4 entries. If they share a principle, the same-family rule makes them one family. If H10's principle (inferring boundaries jointly across related series) is distinct, they shouldn't be listed as a recurrence. The same sentence calls P6 a refresh entry, but P6 is a first-pass entry. | Medium | Remove H3/H10 from the recurrence list and state H10's distinct principle, or merge H10 into H3 as a variant (85 entries). Change the lead-in to "Principles that recur across jobs, including refresh entries: C9, P6 and V11". |
| R3 | Decision dimensions T, U, W | Each value of these three dimensions maps one to one onto a single new family. T: result-dependent publication = C8, reporting lag = C11, imperfect detection = C12, overlapping incomplete sources = C10, self-selected contribution = C15. U: net of pilot = P10, target pilot population = P11, agent play = P13, with "as played" used by no row. W: region or mechanism = H6, stored regime = H8, weighted hypotheses = H9, with "whole environment" and "unit" used by no row. This is the E2 pattern again, and it weakens the dimensions' use for comparison. T is defensible as a property of the data rather than of a method. | Medium | Either fill in T/U/W for the earlier entries, so values are visibly shared (for example U "as played" for P1–P5 and P8; W "whole environment" for H1–H3; T "complete" or "self-selected" for C1, C2 and C5), or say in the dimension note that T, U and W describe the refresh families and are not yet applied across the map. |
| R4 | Frontmatter `related` | The summary and the opening paragraph say there are eight specialist briefs, but `related` lists only the five first-pass briefs. | Low-medium | Add the three refresh briefs as `depends-on`. |
| R5 | Scenario "An old environment returns" | "H5 would discount it for disagreeing with the intervening period" is the author's own inference and carries no marker. It is also hard to square with H5's principle as stated (discount pre-change evidence by how well it agrees with *new* data): when the old environment returns, the new data agree with the old evidence. | Medium-low | Mark it `{inferred: …}` and state which data H5 compares, or delete the H5 clause. |
| R6 | Contradictions row "Rank-probability summaries" | D15 says "Both fetched sources criticise it", yet the row sets the two sources against each other as opposing positions. They are two critiques, and the proponent side was not fetched. | Low-medium | Treat it like the Info-gap row: give the critiques in one cell, "proponents' position not fetched" in the other, and "one side fetched" as the relationship. |
| R7 | Depth-of-reading paragraph against cells | The paragraph defines `{confidence: snippet}` only. The refresh adds `{confidence: search-summary}` (U11, C12, C16, D17, D19, D20, V11, V14 and one scenario). A reader can't tell whether the two mean the same depth. Refresh sources are also described as read more deeply, which may lead a sampler to weight refresh entries above first-pass ones without any instruction to do so. | Low-medium | Define both markers in the paragraph, or use one. Add a line saying the depth difference between passes doesn't rank entries. |
| R8 | Disconfirming analysis | Not extended for the refresh, although the new rows report disconfirming results. C8 was not robust to other publication mechanisms. C11 gave only small improvements when delays changed. D15 showed no major advantage over intervals. C10's identifying assumption cannot be tested. V15's vintage sensitivity was mixed. P13's proposers call their agents weak proxies. The section now covers only the first-pass families. | Low-medium | Add two or three questions drawn from these existing citations (for example "Do selection or delay corrections recover the missing part?" or "Do rank-probability summaries add information?"), or say in the section's preface that refresh critiques are in the rows. |
| R9 | Values column, P13 and V16 | P13 uses "D own testing", the value that describes human teams testing pairs (P9), for agent simulation, and dimension D has no "simulation" value. V16 uses "P within-sample" for synthetic data, which is neither within-sample nor later data, and dimension O has no "parameters or method recovery" object. | Low | Add D "simulation" and P "synthetic data" (or O "method recovery"), and use them. |
| R10 | Within-job principle borderlines (for the blind challenge, not necessarily errors) | H9 (weight history hypotheses by predictive performance) against H5 (weight old evidence by agreement with new data). D16 (withhold advice below a confidence threshold) against D17 (hide a cell below a sample threshold). C16 (transportability to a target population) against C5 (reweighting to target population totals). P12 (low-rank completion) against P5, whose cyclic part is also a low-rank term in some forms. In each pair the stated principles overlap, and only the Values column separates them. Under a rule that counts principles only, that is weak separation. | Low | Add one sentence per pair stating the principle-level difference, or declare them variants. |
| R11 | Job placement, D17 and C8 | D17 (suppressing thin cells) acts on how pair or share estimates are reported (jobs 3 and 2) rather than on the choice. C8 sits in job 2 only, although result-dependent publication biases pair estimates (job 3) at least as much, as the "Only successful entries are published" scenario implies. | Low | Add D17 and C8 to the Frame's cross-job recurrence list, or note the second job in each row. |
| R12 | Key finding 3; Evidence by level, second bullet | "The rest come from other fields as marked in each row, or are argued without data." Many "no" rows name no field (U10, C9, C16, P6, H3, H6–H8, H10, D3–D5, V1–V4, V11, V17). P4 and H4 are "not established", which matches neither description. This is the earlier N3, partly addressed. | Low | "…the rest are applied in other fields (as marked), are not established for game data (P4, H4), are argued without data (D9), or have no application named." |
| R13 | Frontmatter `supersedes` against Revisions "refresh 1" | Under the discipline's change modes, a refresh is an in-place re-authoring. A `supersedes` pointer belongs to a reversal, where a new artifact at a new path points back to the prior. Here the new text kept the old path and the prior copy was moved, so the pointer runs the wrong way for either mode. | Low | Replace it with a neutral pointer (for example `prior_version: parent-v1.md`), or follow the deployment's convention for refresh snapshots. |
| R14 | "Dimensions S to Y" | The letters skip V without saying so; presumably V is avoided to prevent confusion with the V family IDs. "S to Y" reads as six dimensions only if the reader notices the gap. | Low | Say "S, T, U, W, X, Y (V is not used, to avoid confusion with the V family IDs)". |
| R15 | Scenarios "Recent results are incomplete" and "A strong pilot inflates a strategy" | Each scenario names a single family, so it doesn't separate families, which is the section's stated purpose. | Low | Contrast C11 with C1, which ignores lag, and P10 with P7 and P11. |
| R16 | Contradictions relationship column | Still mixes relationship types and markers ("qualifies; `{contested…}`", "tension, partly incommensurable", "`{contested…}`; one side fetched"). This is the earlier E12, still open. | Low | As in E12. |

### Status of my E11 candidates

The refresh researched them. The map now carries:
- **Simulation or self-play for matchups:** carried as **P13**.
- **Correction for truncated, result-dependent publication:** carried as **C8**, with C9 and C10
  as related families; no game application.
- **Cross-source proxy transfer to a live event's field:** carried as **C16** (transportability),
  marked `extends`.
- **Expected utility integrated over estimate uncertainty:** carried as **D14**, with the new M
  value "averaged over its distribution".
- **Validation against synthetic ground truth:** carried as **V16**.
- **Content-based admissibility of history (which components a change touched):** carried only
  partly, as **H6 (partly found)**. The component-scoped form is `extends` and is listed as not
  found in Open questions.
- **Choice adjusted for pilot familiarity:** carried only partly, through **D20** (individualised
  rules, from medicine). The familiarity-specific form is listed as not found.
- **Pair prediction from component or feature covariates:** **not carried.** The nearest entries
  are U7 (no grouping; outcomes from the component vector) and P12 (low-rank completion), neither
  of which is a covariate model of pair outcomes. Open questions mentions nearest-neighbour or
  kernel filling but not covariate models. This should remain a blind-challenge probe, or be
  added to Open questions as "not searched" or "not found".

### Other checks requested

- **Partly found entries against found ones:** easy to tell apart: each has the "(partly found)"
  label and a "was not found" sentence, and the Frame lists all five. One possible misread:
  P11 is partly found but counts as one of the 26 "yes" entries. Its "yes" rests on a related
  game predictor, not on the family as posed.
- **New entries and their jobs:** most new entries sit in the right job and differ at the
  principle level. The exceptions are in R2, R10 and R11. C13 belongs in job 2 because it
  concerns the field a competitor meets.
- **Key findings against body:** KF1, KF2 and KF6 are unchanged and still supported. KF3's
  count is correct; its wording is covered by R12. KF4 matches C8–C12 and the open question
  (it also names C16 there). KF5 matches C13 and the open question.
- **Hedging against depth:** cells keep source-reported specifics such as "about a fifth",
  "small improvements" and "weak proxies", each with a citation. Use of `extends` is consistent
  (C16, H6, D18, U4, U5, U9, D9, D10). The open issue is the two confidence markers (R7).
- **Ranking or recommendation:** none. One possible misread: some rows carry critiques (C8,
  C10, D15, P13, U11) and others none, and a reader could take that as a judgement of merit.
  Whether a row carries a critique reflects what was read, not merit. Adding one sentence to
  that effect in the table preface would prevent the misread.
- **Most likely misreads:**
  1. Reading 86 entries and 26 "yes" cells as coverage or maturity. Neither measures
     applicability, and only 3 of the 35 refresh entries are "yes" (C15, P11, P13).
  2. Reading T, U and W values as family labels (R3).
  3. Assuming the refresh searched for gaps in general. The Frame says correctly that it
     investigated only the candidates the challenge named.

### Priority-ordered revision targets

1. R1: extend Vocabulary to the refresh families.
2. R2: resolve the H3/H10 statement against the same-family rule.
3. R3: make T, U and W cut across families, or declare their limited application.
4. R5, R6: mark or fix the H5 scenario clause; correct the rank-probability contradiction row.
5. R4, R7, R8: add the related briefs; define the confidence markers and say depth doesn't rank
   entries; add refresh disconfirming evidence.
6. R9–R16: value, placement, wording and pointer fixes.
