---
provenance: agent-verification
updated: 2026-12-21
gate: adversarial-read
round: 1
discipline_sha256_echoed: 6408290171aaeefdf82fd3277d01558ce2b811665c427024286dbeb0f66ebbae
assessed_input: |
  parent.md read in full (805 lines). lint-parent.txt, dispatch.md and decomposition-rationale.md
  read in full; the head of references.md (entries 101-407). The four specialist briefs were read
  in part: each brief's "## Contradictions" section in full, every absence statement (grep for
  "no source", "not found", "none" and similar), and targeted lines where a parent number came
  from a brief. Attestations opened: 78 in all. That is all 64 mac2-* records (16 unit, 18 pair,
  16 pilot, 14 cell), the 12 carried mac1-*/msa-* records the synthesis cites, and 2 carried
  records it does not cite (msa-estimation-elo-sparsity, msa-estimation-mnar-ranking). For
  job 8, the domain-map parent was grepped for the quoted P6 wording.
verdict: NEEDS-REVISION
---

# Verification checklist: adversarial read, round 1

Target: `.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md`. Line numbers
refer to that file as it stood at this read (805 lines). Each finding is tagged with the job
(a to h) that surfaced it. There are 18 material findings and 26 minor ones. The per-job index
at the end lists which findings belong to which job and names the jobs that found nothing.

## Material findings

### M1. CS:GO gap range is wrong and selectively reported (job a)
- **Lines 25, 120-123, 233-235.** Key finding 3: "within 0.4 to 1.3 accuracy points of three
  rating systems". Line 233: "The CS:GO differences of 0.4 to 1.3 points needed averages over
  many runs".
- **What the record says** (`mac2-unit-bober-csgo-ratings`, Table I, Random acquisition):
  "WinRate 58.8% / 60.5% / 61.9%; Elo 59.3% / 61.0% / 62.3%; Glicko-2 60.1% / 61.4% / 62.6%;
  TrueSkill 59.1% / 60.8% / 62.2%; TrueSkillPlayers 59.6% / 60.7% / 61.8%". The gap to TrueSkill
  is 0.3 at all three sizes, so the range is 0.3 to 1.3, not 0.4 to 1.3. At 2,000 matches,
  TrueSkillPlayers (61.8) is below WinRate (61.9). The same table, under the best acquisition
  order ("Weighted"), gives "WinRate 59.0 / 60.7 / 61.3; Glicko-2 61.2 / 62.4 / 63.1;
  TrueSkillPlayers 62.1 / 63.2 / 64.1". There the gap to Glicko-2 is 1.7 to 2.2 points. The
  synthesis reports only the Random order. The record says each value is "an average of 100
  runs"; it does not say the differences "needed" those averages.
- **Correction.** Key finding 3 and finding 3: "with a random match order, within 0.3 to 1.3
  accuracy points of Elo, Glicko-2 and TrueSkill (and above per-player TrueSkill at 2,000
  matches); under the study's best match order the gap to Glicko-2 was 1.7 to 2.2 points".
  Finding 10: "differences of 0.3 to 1.3 points, each an average over 100 runs, with the authors
  noting ...". The error starts in `specialists/unit-strength.md` line 154.

### M2. Football interval width and the "so the authors used paired tests" causal claim (job a)
- **Lines 231-232.** "On 2,048 football matches per-model intervals were about 0.022 wide, so
  the authors used paired tests [mac2-unit-kiraly-bt-elo]{2009}."
- **What the record says** (`mac2-unit-kiraly-bt-elo`, Table 4): "accuracy Bradley-Terry-Elo
  52.40% (95% interval 50.23-54.56)". This interval is for accuracy, its total width is 4.3
  points (0.043, or plus or minus 0.022), and it is the only interval in the record. The record
  gives no interval for log-likelihood. It does not say the authors chose paired tests because of
  interval width; it reports one-sided p-values for the model comparisons.
- **Correction.** "On 2,048 football test matches the 95% interval for one model's accuracy was
  50.2% to 54.6% (plus or minus about 2.2 points), and the authors compared models by one-sided
  tests [2009]." Drop "so". The brief's wording ("per-model mean log-likelihood intervals about
  +/-0.022 wide", `unit-strength.md` line 142) is the source of the error.

### M3. Finding 2's inference and the structured-term evidence line understate gains outside StarCraft II (jobs a, b, d)
- **Lines 113-116.** "{inferred: ... every held-out gain for pair-specific structure in the
  sources read comes from StarCraft II or from data with thousands of games per unit, and the
  gains elsewhere are in the third decimal of a score ...}". **Lines 94-96**: "The same two
  papers find no accuracy gain on tennis, and one finds none on Dota 2". **Lines 519-520**:
  "null or slightly negative results on tennis and Dota 2 [2102] [2106]". **Line 24** (key
  finding 2): "the simpler model was ahead or level on sparse sets".
- **What the records say.**
  - `mac2-pair-chen-joachims-bladechest`: "DotA 2: 757 teams, 10,442 matches; 'limited but
    significant boost' in log-likelihood". On ATP tennis (742 players, 23,806 games): "small
    boost over the Bradley-Terry baseline ... on log-likelihood". These are held-out gains at
    about 28 and 64 games per unit, and the record gives no size for them. The pair brief carries
    this too (`pair-structure.md` line 46: "a small gain in log-likelihood, no gain in
    accuracy").
  - `mac2-unit-kiraly-bt-elo`: the last-meetings feature moved held-out log-loss from -1.0123 to
    -0.9969. That is 0.015, in the second decimal, on a league with hundreds of matches per team,
    not thousands. The synthesis reports these figures at line 110.
  - `mac2-pair-spearing-baseball` (search-summary): the model "achieves a better fit in
    out-of-sample testing than Bradley-Terry and existing intransitivity models on ... American
    League baseball data". The pair brief lists it as support (`pair-structure.md` line 180).
  - Only Lee and Chen's tennis result is negative for the structured model ("Bradley-Terry
    'marginally better'").
- **Correction.** Replace the inference with something like: "{inferred: across the two briefs,
  the large held-out gains for pair-specific structure come from StarCraft II or from data with
  thousands of games per unit; elsewhere they are small: a 0.015 log-likelihood gain in football
  [2009], unsized log-likelihood gains on Dota 2 and tennis with no accuracy gain [2102], a 0.0017
  Brier gain from combination in tennis [2006], and an out-of-sample fit gain on baseball reported
  at abstract depth [2117] {confidence: search-summary}; one tennis result favours Bradley-Terry
  [2106]. No source tests the per-pair shrinkage form.}" Change lines 94-96 to "no accuracy gain
  on tennis or Dota 2, with small log-likelihood gains in one paper [2102] and a slight loss on
  tennis in the other [2106]". Change line 520 to "accuracy null and log-likelihood slightly
  positive (one paper) or slightly negative (the other) on tennis; log-likelihood slightly
  positive on Dota 2". In key finding 2, qualify "ahead or level" with "on accuracy".

### M4. Finding 3's inference that the structured-model literature lacks an opponent-blind baseline (job a)
- **Lines 130-132.** "The structured-model papers use Bradley-Terry or a per-pair table as their
  baseline, so the opponent-blind comparison is missing from that literature {inferred: ...}".
- **What the records say.** The counter-table paper is a structured pair model, and its Table 1
  includes "WinValue (a composition's overall win value, compared between the two compositions)"
  as a baseline (`mac2-unit-lin-counter-tables`; `mac2-pair-lin-counter-tables`, Table 1 values).
  The synthesis cites this paper two sentences earlier for the WinValue comparison. The low-rank
  tennis thesis compares "naive methods rows mean and columns mean" with completion methods
  (`mac2-pair-massion-results`), which the synthesis cites one sentence earlier.
- **Correction.** "{inferred: most structured-model papers read use Bradley-Terry or a per-pair
  table as their baseline; the counter-table paper [2010] and one low-rank thesis [2110] include
  an overall-rate or row/column-mean baseline, and neither scores later matches}." The pair brief
  (line 168) restricted this claim to "this facet"; the parent widened it.

### M5. Two tennis contradictions in the briefs are missing from the Contradictions section (job c)
- **Lines 322-436** (the whole section), and the merged paraphrase at **lines 94-96**.
- **What the briefs carry.**
  - `unit-strength.md`, Contradictions: "Head-to-head in tennis. Clegg and Cartlidge: the graph
    model carries information beyond Weighted Elo ... yet the head-to-head leader indicator added
    nothing ... Lee and Chen: BT is marginally ahead of the low-rank model on tennis. Relation:
    `qualifies`".
  - `pair-structure.md`, Contradictions: "Value of intransitive models on tennis. Position 1:
    small log-likelihood gain, no accuracy gain [2102]. Position 2: Bradley-Terry marginally
    better [2106]. Relationship: `qualifies`".
  - Neither appears in the parent's 17 contradictions. Finding 2 folds both into "The same two
    papers find no accuracy gain on tennis", which is resolution by paraphrase.
- **Correction.** Add a contradiction: "Do non-transitive or pair signals add anything on
  tennis? Position A: a small held-out log-likelihood gain with no accuracy gain [2102]; a graph
  signal combined with Weighted Elo lowered Brier score by 0.0017 [2006]. Position B: Bradley-Terry
  marginally ahead of a low-rank model in accuracy and log-likelihood [2106]; a head-to-head
  leader indicator added nothing where it disagreed with the rating [2006]. Relation:
  `qualifies`; different models, windows, metrics and tuning."

### M6. Finding 4's "every guarantee read" is contradicted by bounds the synthesis cites elsewhere (jobs a, d)
- **Line 134** ("Every guarantee read assumes the observation pattern does not depend on
  results"); **line 26** (key finding 4: "every identifiability or recovery guarantee read
  assumes that which pairs are observed does not depend on realised results"); **lines 154-157**.
- **What the records say.**
  - `mac1-obs-horowitz-manski-bounds` gives sharp bounds "without assumptions about the
    unobserved values": "non-response does not preclude identification of bounds on population
    statistics", with width "(K1 - K0)·P(z = 0|A)". This identification result holds under any
    missingness mechanism, including one that depends on outcomes. The synthesis cites it at
    lines 312, 551 and 624.
  - `mac2-pilot-lee-trimming` gives sharp bounds "in the presence of sample selection", where
    selection may be related to outcomes, under independence of treatment and monotonicity. The
    synthesis cites it at line 747.
  - `mac1-choice-akm-winners` gives "conditional estimators and intervals valid given which option
    was selected", that is, inference that remains valid when the reported item is chosen on the
    realised estimates.
- **Correction.** Narrow the heading and key finding to "Every point-identification and recovery
  guarantee read (one strength per unit, low-rank completion, the identified-set approach)
  assumes ...". Add: "Worst-case bounds [1002] and trimming bounds [2207] do not need that
  assumption, at the cost of width; conditional inference on a selected winner [1202] allows
  selection on realised estimates." Keep the inference at lines 154-157 for the three named
  approaches only.

### M7. The "cross-facet tension" places the favourable tennis results outside results-dependent pairing (jobs a, c)
- **Lines 433-436.** "{inferred: the favourable sparse-data results for one strength per unit in
  finding 2 come from ladders, leagues and tours, not from record-paired tournaments with cuts,
  so they do not show that the advantage survives that pairing ...}".
- **What the records say.** The tennis data behind finding 2 (Tang et al. on ATP; Clegg and
  Cartlidge; Lee and Chen; blade-chest) come from elimination draws. `mac2-pair-chen-joachims-
  bladechest` records the authors' explanation for tennis as "seeded brackets with large ranking
  gaps in early rounds". `mac2-pilot-crippa-partial-ident` names exactly this design as one where
  observation depends on results: "Sequential elimination tournaments, such as playoff brackets
  in which later matchups depend on previous wins, are therefore not covered by the baseline
  assumption". So part of the favourable one-strength evidence was observed under one form of
  results-dependent pairing (elimination brackets), though not under Swiss pairing with cuts.
- **Correction.** "{inferred: the favourable sparse-data results for one strength per unit come
  from ladders, leagues and tours; the tennis tours are elimination brackets, a form of
  results-dependent pairing [2102] [2204], so those results were obtained under elimination
  dependence but not under record-based Swiss pairing with cuts; no source shows whether the
  advantage survives the latter, and the selection sources do not show that it fails.}" Make the
  same distinction (elimination brackets against Swiss pairing with a cut) at lines 154-156.

### M8. StarCraft II sample sizes and the "four-dimensional" label are not in the attestation (jobs a, h: read but not attested)
- **Lines 327-328** (Contradiction 1, Position A: "on about 22,000 players at 38.7 games per
  player ... four-dimensional Elo"); **lines 85-86** ("Elo was ahead of a four-dimensional Elo").
- **What the record says** (`mac2-unit-tang-elo-misspec`). It gives player counts and games per
  player only for tennis ("7k players, 52.5 games per player on average") and Hearthstone ("27
  players, 4,626 games per player"). For StarCraft it gives no player count and no games per
  player. It describes Elo2k as "a k-dimensional vector per player" and never states k, so
  "four-dimensional" is not carried. The figures appear in `unit-strength.md` (lines 81 and 171)
  with no record support.
- **Correction.** Following discipline section 8 (correct toward the substrate), re-read Tang et
  al. (dataset table and Elo2k setup), add the StarCraft player count, games per player and the
  value of k to the attestation, then keep the figures. If they cannot be confirmed, write
  "online scalar Elo had lower log loss than a k-dimensional Elo (Elo2k)" and drop "22,000" and
  "38.7".

### M9. The "unshrunk" label on Tang et al.'s per-pair baseline conflicts with an uncited record of the same paper (job d)
- **Lines 77, 86, 245, 328-329, 493, 693, 773.** The per-pair baseline is called "the unshrunk
  running pair rate" or "unshrunk pair rate", and the P1 row and decision relevance call it "its
  unshrunk parent". Finding 1's absence claim (lines 72-80) and the disconfirming bullet at line
  446 ("stands for unshrunk per-pair estimates") lean on that label.
- **What the records say.** `mac2-unit-tang-elo-misspec` (full text) has "'Pairwise' (empirical
  pairwise win rate to date)". It does not say "unshrunk", and the Limits note (line 773) admits
  the appendices that would show how unseen pairs are handled were not read.
  `msa-estimation-elo-sparsity` (the same arXiv paper, search-summary, carried as
  references.md 204, uncited) has "Pairwise (regularized empirical win rate per pair, N(N-1)/2
  parameters)". In addition, `mac2-pair-chen-joachims-bladechest` defines its naive per-pair
  baseline with add-one smoothing, "Pr(a beats b) = (n_a+1)/(n_a+n_b+2)". That is per-pair
  shrinkage toward one half, and it served as a baseline in every experiment, not only the
  35-unit simulation.
- **Correction.** Replace "unshrunk" with "empirical (whether regularised is unresolved: the
  full-text record says 'empirical pairwise win rate to date' [2003]; a summary-depth record of
  the same paper says 'regularized' [204] {confidence: search-summary})". Add this as an
  `{ambiguous: ...}` item under Limits. In finding 1's list of nearest checks, describe the
  blade-chest baseline as "an add-one-smoothed per-pair proportion (shrinkage toward one half)
  used as a baseline throughout [2102]". Then reword lines 446 and 493 ("untested for shrunk
  ones", "its unshrunk parent") so they do not depend on the label. Better still, re-read Tang
  et al. to settle the point and extend the attestation.

### M10. Contradiction 4 cites a record that carries neither Elo figure, and omits step-size sensitivity (jobs a, d; brief job 6)
- **Lines 354-355** ("another group's implementation scores 61.1% and 51.0% against 74.9% and
  52.4% for their tabular Elo [mac2-pair-lin-counter-tables]{2104}"); **line 249** (the P5 row,
  "trails Elo [2104]").
- **What the records say.** `mac2-pair-lin-counter-tables` carries mElo2 61.1 and 51.0 only.
  "74.9" (tabular Elo, Hearthstone) is in `mac2-unit-lin-counter-tables` (Table 5). "52.4"
  appears only in `mac2-unit-lin-elo-rcc`, a different paper (Lin and Wu), as "Age of Empires II
  ... Elo 52.4". That paper also reports "Elo (K = 0.1) 81.3" on Hearthstone and "64.7" on Age of
  Empires II, and notes "plain Elo's result depends on its step size K (K = 16 gave 74.9; K = 0.1
  gave 81.3)".
- **Correction.** Cite 74.9 to [2010], and 52.4 to `mac2-unit-lin-elo-rcc` {2011} as a second
  paper by an overlapping group. Add: "with a smaller step size the same group's Elo scores 81.3
  and 64.7 [2011], so the gap depends on tuning". In the P5 row, cite [2010] [2011].

### M11. The player-adjustment magnitudes are mislabelled and range-trimmed (jobs a, e)
- **Lines 165-167** (finding 5: "Reported sizes of a player adjustment run from about 0.2 points
  per game in chess ... to about 3.5 points for one deck"); **line 380** (C9: "left about 0.2
  points per game"); **lines 395-396** (C11: "per-deck effects up to 3.55 points").
- **What the records say.**
  - `mac2-pilot-chessbase-best-by-test`: "The coefficient on the e4 variable is 0.002... you would
    score 2 more points per 1,000 games"; "0.20% instead of 0.22%". That is 0.2 percentage points
    of score, or 0.002 points per game, not 0.2 points per game. It is also the residual
    first-move effect after adjusting for rating, not the size of the player adjustment.
  - `mac2-pilot-hs-dr279` (search-summary): "largest gain Miracle Rogue 3.55%; largest losses
    Cleave Hunter -4.64% and Dragon Druid -4.62%; 'at MOST about 3.5% up or 4.5% down'; 'the
    average effect is more like ±1.75%.'"
- **Correction.** Finding 5: "After adjusting for the rating gap, one chess analysis found a
  residual first-move effect of about 0.2 percentage points of score (2 points per 1,000 games),
  reversing the raw preference [2208]; a forum analysis of one card game found per-deck changes
  between two rank groups from +3.55 to -4.64 points, averaging about 1.75 [2209] {confidence:
  search-summary}." C9: "left about 0.2 percentage points". C11: "per-deck effects from +3.55 to
  -4.64 points". Note that the larger magnitude exceeds the 3.4-point judgement in the other
  position.

### M12. "A bootstrap cannot measure uncertainty for a pair observed once" removes the source's parametric exception (job e)
- **Lines 284-286.**
- **What the records say.** `mac2-unit-ragain-eb-pairwise`: "a block bootstrap fixes the pairs
  but a pair seen once or with a unanimous record has no resampling variance; a parametric
  bootstrap works around this." `mac2-cell-ragain-eb-pairwise`: a non-parametric bootstrap
  cannot find the variance ... "the parametric bootstrap is 'significantly more effective'".
- **Correction.** "A resampling (non-parametric or block) bootstrap cannot measure uncertainty
  for a pair observed once, because every replicate repeats the one result; a parametric
  bootstrap from the fitted model avoids this [2001] [2311]."

### M13. Ragain et al. cited as evidence that shrinkage beats raw pair rates (jobs a, b)
- **Lines 454-455.** "Shrinkage beats raw rates at small counts. For: ... sport pairs
  [mac2-cell-ragain-eb-pairwise]{2311}."
- **What the record says** (`mac2-cell-ragain-eb-pairwise`): "The paper shrinks rating
  parameters of a structural (Bradley-Terry / Rasch) choice model, not individual pair cells."
  The comparison is shrunk against unshrunk one-strength maximum-likelihood estimates, not shrunk
  against raw rates.
- **Correction.** "For: batting [1218]; for one-strength parameters on sport leagues, shrinkage
  beat the unshrunk maximum-likelihood fit (not raw pair rates) [2311]."

### M14. The "superficially similar" quotation reverses the source's point (job e)
- **Lines 465-467.** It is given as evidence against "Plug-in intervals under-cover": "with 71
  units a point-estimate analysis was 'superficially similar' to the full one
  [mac2-cell-bda3-hierarchical-binomial]{2305}."
- **What the record says.** The quotation continues: "But key differences remain, notably that
  posterior variability is higher in the full Bayesian analysis, reflecting posterior uncertainty
  in the hyperparameters." In other words, the point-estimate analysis understates variability,
  which supports the claim it is cited against.
- **Correction.** Move the citation to the "for" side, or give both halves: "with 71 units a
  point-estimate analysis was 'superficially similar' to the full one, but posterior variability
  was higher in the full analysis [2305]".

### M15. Finding 8's coverage range is one estimator's range presented as general (jobs a, c, e)
- **Lines 200-203** ("in a 15-area normal simulation at nominal 95% they covered 88.1% to
  93.1%"); **line 28** (key finding 6: "Plug-in shrinkage intervals under-cover in normal-model
  studies").
- **What the record says** (`mac2-cell-yoshimori-lahiri-ebci`, Table 1): "Cox-type intervals
  covered 88.3%-93.8% with the Wang-Fuller estimator of A, 88.1%-93.1% with REML, and
  93.7%-94.8% with the Li-Lahiri estimator"; Conclusion: "choices of the estimator of A and the
  bootstrap replication B appear to be important". The cell brief gives "88%-95% across methods"
  (`cell-priors-and-intervals.md` line 128).
- **Correction.** "covered 88.1% to 93.8% with two estimators of the between-area variance and
  93.7% to 94.8% with a third that is strictly positive; the source says the choice of estimator
  matters". In key finding 6, write "can under-cover, by an amount that depends on how the prior
  variance is estimated".

### M16. "Interval-coverage results are all for normal models" ignores held-out and binomial coverage evidence in the corpus (job d)
- **Line 781** (Limits); also **lines 174-185** (finding 6) and **lines 197-198** (finding 8:
  "those cases are not binomial").
- **What the records say.**
  - `mac2-cell-jensen-baseball-hier`, Table 1 (559 players, 2006 holdout): "full model RMSE 5.30
    with 80% predictive interval coverage 0.855 ...; a version without position or elite-indicator
    structure RMSE 6.87, coverage 0.644". This is a hierarchical shrinkage model's interval
    checked on a later season, for count data. It is the only held-out coverage check in the
    corpus and is not cited for coverage.
  - `mac2-cell-nchs-presentation-standards` attributes to published simulations that the Wald
    interval for a binomial proportion has "true coverage under 95% and 'greater undercoverage
    for smaller and larger proportions'".
- **Correction.** Limits: "The empirical-Bayes interval coverage studies read are for normal
  models; one hierarchical count model's 80% predictive intervals covered 85.5% of a later
  season, and 64.4% for a reduced model [2312]; Wald intervals for single proportions are
  reported to under-cover [2313]." In finding 6, add Jensen et al. as the one interval checked on
  later results (not for a pair probability). Experiment 7 can cite [2312] as precedent for the
  held-out version.

### M17. Contradiction 3, Position B, drops the source's own softening (job e)
- **Lines 346-348.** "with 'more than 1000 per pair' for strong convergence in a three-player
  simulation".
- **What the record says** (`mac2-pair-hamilton-elo-intransitivity`, section 7.1): "A
  substantial number of games are required for strong convergence (more than 1000 per pair) but
  we get a very clear indication much, much earlier".
- **Correction.** Add: "though the authors report 'a very clear indication much, much
  earlier'". With this restored, the gap between positions A and B is narrower than the entry
  now suggests, and the `qualifies` label still fits.

### M18. Key finding 2 states as fact that the StarCraft II data "partly overlap" (jobs a, b)
- **Line 24.** "with one game (StarCraft II) as the exception in two papers whose data partly
  overlap".
- **What the records say.** `mac2-pair-chen-joachims-bladechest` gives "StarCraft II (aligulac)
  ... WoL ... HotS" with no years. `mac2-pair-lee-chen-skewsym` gives "StarCraft II (Heart of the
  Swarm)" and names no source. `mac2-unit-lee-chen-nontransitive` gives "professional players,
  2010 to 2016". No record says the data overlap. The body hedges this ("may share data", line
  780; an `{inferred}` at lines 334-335). The key finding does not.
- **Correction.** "in two papers that both use StarCraft II Heart of the Swarm professional
  records {inferred: possibly overlapping; neither record states its overlap with the other}".

## Minor findings

- **m1 (marker, brief job 7). Line 190.** `[msa-practice-sixprizes-matchup-model]{112}` is a
  search-summary record (lint flags it as reduced-substrate) but carries no `{confidence:
  search-summary}`. It is the only reduced-depth citation in the synthesis without a marker. Add
  the marker after `{112}`.
- **m2 (a). Lines 103-105.** "every method sits near 51% on test". Both Lin records give League
  of Legends test accuracy "51.1, 50.9, 53.6, 51.1, 51.0"; linear Bradley-Terry is 53.6 and
  highest. Fix: "methods sit between 50.9% and 53.6% on test, with linear Bradley-Terry highest".
- **m3 (a). Line 339.** "comparisons per object of order n log n". `mac2-unit-fang-bt-survey`:
  "sparse regimes where the number of comparisons is typically of O(n log n)", which is the total
  count, about log n per object. Fix: "total comparisons of order n log n (about log n per
  object)". The unit brief (line 182) has it right.
- **m4 (e). Lines 364-365.** "Glicko-2 at 10 to 15". The record (`mac2-unit-glickman-glicko2`)
  says "moderate to large, say an average of at least 10-15". Fix: "at least 10 to 15".
- **m5 (brief job 6). Lines 784-787.** "9.1% with the parametric bootstrap without blocks" is in
  no record. `mac2-pair-ragain-eb` and `mac2-cell-ragain-eb-pairwise` both give NBA 8.8% for the
  parametric block bootstrap (0.0104 to 0.0095). `mac2-unit-ragain-eb-pairwise` gives "MSE .0104
  versus .0094 (9.1% better)" and names no method. Fix: "two records give 8.8% (parametric block
  bootstrap, 0.0095); a third gives 9.1% (0.0094) without naming the method; the cause is
  unresolved". Better: re-read Fig 1 and correct the unit record.
- **m6 (b). Lines 63-64.** "Five papers were read separately by two specialists". Ragain et al.
  was attested three times (unit, pair, cell). Fix: "Five papers were read by more than one
  specialist (Ragain et al. by three)".
- **m7 (a). Lines 180-181.** "the low-rank guarantees are averages over the table with unstated
  constants". `mac2-pair-lee-chen-skewsym`, Appendix A.1: a max-norm (largest-entry) bound under
  stronger assumptions (Theorem 11), "with absolute constants not given numerically. This is a
  bound on the largest entry error, not a per-entry interval." Fix: "are averages over the table,
  or under stronger assumptions a bound on the largest entry error, with unstated constants; none
  is a per-cell interval".
- **m8 (a). Lines 193-194.** "a cell that departs from the low-dimensional structure is the
  'spiky' case the theory excludes". `mac2-pair-davenport-onebit` describes the bound
  ||M||_inf <= alpha as a non-"spikiness" condition: the probability of seeing +1 or -1 "does not
  depend on the dimension". That is a bound on entry size; departure from low rank is handled by
  the nuclear-norm term. Fix: "the theory assumes the matrix is approximately low rank and that no
  entry is extreme ('non-spiky'); a cell far from the low-rank fit is outside the first
  assumption".
- **m9 (d). Lines 215-220** (finding 9's "by symmetry" and under-dispersion inferences). More
  direct attested support exists and is not cited. `mac2-cell-efron-tweedie-selection` section 3
  simulates "20 largest and 20 smallest z", with the correction "quite effective in both groups",
  so raw extremes are biased at both ends. `mac2-cell-hull-kolesar-shrink-responsibly` section
  5.5 says unshrunk estimates "tend to be more dispersed" and shrunk ones "less dispersed, ...
  biases typically running in opposite directions" for a fraction below a cutoff. Cite both; keep
  `{inferred}` only for carrying this over to a minimum. The Hull and Kolesár downward-bias
  statement also carries a condition ("unless high-standard-error units are less likely to be
  outliers") that line 218 drops.
- **m10 (a). Lines 224-227** (unobserved-pair minimum inference). The conclusion holds for point
  estimates, and only if the row level is an average over the observed pairs. An interval-based
  report (for example, a lower bound) could still flag the pair. Add "as a point estimate" and
  state that condition.
- **m11 (a). Lines 334-335** (C1 inference "same game's public records over similar periods").
  The blade-chest record gives no years. Soften to "both use StarCraft II Heart of the Swarm
  professional records; overlap is not stated".
- **m12 (c). Lines 374-377 and 385-391.** The relation labels `ambiguous` (C8) and `contested`
  (C10) are epistemic markers, not relation types in the discipline's vocabulary (contradicts,
  tension, qualifies, incommensurable, sublation). C8 is also within one source (two games in one
  paper). Fix: label C10 `incommensurable` or `tension` and keep `{contested: ...}` as a marker;
  move C8 out of Contradictions into finding 5, or label it `tension` with the
  `{ambiguous: ...}` marker.
- **m13 (c).** Missing from Contradictions: the pilot brief's "Skill share in one source across
  snapshots" (`mac2-pilot-hs-dr279`: skill about 50% of skill-plus-meta against about 70% in the
  previous report). It is a single-source change over time; carry it as a one-line `tension`
  with `{confidence: search-summary}`, or note in Limits why it was left out.
- **m14 (e). Lines 343-345** (C3 Position A). `mac2-pair-singh-davidov-cyclic` continues:
  "identifying the exact cyclic structure, i.e., support recovery, remains challenging unless m
  is large". Add this clause.
- **m15 (e). Lines 404-405** (C13, Morris and Lysy). The record limits this to the
  equal-variance case and notes that the 0.5% undercoverage at k = 20 "does not account for the
  posterior skewness ... which is considerable when y_i is one of the extreme observations". Add
  "equal variances; skewness at extreme units not accounted for".
- **m16 (a, d). Line 29 and line 187.** Key finding 7: "No source compares treatments of an
  unobserved pair." `mac2-unit-lin-counter-tables` Table 5 (tabular methods, unseen pairs scored
  wrong) set against Table 1 (models that generalise) is a comparison on pairs unseen in
  training, with labels taken from dataset pair averages. Fix: add the body's qualifier, "against
  later results".
- **m17 (a). Line 160** (finding 5 heading, "Who was playing is unaddressed for card-game pair
  data"). `mac1-obs-ramos-pokemon-provenance` bounds a uniform skill-bias correction over a card
  game's full matchup matrix; `mac2-pilot-hs-dr279` estimates per-deck skill effects. Fix:
  "No joint player-and-strategy model has been applied to card-game pair data; the nearest are
  a sensitivity bound [1012] and a forum skill-band estimate [2209]".
- **m18 (b). Line 252** ("Demonstrated on wages, hockey, soccer, two games"): soccer is uncited
  (the pilot brief's soccer source is `msa-gappilot-kharrat-soccer-pm`). **Line 559** ("Documented
  as practice") is uncited for no pair layer (the unit brief cites `msa-practice-seemeta-tft`
  {113}). Add the citations, or drop "soccer" and "Documented as practice".
- **m19 (b). Lines 534-535.** "theory warning of bias in either direction when the proxy is
  affected by the strategy". `mac2-pilot-elwert-winship` says conditioning on a proxy "affected
  by S and U ... induces endogenous selection bias", and controlling for one that affects the
  outcome gives "overcontrol bias". It does not say "either direction". Fix: "theory warning that
  such a proxy can induce selection or overcontrol bias".
- **m20 (h). Lines 295-296.** "Latent-vector and low-rank models have nothing for a unit with
  no matches except through unit features [2104]". `mac2-pair-lin-counter-tables` does not
  record unit features or scoring of unseen compositions (the pair brief, line 93, asserts it).
  Add the passage to the attestation, or cite only for the dataset composition counts.
- **m21 (a). Line 710.** "a memorised per-pair proportion [2102]". The record says "whether the
  counts are per pair is not fully explicit in the definition", and the formula is add-one
  smoothed. Fix: "an add-one-smoothed proportion, apparently per pair [2102]".
- **m22 (f). Lines 761-762.** The quoted phrase "when pairing is not random" is the domain map's
  P6 row wording (lens). Name it: "The domain map's P6 description ('when pairing is not random')
  is broader than the source supports". This is not a citation of the lens as fact; it only
  needs attribution.
- **m23 (a). Lines 573-574.** "{inferred: ... pairs with two or more matches, which are the
  minority in a very sparse table.}" No record gives the share of observed pairs with two or more
  matches. Make it conditional: "which may be a minority in a very sparse table".
- **m24 (a). Lines 569-570.** "In one textbook example with 70 units the moment estimate ... was
  about 10 and the posterior mode about 16.4". The moment estimate uses 70 historical
  experiments; the posterior mode uses J = 71. Fix: "70 historical units (moment estimate) and 71
  (posterior mode)".
- **m25 (non-recommendation).** Decision relevance sets asymmetric conditions. Adopting each
  alternative requires beating "the per-pair form ... by more than the resolvable difference"
  (lines 512-514, 561-563), while the per-pair retain list (lines 495-501) has no matching
  comparative condition. Add to the retain list: "that per-pair shrinkage is not behind the
  one-strength and opponent-blind alternatives on later matches by more than the resolvable
  difference". With that, neither side is the default.
- **m26 (b). Line 509.** "The only strategy-level evidence is from dense ladder data" is an
  absence claim phrased as a superlative. Rephrase: "The strategy-level evidence found is from
  dense ladder data". The same applies to "Interval-coverage results are all ..." (M16) and line
  211 ("with few trials"): `mac2-cell-ignatiadis-wager-ebci` reports partial identification for
  Binomial(20) and as n goes to infinity, so "for binomial data with unrestricted priors" is the
  accurate scope.

## Per-job index

- **(a) Semantic citation-chain walk.** M1, M2, M3, M4, M6, M7, M8, M10, M11, M13, M15, M18;
  m2, m3, m7, m8, m10, m11, m16, m17, m21, m23, m24. Every number in the ten cross-facet findings
  and the seven key findings was walked to the attestation. The remaining numbers check out:
  - Tang et al.'s log losses for Elo, Elo2k and Pairwise on tennis, StarCraft and Hearthstone.
  - The Lin Table 1 values for WinValue, BT, NRT, PairWin and NCT on Hearthstone and Age of
    Empires II.
  - Clegg and Cartlidge's 0.214, 0.2113, 0.2130 and 12,052.
  - Kiraly and Qian's -1.0123, -0.9969 and -0.9797.
  - The MOBA accuracies (55.62, 58.82, 59.16, 59.53; +1.42 and +0.13).
  - Lee and Chen's 0.766, 0.713, 1,958 and 1.9%.
  - The Armstrong 74%, Yoshimori and Lahiri's 78.1 to 88.0 and 94.7, and the Hoff and Armstrong
    quotations.
  - Brown's 0.127, 0.164, 0.212, 0.593 and 0.902; Jensen's 4.41, 4.40, 7.82, 7.33, 2.62, 4.15 and
    4.62.
  - The Pokémon 75.1 and 63.09; Morris and Lysy's 94.5.
  - The arithmetic inferences (0.16; 0.025 to 0.975; 0.26 to 0.74; 0.022 and 0.011; the sample
    size formula).
- **(b) Claim shapes the lint missed.** M3, M13, M18; m6, m18, m19, m26. The 43 lint warnings
  were used as leads. The decimal-with-attribution flags at lines 89, 103, 130, 341, 441 and 706
  are false positives. The superlative flags at lines 209, 359 and 366 are quotations or
  descriptive and are acceptable. Line 509 is m26. Lines 554 and 626 are acceptable (an inference
  and an experiment instruction).
- **(c) Smoothed contradictions.** M5, M7, M15; m12, m13. Each brief's Contradictions section
  was compared with the parent's 17 entries. The unit-strength entries 1, 3, 4 and 5 map to C1,
  C5, C6 and C2; entry 2 is missing (M5). The pair-structure entries 1, 2 and 4 map to C3, C4 and
  C7; entry 3 is missing (M5). The pilot entries 1, 2, 3, 5 and 6 map to C10, C8, C9, C11 and
  C12; entry 4 is missing (m13). The five cell entries map to C13 to C17. Labels follow the briefs
  except as noted in m12.
- **(d) Relevance weighting and uncited attestations.** M3, M6, M9, M10, M16; m9, m16. The
  uncited attestations that bear most on major claims are:
  - `msa-estimation-elo-sparsity` (M9).
  - `mac1-obs-horowitz-manski-bounds` and `mac2-pilot-lee-trimming` for finding 4 (M6); both are
    cited elsewhere in the synthesis.
  - `mac2-unit-lin-elo-rcc` (M10).
  - `mac2-pair-spearing-baseball` (M3).
  - The coverage table in `mac2-cell-jensen-baseball-hier` (M16).

  Absence claims that held against all 78 records: finding 1 (in the narrow form "toward a
  unit-level value"), no joint player-and-strategy model on card-game pair tables, no measurement
  of results-dependent pairing on real tournament pair estimates, no comparison of
  unobserved-pair treatments against later results, no source sizing matches needed for sparse
  strategy data, no user study of suppression, and no source treating a rule change that shifts
  every unit at once.
- **(e) Quote-context walk.** M11, M12, M14, M15, M17; m4, m14, m15. The other verbatim
  quotations are used within their source framing: Crippa ("do not depend on the realized
  values"; "Sequential elimination tournaments ..."), Elwert and Winship ("no universal
  solution"), Gramacy et al. ("Most players do not stand out ..."), Tang et al. ("regret becomes
  the dominant factor"), Efron ("immune to selection bias", correctly placed in the oracle case),
  AKM ("reduced, but not eliminated"), Lin ("calculated based on the average pairwise win value";
  "clear overfitting") and Clegg and Cartlidge ("one meeting cannot establish ...").
- **(f) Analytical-tier inheritance.** The domain map and the first comparison are never cited as
  `[handle]{N}`. They appear only as an index of row labels (line 240), in frontmatter `related`
  (as `extends`), and as the frame for the "possibly new" list (line 727). The one finding is m22
  (unattributed lens wording). The specialist briefs are named as files, never cited as sources.
- **(g) Line and section reference walk.** Nothing found. Internal cross-references (findings
  6 to 9; contradictions 1, 2, 3 and 14) all resolve. The synthesis cites handles, not
  page or section ranges; "(introduction only read)" at line 142 matches the Foucart record.
- **(h) Substantively thin attestations.** M8 (Tang et al. lacks the StarCraft dataset sizes and
  the value of k); M9 (two records of Tang et al. disagree on regularisation); m5 (the unit
  Ragain record's NBA figure disagrees with the pair and cell records); m20 (the pair-lin record
  lacks the unit-features passage). `mac2-pair-foucart-weighted-mc` is thin (introduction only),
  and the synthesis says so. No cross-facet finding rests on a reduced-depth record alone; the
  eight mac2 reduced records cited all carry markers (hs-dr279 at lines 167 and 396; pokemon at
  314, 471 and 746; spearing at 738; pav at 744).

## Brief-specific asks

- **Ask 6 (paired records).**
  - Hamilton (unit/pair): agree on the specifics used; each specific is cited to the record that
    carries it.
  - Lee and Chen (unit/pair): agree; the pair handle carries everything cited.
  - Balduzzi (unit/pair): the unit record did not read the mElo results; the synthesis correctly
    cites the pair record for the Go cycle.
  - Lin (unit/pair): agree on Table 1. The pair handle is wrongly cited for the Elo figures
    (M10).
  - Ragain (unit/pair/cell): disagree on the NBA figure (m5). The unit and cell records both
    carry the parametric-bootstrap exception that line 285 drops (M12).
- **Ask 7 (markers).** All 8 reduced mac2 records were checked. The only miss is a carried
  search-summary record (m1).
- **Ask 5 (non-recommendation).** No sentence ranks approaches or tells the data owner what to
  do. One framing asymmetry (m25) and one superlative-shaped absence claim (m26).

## Not checked

- The underlying fetched sources. Every check stops at the attestation tier, so where an
  attestation itself misreads its source, this pass would not catch it. M8, M9 and m5 name the
  places where a re-read of the source is the right fix.
- The four specialist briefs in full. Read in full: their Contradictions sections and absence
  statements. Read partly: targeted lines. Not read: their scenario traces, evidence tables and
  disconfirming sections, beyond the lines grepped.
- Bibliographic metadata in `references.md` (URLs, dates, venues) against the attestations.
- Carried msa-*/mac1-* records not cited in the synthesis, other than msa-estimation-elo-sparsity
  and msa-estimation-mnar-ranking. Examples: msa-estimation-hs-skill-dr278,
  msa-estimation-counter-compositions, msa-estimation-eb-pairwise, msa-gappilot-kharrat-soccer-pm,
  msa-gapchoice-*, and the Smith and Winkler erratum record.
- Lint itself was not re-run; lint-parent.txt was taken as given.
