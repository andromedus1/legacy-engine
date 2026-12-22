---
type: campaign-evaluation
slug: metagame-strategy-advice-domain-map
evaluates: parent.md (refresh 2, 89 entries)
stage: evaluate (isolated)
inputs_read: [role brief evaluator.md, parent.md]
verdict: NEEDS-REVISION
updated: 2026-12-19
---

# Isolated evaluation: metagame strategy-advice domain map, refresh 2

**Verdict: NEEDS-REVISION (light).** The counts all hold. No finding is high severity, and none
needs new sources. The revision is needed because of two problems. First, refresh 2's four
entries carry their distinguishing feature only in free-text qualifiers that are missing from
the dimension table, and two of them partly duplicate principles already listed in other jobs.
Because a methodology review samples this map by family and dimension value, those entries could
be sampled wrongly. Second, a few binding-discipline problems remain: authoring history in the
body prose, an unmarked composed placement, and labels that point at the wrong entries. Every
fix is a wording or cell edit.

Isolation: I read only the role brief and `parent.md`. I opened no specialist brief,
attestation, acquisitions file or earlier evaluation. Where I wanted to check a claim against its
source, I note that below as a groundedness concern for a later spot-check.

## Recount (internal consistency)

| Check | Stated | Recounted from tables | Result |
|---|---|---|---|
| Entries per job | 89 total | U1–U12 = 12; C1–C5, C7–C17 = 16; P1–P15 = 15; H1–H9, H11 = 10; D1–D16, D18–D20 = 19; V1–V17 = 17 → **89** | matches |
| First-pass base | 51 | U1–U9, C1–C5 + C7, P1–P9, H1–H5, D1–D13, V1–V9 = 9+6+9+5+13+9 = **51** | matches |
| Refresh 1 net | 34 (85 after correction 3) | 2+9+5+4+3+3+8 = **34**; 51+34 = 85; 85+4 = 89 | matches |
| "Yes" Game-data cells | 26, listed | U1–U7 (7), C1 C2 C7 C15 (4), P1 P5 P7 P8 P9 P11 P13 (7), H1 H2 (2), D1 D6 D12 D13 (4), V8 V9 (2) = **26** | matches the list and key finding 3 |
| Partly found | 10, listed | Ten "(partly found)" titles: U10 U12 C13 C17 P11 P15 H6 D20 V13 V14 | matches; refresh 2's "three of four" also matches (H11 is not partly found) |
| "Independently measured" cases | six named | U8, C8, C10, P4, P5, H3 | matches |
| Retired IDs | C6, D17, H10 | none reused; H10 is skipped (H9 → H11), D17 is skipped (D16 → D18) | matches |

## Findings

Severity: **M** = medium (could mislead sampling, or breaches a binding discipline rule);
**L** = low (wording or consistency).

### F1 (M). C17 partly duplicates D4/D5 in a different job, and no note links them
- **Location:** C17 row; Frame "Entries, not principles".
- **Problem:** C17's first variant is "hedge against the worst case in [a data-built set]". That is
  the principle of D4 (worst case over a declared set) and D5 (worst case over distributions),
  which are choice rules in job 5. The part that belongs to job 2 is narrower: representing the
  coming field as a set or scenario list instead of one point forecast. The Frame lists other
  repeats across jobs (C9/P6/V11, C5/C16/H7) but not C17 with D4/D5. A sampler could draw C17 and
  D4/D5 as independent families.
- **Correction:** Restate C17's principle as "represent the coming field as a set or scenario list
  instead of a point forecast". Move "hedge against the worst case" to a pointer: "choosing
  against such a set is D4/D5". Add "C17 with D4 and D5 (a set in place of a point estimate)" to
  the repeats line in the Frame.

### F2 (M). P15's "environment" is undefined, and its Values cell repeats P5's
- **Location:** P15 Values cell ("E one per unit plus an interaction term, with the environment");
  dimension E.
- **Problem:** E's value "one per unit plus an interaction term" is already P5's value, so the
  only thing that tells P15 apart is the free-text qualifier "with the environment", which no
  dimension contains. The row also never says what "environment" means for a strategy game.
  - If it means the opposing field mix, then performance as a linear function of field shares
    reduces to a weighted per-pair table, close to P1/P2 plus D1.
  - If it means event conditions (format, venue, rule set), it is a separate covariate principle.
  
  The difference matters at the principle level, and a reader cannot tell which is meant.
- **Correction:** Add an E value such as "one per unit plus a unit-by-environment interaction"
  (or a value on a new dimension, "what the interaction is with: rival / environment"). In the
  row, state which reading the `extends` carries. If the briefs do not settle it, mark it
  `{ambiguous: environment = field mix or event conditions}`. Add P15 to the near-neighbour note
  beside P5.

### F3 (M). H11's distinguishing feature has no dimension value, and its placement in job 4 is unmarked
- **Location:** H11 Values cell ("W whole environment; J soft weight, on spread only"); dimensions
  J and W.
- **Problem:**
  1. "Whole environment" is the stated default on W, and "soft weight" is H2's and H7's value. The
     thing that defines H11, which quantity is carried over (spread rather than level), sits in a
     qualifier that no dimension contains. "Soft weight" also misdescribes a prior on a
     variance parameter.
  2. The row marks "discarding direction" as `extends`. It does not mark that the sources' "past
     analyses" are earlier studies in a meta-analysis, not periods before a rule change. Placing
     H11 in job 4 (history after rule changes, bans and releases) is therefore composed, and an
     unmarked claim reads as attested (discipline 7).
  3. H11 is also close to P2 (partial pooling, where the spread is estimated from the current
     data) in job 3. No note says so.
- **Correction:** Add a value, for example on W or a new dimension "quantity transferred: level;
  spread; whole model". Replace "J soft weight, on spread only" with that value. Add "the sources'
  history is earlier studies, not pre-change periods; use across a rule change is `extends`".
  Add an H11/P2 repeat to the Frame.

### F4 (M). U12 bundles two principles, and the second is closer to disconfirming evidence
- **Location:** U12 row; open questions bullet "Not found in refresh 2"; Disconfirming analysis.
- **Problem:**
  - The first variant (merging states with similar optimal values while bounding the decision
    loss) fits "decision-relative partitioning".
  - The second (building hierarchy levels by clustering series, for forecast accuracy) is grouping
    by similarity for accuracy. That is near U3 and would take B "hierarchical", a value no row
    uses. Its reported result (the gain came from having a hierarchy, not from grouping similar
    series) bears on whether similarity grouping matters at all, but it is absent from
    Disconfirming analysis.
  - The row says only "choosing granularity by value of information was not found". The open
    question adds "or by outcome-guided clustering", which the row does not mention, and Abel's
    value-based merging could itself be read as outcome-guided.
  - U12 is close to U10 (equivalence by payoff-relevant behaviour), and no near-neighbour note
    separates them.
- **Correction:**
  - Either keep only the value-based variant in U12 and record the hierarchy study as a variant
    note with "B hierarchical", or give the Values cell both values.
  - Add one Disconfirming-analysis line: "Does grouping similar items help? In one forecasting
    study the gain came from having a hierarchy, not from the similarity grouping [908]".
  - Make the row and the open question name the same missing sub-mechanisms.
  - Add a near-neighbour line for U10/U12: U10 groups by behaviour against others; U12 groups by
    whether the split changes the decision.

### F5 (M). Partly found entries are not uniformly marked in their Evidence and Game-data cells
- **Location:** Evidence and Game-data cells of the ten partly found rows.
- **Problem:** The level shown is for the nearest approach, not the candidate as posed. Some rows
  say so:
  - U10 "for agents"
  - U12 and H6 "for the analogues"
  - C13 "by simulation of players"
  - C17 "in portfolio and queueing experiments"
  
  Others do not: P11 "demonstrated" with Game data **yes**, P15 "documented", D20 "demonstrated"
  and V13 "demonstrated". P11 is the riskiest. Its "yes" counts towards the 26, but the
  candidate as posed (matchup effects across pilots, standardised to a target population) was not
  found. The "partly found" label also means different things in different rows:
  - In C17 both variants were found and only one construction step was missing.
  - In P15 the missing part is application in sport or games, which elsewhere is recorded only in
    the Game-data column (P10 lacks game data and is not labelled partly found).
  
  A reader cannot see "the candidate as posed", so cannot tell these cases apart.
- **Correction:** Add the same qualifier, "for the nearest approach", to the Evidence cell of every
  partly found row. Under the key finding, note that P11's "yes" is for the nearest approach. In
  each partly found row, state the posed candidate in one clause, so that "partly found" can be
  checked against the "no / `extends`" rows such as P10, C16 and H11.

### F6 (M). Authoring history in body prose (discipline 2)
- **Location:**
  - text after the Job 2 table ("An earlier draft listed an 'endogenous field' family…";
    "C6 was retired earlier"; "D17 is now P14")
  - dimension section ("were added in refresh 1 from the three refresh briefs' dimension lists")
  - open questions ("Not found in refresh 2: …")
- **Problem:** These sentences narrate the document's own revisions. Revision history belongs in
  `## Revisions`. A reader without the deployment context does not know what "refresh 2" is.
- **Correction:**
  - Keep a neutral list of retired identifiers ("Retired, not reused: C6, D17 (see P14), H10 (see
    H3 variant)").
  - Restate the endogenous-field sentence in the present tense ("No fetched source uses an
    equilibrium as a forecast of the coming field; that idea is the value 'strategic response
    anticipated' of dimension H").
  - Fold the refresh-2 not-found items into the existing "Not found as described approaches"
    bullet.
  - Delete "added in refresh 1".

### F7 (L). "Near neighbours within a job" includes a pair from different jobs
- **Location:** Frame, "Near neighbours within a job".
- **Problem:** D16 is in job 5 and P14 is in job 3. The pair became cross-job when D17 moved to P14.
- **Correction:** Rename the bullet to "Near neighbours" or move D16/P14 to the cross-job repeats.

### F8 (L). C16 is described in two inconsistent ways
- **Location:** Frame repeats ("C5, C16 and H7 (reweighting to a target distribution)") versus the
  near-neighbour note ("C16 decides whether transfer is possible … while C5 reweights").
- **Problem:** The first calls C16 a reweighting principle. The second sets it apart from
  reweighting.
- **Correction:** Remove C16 from the reweighting repeat, or qualify it ("C16 decides whether, and
  can yield reweighting formulas").

### F9 (L). "Reached through D6 to D8 and C7" does not match the H value cells
- **Location:** text after the Job 2 table.
- **Problem:** The value "strategic response" appears in the Values cells of C7, C15, D6 and D8.
  D7 does not carry it (its values are long-run support and ranked list), and C15 is left out.
- **Correction:** "reached through C7, C15, D6 and D8".

### F10 (L). Statement about unused values is incomplete and partly wrong
- **Location:** Dimensions paragraph: "Some values on S and T are not yet used by any row."
- **Problem:**
  - Every non-default T value is used (C8, C10, C11, C12, C15). Only "complete", the default,
    appears in no row.
  - Many values on other dimensions appear in no row: B hierarchical; D tournament records,
    opt-in telemetry, platform-operator data; K global; N single pick; O nothing; P none;
    Q none, interval; R competitor; X data as later revised; Y must pick, shortlist.
  
  The sentence suggests that all other values are used.
- **Correction:** "Several values on most dimensions, including defaults, are not named in any
  row; they are kept as reference points."

### F11 (L). Values-column qualifiers that are not dimension values
- **Location:** P11 ("U unit as played, conditional on pilot experience"), P15 (F2), H11 (F3).
- **Problem:** These qualifiers carry the distinction between entries but are not in the
  dimension table, so a sample drawn by dimension cannot see them.
- **Correction:** Either add the values (preferred for P15 and H11) or keep the qualifier and add
  a note to the Values column header: "qualifiers after a comma are free text, not
  dimension values".

### F12 (L). Stale source-count wording in the dimension section
- **Location:** "Composed from the five briefs' dimension tables". Refresh 2 added values on C and
  H from a fourth refresh brief.
- **Correction:** "Composed from the nine briefs' dimension tables".

### F13 (L). The reading-depth markers are asymmetric, which invites a misread
- **Location:** Depth-of-reading paragraph.
- **Problem:** An unmarked first-pass entry rests on abstract, extract or search-result depth. An
  unmarked refresh entry rests on part of the text. A refresh entry at abstract depth is marked
  `search-summary`, a name that suggests search results rather than an abstract. A reader will
  read "unmarked" as the same depth throughout. Refresh 2's cells follow the stated rule
  (unmarked 900–903, 905, 907, 908; `search-summary` on 904 and 906), so this is a
  presentation problem, not a breach.
- **Correction:** One sentence: "Absence of a marker means abstract-or-extract depth for sources
  100–599 and partial-text depth for 600–949."

### F14 (L). New entries do not appear in the cross-cutting sections
- **Location:** Scenarios; Disconfirming analysis; Vocabulary "Borrowing" row.
- **Problem:** Refresh 2 says "No other entry changed", so U12, C17, P15 and H11 appear in no
  scenario and no disconfirming question. Their recorded cautions sit only in their rows:
  - the scenario guide's false-exactness warning (C17)
  - the hierarchy permutation result (U12)
  
  H11's terms ("empirical prior", "heterogeneity prior") are not in the vocabulary.
- **Correction:**
  - Add C17 to "Field reacts (adverse)" (a set or scenario list in place of one forecast), with
    its pitfall warning.
  - Add the U12 line given in F4.
  - Add "empirical prior on heterogeneity" to the Borrowing vocabulary row.

### F15 (L). Frontmatter verification scope is unclear
- **Location:** `refresh_verification`.
- **Problem:** `delta_reverified` lists both refresh 2 and refresh 1. `grandfathered` names only
  the 51 first-pass entries. It is unclear whether the 34 refresh-1 entries were re-verified in
  this refresh or carried over.
- **Correction:** Set `grandfathered` to the 85 entries verified before refresh 2, and limit
  `delta_reverified` to the refresh-2 delta.

### F16 (L). A judgement in the disconfirming analysis is not marked as composed
- **Location:** Disconfirming analysis, D15 question: "Neither supports it used alone."
- **Problem:** This is the map's own verdict, and it is unmarked. It leans evaluative in a map
  that declares it does not rank.
- **Correction:** Mark it `{inferred: from both sources' stated cautions}` or delete it.

### F17 (L). Key finding 3 omits one category of the remaining entries
- **Location:** key finding 3 versus the "Evidence by level" body.
- **Problem:** The body lists the remaining entries as "other fields / no field named / marked
  not established / argued without data". The key finding leaves out "not established", the
  category for P4 and H4.
- **Correction:** Add "are marked not established" to the key finding.

## Per-component assessment

1. **Coverage.** All seven required sections are present. Adverse scenarios are present
   (publication filter, field reacts, unit hides two builds). Correction paths are present on the
   rule-maker side, and their absence on the competitor side is recorded. The six jobs are each
   covered, and evidence absences are stated plainly. Refresh 2's entries are absent from the
   scenario and disconfirming sections (F14). No seed facet is omitted without acknowledgement.
2. **Coherence.** All counts reconcile (see the recount table). The main coherence problem is
   that refresh 2's distinctions live in free-text qualifiers instead of the dimension table
   (F2, F3, F11). There are also small cross-reference slips (F7, F8, F9, F10, F12).
3. **Contradictions.** The contradictions section is substantive and does not smooth disagreements
   into agreement. Relationship labels are used throughout, and one-sided rows are labelled
   (Info-gap, one side fetched). Refresh 2 adds no contradiction. The C17 scenario warning could be
   recorded as a tension with data-built sets, but it is not required.
4. **Groundedness.** The citation posture is consistent: each cited specific carries a handle,
   transfers are marked `extends`, and abstract-depth refresh sources carry `search-summary`.
   Candidates for a downstream spot-check, which I could not resolve without opening attestations
   (outside isolation):
   - U12's permutation-test finding [908]
   - C17's "set built from data as the confidence region of a test" [902]
   - H11's "vague or zero-centred prior" for the new effect [900][901]
   - whether P15's "split into option, environment and interaction effects" [905] is a described
     analysis or a software feature

   The unmarked job-4 placement of H11 (F3) and the unmarked D15 judgement (F16) are the two
   marker gaps.
5. **Recommendations (in priority order).**
   1. F5: uniform "for the nearest approach" qualifiers, and a note on P11's "yes".
   2. F1: narrow C17 and add the C17/D4–D5 repeat.
   3. F3: give H11 a dimension value and mark its job-4 placement `extends`.
   4. F2: define P15's environment and add a value.
   5. F4: split or re-value U12; add the disconfirming line.
   6. F6: remove authoring history from the body.
   7. F7–F17: wording, cross-reference and frontmatter fixes.

## Ranking and recommendation check

The map does not rank or recommend. Several features guard against a ranking reading: the Frame
disclaimer, key finding 3 ("counts measure neither coverage nor maturity"), and the caution that
"independently measured" does not mean "measured on game data". Two places lean evaluative:
- the D15 sentence (F16)
- the disconfirming question "Do richer pair models beat simple ones?", which is attributed and
  two-sided and so acceptable

## What a reader would most likely misread

1. That a partly found entry's Evidence level and "yes" apply to the posed candidate (P11 in
   particular) (F5).
2. That C17 is a field-estimation family independent of D4/D5 (F1).
3. That P15's "environment" means the opposing field, and so that it differs from per-pair
   modelling (F2).
4. That H11's sources concern history across rule changes (F3).
5. That an unmarked entry means the same reading depth across first-pass and refresh sources
   (F13).
6. That 89 entries means 89 distinct principles. The Frame already warns against this, but the
   new overlaps (C17/D4–D5, H11/P2, U12/U10) are not yet listed among the repeats.
