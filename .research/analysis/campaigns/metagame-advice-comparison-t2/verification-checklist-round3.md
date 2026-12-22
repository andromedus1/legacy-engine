---
provenance: agent-verification
updated: 2026-12-21
gate: adversarial-read
round: 3
discipline_sha256_echoed: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
assessed_input: |
  parent.md after correction 2 (1012 lines), read in full. Read alongside it: the round-2 checklist
  (this agent's own); campaign-evaluation.md (grepped for finding 4, the hybrid option and
  "sparse"); and lint-parent.txt (head; 302 citations taken as reported).
  Attestations opened or grepped for this pass:
  - Unit facet: mac2-unit-tang-elo-misspec, mac2-unit-lin-counter-tables,
    mac2-unit-bober-csgo-ratings, mac2-unit-balduzzi-reevaluating,
    mac2-unit-shah-minimax-topology, mac2-unit-fang-bt-survey, mac2-unit-glickman-glicko,
    mac2-unit-glickman-glicko2.
  - Pair facet: mac2-pair-lee-chen-skewsym, mac2-pair-chen-joachims-bladechest,
    mac2-pair-lin-counter-tables, mac2-pair-singh-davidov-cyclic, mac2-pair-massion-results,
    mac2-pair-ragain-eb.
  - Cell facet: mac2-cell-yoshimori-lahiri-ebci, mac2-cell-efron-tweedie-selection,
    mac2-cell-hull-kolesar-shrink-responsibly.
  - Pilot facet: mac2-pilot-chen-moba-skill, mac2-pilot-hs-dr279.
  - Carried records: mac1-choice-akm-winners, mac1-obs-horowitz-manski-bounds,
    msa-estimation-elo-sparsity.
  - The unit-strength brief was grepped for "stationar".
verdict: NEEDS-REVISION
---

# Verification checklist: adversarial read, round 3

Target: `.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md` after correction 2.
Line numbers are for that file as it stands now (1012 lines). The scope is the affected text only:
the round-2 items, and every sentence that correction 2 added or changed.

One material defect remains. Correction 2 introduced it while acting on r2-m6 and an evaluation
point. It narrows finding 4 by describing what the one-strength sources state, and that description
conflicts with their records. There are 13 minor items.

## Status of round-2 items

| Item | Status | Current lines | Note |
|---|---|---|---|
| r2-M1 | RESOLVED | 255-261, 505-506, 585-587 | All three estimators are named. Every value matches the record. |
| r2-m1 | RESOLVED | 24 | |
| r2-m2 | PARTLY | 27, 470 | Key finding 5 is fixed. C8 still lacks "non-significant" (r3-m1). |
| r2-m3 | PARTLY | 112-114, 137, 681 | Finding 2 is fixed. Decision relevance line 681 still says "no accuracy gain" for Dota 2 (r3-m2). |
| r2-m4 | RESOLVED | 541-543 | |
| r2-m5 | RESOLVED | 187-191 | |
| r2-m6 | RESOLVED in form, over-corrected | 26, 166-167, 193-197 | See r3-M1. |
| r2-m7 | RESOLVED | 279-283 | |
| r2-m8 | RESOLVED | 283-286 | |
| r2-m9 | RESOLVED | 252-253 | |
| r2-m10 | RESOLVED | 505-506 | |
| r2-m11 | RESOLVED | 382-385 | |
| r2-m12 | RESOLVED | 322 | Soccer was dropped from the row. It had been added only by correction 1, so no position is lost. |
| r2-m13 | RESOLVED | 150-151 | |
| r2-m14 | RESOLVED | 955-956, 969-972 | |
| r2-m15 | RESOLVED | 552-554 | |

## New material finding

### r3-M1. Finding 4 now says the one-strength sources state only connectedness. Their records state a fixed or random design. (jobs a, d; discipline section 8)

**What the text now says**
- Lines 195-197: "The one-strength sources read state connectedness, not independence from results,
  as their condition; the evidence on that approach is the simulation above and the dependence of a
  long-run rating on which pairs play."
- Heading, lines 166-167: "The low-rank recovery guarantees and the identified-set result assume the
  observation pattern does not depend on results, and one-strength estimates are sensitive to it."
- Key finding 4 (line 26) now names only low-rank completion and identified sets.

**What the records say**
- `mac2-unit-shah-minimax-topology`:
  - "n comparisons on a fixed graph whose weighted Laplacian L governs the error".
  - The record names its sections as "model, fixed-design Laplacian, Theorems 1-3".
- `mac2-unit-fang-bt-survey`, Sec 4.3-4.4: consistency is proved "for sparse random graphs with
  edge probability p_n", so "results hold for random, homogeneous graphs". For general non-random
  topologies, asymptotic normality "is significantly more challenging".
- `mac2-unit-tang-elo-misspec`, Sec 4.3: "under arbitrary matchmaking Elo can give inconsistent
  total orderings 'even in transitive datasets'". This is a third piece of evidence on one-strength
  sensitivity to who plays whom, and it is uncited here.

**Why this is material**
- A graph that is fixed in advance, or drawn at random independently of outcomes, excludes
  results-dependent pairing. The one-strength recovery guarantees therefore carry the stronger
  condition in the substrate, even though they do not use the words "independent of results".
- The pre-correction claim was true against the records. The evaluation said "either cite a source
  that does, or limit the claim". The records already held the citable specific. Narrowing instead,
  and adding a description of the sources that their records contradict, softens a source-true claim.
  Discipline section 8 says to correct toward the substrate, not away from it.

**Correction**
- Lines 195-197:

  > "The one-strength recovery guarantees read are for a fixed comparison graph
  > [mac2-unit-shah-minimax-topology]{2005} or a random homogeneous one
  > [mac2-unit-fang-bt-survey]{2013}, so a graph that depends on results is outside their stated
  > setting; on behaviour under such dependence the evidence is the simulation above, the dependence
  > of a long-run rating on which pairs play, and inconsistent Elo orderings under arbitrary
  > matchmaking [mac2-unit-tang-elo-misspec]{2003}."

- Heading, lines 166-167:

  > "The recovery and identification guarantees read assume an observation pattern fixed in
  > advance or independent of results, and one-strength estimates are sensitive to departures."

- Key finding 4 (line 26): restore one strength per unit to the list ("for one strength per unit (a
  fixed or random comparison graph), low-rank completion and identified sets").
- Optionally add a clause: Elo's online regret bound is a prediction-loss guarantee, not a recovery
  guarantee (`mac2-unit-tang-elo-misspec`, Sec 4.1).

## New minor findings

- **r3-m1 (a). Line 470 (C8).** "in Dota 2 they add 0.4 and 0.13 points". The record
  (`mac2-pilot-chen-moba-skill`) says "player-champion specific skill adds a non-significant 0.13
  points". Fix: "0.4 and a non-significant 0.13 points".
- **r3-m2 (a). Line 681.** "on Dota 2, a small log-likelihood gain and no accuracy gain". The record
  (`mac2-pair-chen-joachims-bladechest`) says "little improvement in test accuracy". Fix: "little
  accuracy gain", in line with lines 112-114.
- **r3-m3 (a, h). Lines 374-375 (drift scenario).** "The rating study found player strength and
  matchmaking non-stationary in its real sets [mac2-unit-tang-elo-misspec]{2003}". The cited record
  says nothing about non-stationarity (no match for "stationar", "drift" or "time"). The finding is in
  the search-summary record of the same paper, `msa-estimation-elo-sparsity`: "finds non-stationarity
  (Sec. 3.1, App. C)". Fix: cite [msa-estimation-elo-sparsity]{204} with `{confidence:
  search-summary}`, or extend the mac2 record from Sec 3.1 and App. C before citing it.
- **r3-m4 (e). Lines 375-376.** "a low-rank tennis fit varied from 0.51 to 0.70 in accuracy by
  season [2110]". Two problems against `mac2-pair-massion-results`:
  - The range spans the methods compared: "worst 2000 (0.51-0.56), best 2012 (0.63-0.70)". It is not
    one fit.
  - The author attributes the variation to the test draw: "depending on the data randomly selected
    in the testing dataset, the prediction accuracy can vary a lot".

  It is used here as evidence of drift. Fix: "accuracy across low-rank methods ranged from 0.51-0.56
  in the worst season to 0.63-0.70 in the best, and the author notes that it varies a lot with the
  randomly selected test data [2110]". Or drop it from the drift scenario.
- **r3-m5 (e). Lines 365-367 (three-way cycle scenario).** "a structured model can fit a cycle that is
  noise, and in one football season a selected set of three cyclic triads had better in-sample
  criteria with no held-out check". The same record (`mac2-pair-singh-davidov-cyclic`, Sec 5) reports
  "Lack-of-fit p-value for the merit-only model is below 10^-3". Its held-out note is "no held-out
  prediction is reported in the section read". The juxtaposition implies the triads were noise, which
  the source does not say. Fix: "...had better in-sample criteria, after a lack-of-fit test rejected
  the transitive model (p < 0.001); no held-out check is reported in the section read".
- **r3-m6 (a). Lines 684-685.** "a four-dimensional Elo behind scalar Elo at tens to hundreds of games
  per player and slightly ahead at thousands". Tang Table 2, chess (125 games per player) gives
  "Elo 0.6391, Glicko 0.6349, TrueSkill 0.6308, Elo2k 0.6387". There Elo2k is slightly ahead of
  scalar Elo and behind Glicko and TrueSkill. Fix: "behind scalar Elo on tennis and StarCraft, between
  Elo and the other scalar ratings on chess, and slightly ahead on the dense Hearthstone set".
- **r3-m7 (c). Lines 74-75 against line 47.** "In share of pairs observed it is far denser than the
  1.9% and 6.4%". The setting paragraph says "Most pairs have no matches", and no source gives the
  setting's share. Fix: make it conditional, for example "{inferred: with tens of units, it is likely
  denser in share of pairs observed than the 1.9% and 6.4% ..., though most pairs are still
  unobserved}".
- **r3-m8 (d). Lines 155-157.** On the team-composition game, the overall value "scored 79.7 against
  53.0 for the linear model". The same row of Table 1 (`mac2-unit-lin-counter-tables`) gives 82.4
  (PairWin), 82.8 (NRT) and 83.4 (NCT). Fix: add "and 82.8 for the non-linear rating", so the
  comparison is not set only against the weakest model.
- **r3-m9 (a). Lines 138-139.** "The dense deck and civilisation results are recovery of observed
  structure, not held-out forecasts." They are held-out cross-validation folds whose labels come from
  the data's own pair averages (Sec 4.2, "5-fold cross-validation"). Fix: "not forecasts of later
  matches".
- **r3-m10 (a). Lines 27 and 600.** "under half a point in another". In Dota 2, player base terms add
  0.37, and player plus player-by-champion terms add 0.50 (59.16 to 59.66). Fix: "about half a point
  in another", or say "player base terms" in both places.
- **r3-m11 (e). Lines 519-520 (C15, Position B).** "corrects it only when the assumed prior matches
  the distribution of true effects". The record (`mac1-choice-akm-winners`) says "when the normal prior
  matches the distribution of true effects, but not in general otherwise". Fix: restore "normal".
- **r3-m12 (h). Line 316 and lines 649-652 (new hybrid row and subsection).** The table row lists the
  nearest evidence and gives "none" as its brief. That is accurate. But the subsection calls the
  counter table "added to a rating". The record (`mac2-pair-lin-counter-tables`, Sec 3) says it is
  learned on "the residuals between direct win predictions and those derived from the Bradley-Terry
  model". Fix: "a counter table fitted to residuals from a rating on dense data". This is a precision
  point only.
- **r3-m13 (format). Line 998.** There is stray indentation ("    held-out interval check") in the
  Revisions list.

## Specific checks requested for this pass (passed unless noted)

- **The "sparse" paragraph (lines 68-77).**
  - 45 and 91 units match the Lin record (45 civilisations, 91 decks).
  - "39 to 201 games per player" matches Tang Table 1 (StarCraft 38.7 to Scrabble 200.7).
  - 1.9% and 6.4% match the Lee-Chen record.
  - The paragraph is marked inferred. One issue: r3-m7.
- **Finding 2.**
  - The heading ("StarCraft II is contested") and the StarCraft cross-reference are correct.
  - All three quoted phrases match the blade-chest record verbatim.
  - In the rewritten inference, 0.6898 - 0.6847 = 0.0051 and 0.6898 - 0.6853 = 0.0045, so "about
    0.005" is right.
  - "neural pair-rate predictor" is supported by the added Sec 4.4 passage. NRT 81.2/64.5 is correct.
  - One issue: r3-m9.
- **Finding 3.**
  - Per-player TrueSkill 59.6, 60.7 and 61.8 under random order, and below the win rate at 2,000:
    correct.
  - Key finding 3's "2.5 to 3.1" (62.1-59.0, 63.2-60.7, 64.1-61.3): correct.
  - Brawl Stars 79.7 and 53.0: correct. Issue: r3-m8.
- **Finding 4: r3-M1.** The bounds paragraph and the separate AKM sentence (187-191) are correct.
- **Finding 8.** WF 88.3-93.8, REML 88.1-93.1, LL 93.7-94.8; per area 78.1, 85.3 and 88.0; bootstrap
  94.7. All correct.
- **Finding 9, two-target inference.** It is sound as marked inference. The raw-minimum direction
  follows from noisy unbiased estimates, and the shrunk-minimum direction from under-dispersion
  (Hull-Kolesár). It is consistent with Efron for the selected cell.
- **The hybrid row and subsection.** "None found" holds across the records read. The tennis
  combination ("Brier 0.2113 against 0.2130, weight 0.498") matches Clegg. One issue: r3-m12.
- **Scenarios.**
  - Never-observed pair: the inferences are marked, and [2111] supports the cross-conference
    uncertainty point.
  - Three-way cycle: "predicts one half for every pair of a pure cycle" matches the Balduzzi record
    ("Elo's predictions are p_ij = 1/2 for all i,j"). Football triads: r3-m5.
  - Drift: the Glicko inactivity passage ("time passing without competing ... always increases a
    player's RD") and the Glicko-2 volatility passage are correct. Issues: r3-m3 and r3-m4.
- **Contradiction 15.** The Efron position is correct. AKM: r3-m11.
- **The four new "Against" entries.**
  - Per-pair toward a unit-level value, structured term, and bounds: correct, and the bounds
    inference is marked.
  - Joint player terms: Gramacy and Andrews are correct. Issue: r3-m10.
  - The structured-term entry's "For: StarCraft II" keeps the opposing side visible.
- **"Identified sets, and bounds".** The split is correct. "Demonstrated on survey data" matches the
  NLSY79 examples in the Horowitz-Manski record.
- **"Retaining" and "Next evidence" lines.** Each is symmetric with its "Adopting" line. "Experiment
  1 bears on five of the seven" checks out: per-pair, hybrid, one strength, structured term and no
  pair layer.
- **Key findings against the body.**
  - Key findings 1, 2, 3, 5, 6 and 7 are consistent with the body.
  - Key finding 4: r3-M1.
  - Key finding 5's "about three" matches the player-base gain of 3.2 in League of Legends.
- **Depth-of-reading count.** Four cited mac2 reduced records (2117, 2209, 2210, 2214) plus one
  carried record (112). The count matches the lint's reduced-substrate list.

## Non-recommendation, dropped positions, direction of corrections

- **Non-recommendation holds.** The new decision-relevance lines state conditions and next evidence
  only. No option is ranked, and the hybrid is introduced as "None found at any level".
- **Dropped or softened against source:** r3-M1 only. All other changed claims either move toward
  their records or add context. No contradiction was removed: all 19 are present, and C15 is now
  two-sided. Soccer leaving the P10 row is not a dropped position (see r2-m12).

## Not checked

- The fetched source texts. Every check stops at the attestation tier.
- Unchanged text outside the affected scope. The experiments, questions, vocabulary and "possibly
  new" list were checked only where correction 2 touched them.
- `campaign-evaluation.md` beyond the points it raised that bear on the changed text. Its other
  recommendations were not audited for whether they were applied.
- The specialist briefs, except one grep.
- `references.md` metadata.
- The lint was not re-run. Its 302 citations and 0 broken were taken as given, and only its head was
  compared against current line numbers.
