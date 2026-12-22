---
id: methodology-review-deck-rankings-taxonomy-eras
kind: feature
stage: drafting
tags: [methodology-review-controller, methodology-review]
parent: null
depends_on: []
release_binding: null
gate_origin: null
created: 2026-12-19
updated: 2026-12-19
---

# Methodology review: Deck Rankings method, archetype/camp taxonomy and stable eras

Loop record for a `research-pipeline:methodology-review`. This item is a review controller: it is
not designed, implemented or release-bound. It stays at `drafting` while the review is open.

## Charter

Operator answers recorded 2026-12-19 (operator, in session).

- **(operator) Scope:** coordinated review of the Deck Rankings method plus its upstream inputs,
  archetype/camp labelling and stable-era detection, feeding one combined decision. Excluded by
  scope choice: sideboard advisor, deck generation, goldfish simulation, ingestion mechanics,
  visual design of the page.
- **(operator) Decisions the review may put on the table:** (D1) estimator and priors for matchup
  cells; (D2) field model; (D3) decision rule; (D4) validation protocol. Taxonomy and era choices
  are in scope: (D5) deck labelling and unit of analysis; (D6) which history is admissible
  evidence (era windowing). The operator confirmed on 2026-12-20 that the review may propose
  changes to D5 and D6 themselves.
- **(operator) Research settings:** mixed scope authority, standard verification, at most five
  complete root assessment rounds including the first.
- **(operator) Reviewer models:** latest AI models. Claude Fable 5.2 drives; the newest available
  Codex model is the cross-model challenger and assessor through `peeragent:peer`, with the
  fresh-context fallback recorded if it is unavailable.
  Codex CLI updated 0.160.1 to 0.179.0 on 2026-12-19 at the operator's request; its refreshed
  model list ranks `gpt-6.3-astra` first, so reviewer passes request that model per invocation
  (the global Codex default remains `gpt-6.1-sol`, unchanged). The installed peeragent wrapper
  (0.8.3) rejects that model; upstream 0.34.0 maps its `astra` alias to it. Operator decision
  2026-12-19: update peeragent first, then run reviewer passes through the wrapper. Codex passes
  wait on that update.
- **Users, jobs, outcomes (host, from `docs/VISION.md` and `docs/analysis/best-call-ranking.md`;
  operator to correct at the checkpoint):** a competitive Legacy player choosing what to play for
  an upcoming event. Jobs: read the current field; estimate how each deck performs against it;
  know each deck's worst realistic pairing; judge how much to trust each number. Outcomes:
  calls that hold up on later results, honest uncertainty, auditable provenance, low operating
  burden for one maintainer on a local machine.
- **Baseline:** `main` at `2ba217a153946dea6ae4747a24b88635b27e4c88`; method text in
  `docs/analysis/best-call-ranking.md` (updated 2026-09-05), `docs/VISION.md`, `docs/SPEC.md`,
  `docs/ARCHITECTURE.md`; code under `src/legacy_engine/advisory/` and
  `scripts/refresh_best_call_ranking.py`.
- **Fixed constraints (host reading, to confirm):** public tournament results only; published
  lists are not a census; small samples per pairing; ban and release disturbances; local, offline,
  reproducible page; no claims beyond evidence (honest-degrade principle).
- **Inherited design choices treated as hypotheses:** independent Beta posterior per cell;
  prior scale 1; 28-day half-life; minimum-posterior-mean floor; mirrors fixed at 50%; rule-based
  parent taxonomy with data-driven camps; certified per-entity stable eras; the frozen
  freeze/development/confirmation evaluation as the only validation.
- **Overlapping reviews:** none open. `feature-agency-page-methodology` (done) and
  `epic-best-deck-decision-trust` (done) are settled delivery, read as context.
- **Scenarios:** a deck with few results in a key pairing; a new deck appearing after a release;
  a ban that removes a top deck; a deck label that hides two builds with different matchups; a
  field that shifts between the last data and the event; a local field that differs from online
  results; a call that later results contradict (correction path).
- **Criteria:** outcome quality, evidence, uncertainty, human effort, correction and learning,
  operating burden, applicability.
- **Evidence feasibility (provisional, revisited at the checkpoint):** D1, D2 mixed (literature
  frames the options; choice between them here needs the project's own held-out scoring);
  D3 mixed (decision-theory literature plus operator preference); D4 literature-settleable for
  protocol shape, experiment-needed for power at this sample size; D5, D6 mixed.
- **Expected effort:** one domain-map scout; one cross-model completeness challenge; one to three
  comparison engagements (ranking; taxonomy; eras) with roughly 6 to 12 specialist dispatches in
  total; one pre-packet assessment and one to two round assessments. Information only, not a cap.
- **Required checks:** research verification (owner: `agentic-research:research-orchestrator`);
  completeness challenge and assessments (owner: this review, cross-model); knowledge-index
  refresh after new research artifacts (owner: `research-pipeline:knowledge-index`). Results are
  recorded here as they happen.

## Domain map

- **Alternative space:** in progress as Agentic Research campaign
  `.research/analysis/campaigns/metagame-strategy-advice-domain-map/` (registration in its
  `dispatch.md`; survey-landscape, mixed, standard; multi-path so all four gates fire). Awaiting
  the orchestrator's Checkpoint A (facet decomposition) as of 2026-12-19. Substrate check: earlier
  project research overlaps parts of the topic (superarchetype representation, change-point
  detection, subarchetype discovery, recurrent era intervals) but none is a domain map of approach
  families across the six jobs; those analytical briefs are lens only and are kept out of
  map-building. Previously: not yet built. No existing map covers the topic (checked
  `.research/analysis/` and the knowledge index, 2026-12-19). To be commissioned through
  `research-pipeline:scout` in domain-map mode.
- **Held-out check (kept out of map-building; named in earlier project briefs):**
  frequentist interval cells with sample-size display tiers (`docs/briefs/advisory-methods.md`);
  ranking by probability of being best under shared field draws (same brief);
  distance, dimension reduction and density clustering of decklists
  (`docs/briefs/subarchetype-discovery.md`); penalised offline segmentation and Bayesian online
  change-point detection (`docs/briefs/change-point-detection.md`).
- **Map version the sample draws from:** `parent.md` in the campaign above, draft of 2026-12-19
  revised the same day after verification (51 job-by-family entries; identifiers U, C, P, H, D, V;
  C6 retired). Verification gates and their re-checks are recorded in the campaign.
- **Frame:** dimensions A to Q as declared in the map; two approaches are one family when they
  achieve the job by the same principle and share values on those dimensions; generators were
  five independent specialist searches (one in-domain, four through adjacent fields).

### Project mapping (draft, 2026-12-19; host reading of `docs/SPEC.md`, `docs/VISION.md`, `docs/analysis/best-call-ranking.md`)

| Dim | Current method | Nearest map families |
|---|---|---|
| A unit definitions | expert-authored parent rules; camps and strategy clusters discovered from data behind statistical and domain gates, with curated overrides | U1 with U3 |
| B membership | hard single label in a three-level hierarchy | |
| C identity basis | component identity (plus a curated strategic-plan layer by function) | |
| D evidence origin | public tournament records | |
| E structure across pairs | none; each pair free | P2 |
| F borrowing | toward a model prediction (subject marginal; parent cell for camps; pre-disturbance value) | P2 |
| G who meets whom, who plays what | ignored in the served method | |
| H field model | latest-window tabulation with a 28-day half-life and bounded transition prior | C1 with decay |
| I boundary source | declared events and data-detected boundaries | H1 with H3 |
| J boundary form | hard cut, plus prior-based borrowing of pre-disturbance evidence | touches H5 |
| K boundary scope | per unit | |
| L objective | expected outcome and worst pairing, shown as two independent leaders with a Pareto set | D1, D4, D11 |
| M estimate error in choice | shrunk cells; intervals shown; no correction for picking the top estimate | |
| N output | ranked list and non-dominated set | |
| O object validated | probabilities; call stability across origins | V1 |
| P protocol | six rolling origins; sealed development then confirmation | V2, V3 |
| Q uncertainty | intervals | |

### Sample, revision 4 (2026-12-20; approved by the operator as revision 3, then extended with the four refresh-2 entries)

Drawn from the refreshed map (`parent.md`, 89 entries after refresh 2). Entries that share one principle are
grouped, so the sample counts principles, not identifiers. The first draft of 2026-12-19 is in
this file's history and in the challenge 1 report.

| Decision | Sampled principles | Simpler baseline |
|---|---|---|
| D1 estimator and priors | scalar latent strength (P3, with P4 as its sequential form); non-transitive structure (P5); low-rank completion (P12); joint unit-and-pilot effects (P10, with P7 stratification and P11 as its neighbours); partial identification (P6); no pair layer (P8); option-by-environment profiles (P15, partly found) | P1 raw cells, with P14 minimum-sample suppression; P2 with a pooled-mean prior as the current method's nearest variant |
| D2 field model | result-dependent publication: selection models (C8) and bounds (C9); reporting-delay nowcasting (C11); opponents met by round and record (C13, partly found); adoption responding to past results (C15, with C14 as a variant); trend dynamics (C3, with C4 as a variant); reweighting to a target population (C5); skill-weighted usage (C2, feasibility flagged); a set or scenario list in place of one forecast (C17, partly found) | C1 without decay |
| D3 decision rule | correcting the top estimate's optimism (D2); risk averaged over input uncertainty (D14); probability of being best (D15); tail-risk measures (D5); tournament attainment (D9); strategic response: equilibrium (D6), dynamical ranking (D7), bounded-depth reasoning (D8); abstention (D16); deferral (D18); worst-case regret as a D4 variant; threshold feasibility (D19) | a public-record scorecard read by a person (D11 without a ranking) |
| D4 validation | decision-value evaluation (V5) with bounded policy value (V11); forward ranking validation (V10); risk-coverage evaluation (V12); vintage evaluation (V15); overfitting accounting (V7); paired tests and power (V4); repeated-look monitoring (V17, with V8); synthetic ground truth (V16); negative controls (V14, partly found) | V9 within-sample resampling |
| D5 units | probabilistic classification (U2); topic models (U4); embeddings (U5); function-based grouping (U6); no grouping (U7); consensus labelling (U8); lineage (U11); behaviour-equivalence grouping (U10, by analogy); decision-relative partitioning (U12, partly found); clustering as the primary unit definition (U3); concept separated from criteria (U9) | U1 alone |
| D6 admissible history | evolving parameters (H4); agreement-weighted borrowing (H5); mechanism-scoped transfer (H6, partly found); reweighting under covariate shift (H7); recurring-regime retrieval (H8); weighting history hypotheses (H9); borrowing spread, not level (H11); declared-only against detected-only boundaries, and global against per-unit scope (H1, H3 variants) | H2 fixed window or decay |

Unsampled, with reasons. Evidence unavailable under the public-results constraint: P13 agent
simulation, D3 active sampling of new results, D13 opinion averaging, C7 and P9 practitioner
prediction and testing. Data feasibility not established, held for the operator: C10
capture-recapture and C12 occupancy (need several overlapping sources or repeated detection
records), C16 transportability (needs a declared difference structure and target observations).
C2 and P10 both need stable player identities; both are sampled with that feasibility question
asked first. Outside the single-event job: D10 hedging across events.
Serves a rule-maker in its documented form: D12. No fetched competitor-side use, lower expected
yield: D20 individualised rules, V6 forecasting tournaments, V13 error decomposition. Already the
current method in the form sampled above as the comparator: D1, V1, V2, V3.

Dimension values no sampled or current entry covers: D opt-in telemetry and platform-operator
data (unavailable); D agent simulation and own testing (outside the constraint); C behaviour
against opponents (U10 by analogy only); S a target pilot population (D20 unsampled); T imperfect
detection and overlapping sources (C10, C12 held); M sampled adaptively (D3 excluded).

Suggested order of depth research by expected decision yield (host view, for the operator):
first D2 with D3 and D4, where the current method rests on assumptions it records as unverified
(published lists as the field; ranking by point estimates; validating probabilities, not
decisions); then D1; then D5 and D6.

## Sample checkpoint

Presented on 2026-12-20; operator decided the same day (below). Map refresh 2 in progress; depth
research tranche 1 follows it.

### Completeness challenge 1 (2026-12-19)

Report: `docs/reviews/2026-12-19-methodology-review-completeness-challenge-1.md` (verbatim).
Challenger: Codex `gpt-6.3-astra` through peeragent 0.35.0 (updated from 0.8.3 at the operator's
request), one session across three staged inputs, stage 1 in an empty directory outside the
repository. Reported as blind with these residual cues: the frame's dimension values; the
challenger's own stored memory, not inspected.

Observed counts (no estimate of a total is supported): 70 blind entries, 48 in the first pass and
22 in the pushed second pass. After the challenger's own crosswalk: 27 absent from the map, 19 on
the map but unsampled, 24 sampled. The second pass supplied 18 of the 27 absences. Held-out
check: of four project families kept out of map-building, the map had two, partly had one and
missed one (ranking by probability of being best); the challenger's blind list had three and
partly had one. Of eight unsourced evaluator candidates the map missed six and the challenger
missed three.

Host adjudication (routine research judgement; the operator decides at the checkpoint):

| Finding | Bears on | Remedy |
|---|---|---|
| Observation process: result-dependent publication, bounded composition, capture-recapture, reporting delay, imperfect detection (2.5, 2.6, 2.8 to 2.10) | D2 | absent and decision-bearing: map refresh |
| Encounter distribution under record-dependent pairing (2.7) | D2, D3 | map refresh |
| Adoption transitions, imitation, online-to-event transfer (2.11, 2.12, candidate 9) | D2 | map refresh |
| Pilot effects: joint player and strategy effects, within-player comparison, heterogeneous effects, familiarity (3.8, 3.10, 3.12, candidate 11) | D1, D3 | map refresh |
| Local analogue estimation; simulation or self-play (3.9, candidate 5) | D1 | map refresh |
| History: component-scoped invalidation, conditional exchangeability, recurring-regime retrieval, modular inheritance, model competition (4.2, 4.7 to 4.10) | D6 | map refresh. Recurring-regime retrieval resembles the project's own certified recurrent intervals; the refresh establishes the outside family |
| Choice: integrated expected utility, probability of optimality (held-out), abstention, deferral, satisficing (5.2, 5.13, 5.10, 5.14, 5.12) | D3 | held-out family absent from the map: map refresh |
| Validation: ranking validation, bounded decision value, selective-advice evaluation, failure decomposition, negative controls, vintage reconstruction, synthetic ground truth, repeated-look monitoring (6.3, 6.9 to 6.13, 6.7, candidate 12) | D4 | map refresh |
| Units: behaviour-equivalence grouping, lineage reconstruction (1.8, 1.9) | D5 | map refresh |
| Exclusion of P8 (no pair layer) is circular: it protects the current worst-pairing output | D1, D3 | accepted: revise the sample to include P8 |
| Exclusion reasons for D7 and D8 do not hold: long-run support and finite reasoning depth are not covered by D6 or C7 | D3 | accepted: revise the sample or record a principle-level reason |
| U2 and U5 excluded as "same hard-label unit": discards probabilistic membership and context identity before comparison | D5 | accepted: revise the sample |
| P7 labelled "skill separation" overstates its sources | D1 | accepted: relabel; pilot-effect families come from the refresh |
| C7 and P9 need evidence outside public results | D2, D3 | accepted: keep as the practitioner baseline, labelled as using other evidence |
| Sample entries that share one principle (P3 with P4; P4 with H4; D4 with D5; D2 with V7) | all | accepted: count principles, not identifiers, in the coverage statement |
| Frame lacks dimensions for target population, observation mechanism, strength estimand, unit of historical transfer, information timing, decision commitment | all | the refresh asks specialists for these dimensions; the frame is revised with the map |
| Challenger missed three evaluator candidates (simulation, online-to-event transfer, synthetic validation) | all | these are unsourced probes, not known held-out families; all four project held-out families were at least partly recovered, so the challenge is not judged weak. The re-challenge uses a different cue |

### Map refresh 1 (2026-12-20)

Three specialist dispatches in the same campaign for the named gaps. The verified map of
2026-12-19 is kept as `parent-v1.md`; the refreshed `parent.md` (85 entries, dimensions A to Y)
passed verification of its delta on 2026-12-20: lint; adversarial read approved after one
correction round; isolated evaluation returned minor revisions, applied and re-checked by the
adversarial reader. Found for most candidates in their home fields; none of the
observation-process families has a fetched application to tournament data; seven candidates
were found only as analogues and are labelled partly found.

### Map refresh 2 (2026-12-20)

Ordered by the operator at the checkpoint. One specialist dispatch (`gap-refresh2`) for the four
decision-bearing absences from challenge 2. Result: borrowing spread but not level from other
data is a described approach in meta-analysis (H11); the other three were found only as nearest
approaches and are labelled partly found (C17 sets or scenarios in place of one forecast; P15
option-by-environment profiles; U12 decision-relative partitioning). None has a fetched
application to games. Verification of the delta: lint clean; adversarial read and a fresh
isolated evaluation both returned light revisions, applied as correction 5; re-check recorded in
the campaign. The evaluator dispatch for this delta carried a condensed statement of the
discipline, not the verbatim bundle the orchestrator prescribes; recorded as a deviation.

### Completeness challenge 2 (2026-12-20)

Report: `docs/reviews/2026-12-20-methodology-review-completeness-challenge-2.md` (verbatim).
A fresh Codex `gpt-6.3-astra` session with a different cue. Reported as cued, not fully blind:
the revised frame's dimension values carry findings of challenge 1, and Codex's stored memory
was not inspected.

Observed counts: 88 blind entries (62 first pass, 26 pushed second pass); 8 absent from the
refreshed map (7 after merging), 24 on the map but unsampled, 56 sampled. The second pass still
added four map gaps after merging. Held-out check: all four project families recovered at least
partly by both the blind list and the map. Challenge 1 had found 27 of 70 absent. These are
observed counts from one challenger each; no total is estimated and a quiet pass was not reached.

Host adjudication:

| Finding | Bears on | Disposition |
|---|---|---|
| Absent: borrowing only distributional prior information from old history while discarding its direction (4.12) | D1, D6 | decision-bearing; the current method's cross-era priors are a neighbour. Operator choice at the checkpoint: second refresh or recorded coverage limit |
| Absent: alternative future fields or exposure envelopes without one forecast (2.10, 2.14) | D2, D3 | decision-bearing; partly served downstream by D4, D5 and C9. Same operator choice |
| Absent: strategy-specific response to event characteristics without pair modelling (3.15) | D1 | decision-bearing; neighbour of P8. Same operator choice |
| Absent: local analogue or kernel estimation (3.9) | D1 | already researched in refresh 1 and not found beyond low-rank completion; recorded as a coverage limit |
| Absent: decision-relative partitioning of units (1.11) | D5 | same operator choice |
| Absent: common-reference comparison (3.12); adaptive allocation of computation (5.11) | D1; none | 3.12 merges into P3 when implemented with scalar strengths; 5.11 is procedural and bears on no recorded decision. Recorded as coverage limits |
| "Already the current method" exclusions hide untested variants (P2 pooled mean, U3 as primary definition, H1 and H3 scope and source, D4 regret, D11 shortlist) | D1, D3, D5, D6 | accepted: sample revision 3 restores these variants |
| "No estimator" as an exclusion reason depends on the current pipeline (D19 and others) | D3, D4 | accepted: reason withdrawn; D19 sampled; D20, V6, V13 unsampled for lower expected yield, stated as such |
| Feasibility applied inconsistently (C2 held, P10 sampled) | D1, D2 | accepted: both sampled with the identity-feasibility question first |
| P9 as baseline uses private testing | D3 | accepted: baseline is now a public-record scorecard read by a person |
| U10 excluded as partly found while other analogues are sampled | D5 | accepted: sampled by analogy |
| D14 may be decision-equivalent to the current rule under linear utility | D3 | carried into the commission packet as a question for the comparison |

Coverage statement (for the operator; not a claim of completeness). Relative to the frame A to Y
and two cross-model challenges with different cues: the refreshed map has 85 entries; sample
revision 3 covers every decision with several principles and a simpler baseline; seven blind
candidate principles remain absent from the map, four of them bearing on in-scope decisions and
not yet researched; held-out project families are all at least partly on the map; evidence
origins other than public results are excluded by constraint; three observation-process
families are held on data feasibility. Every map source was read at partial depth, and no
family's performance on tournament data is established by the map.

Evidence feasibility by decision: D1 mixed (structure and pilot questions need the project's own
held-out scoring; identity feasibility is a data check); D2 mixed, leaning experiment-needed (no
outside application to tournament data exists to read; the project's own data must show whether
publication depends on results); D3 mixed (decision-theory literature frames the rules; the
operator's objective decides between them); D4 literature-settleable for protocol shape,
experiment-needed for power at this sample size; D5 and D6 mixed.

Effort to date against the charter estimate (one scout, one challenge): one domain-map
engagement with 5 specialist dispatches; one refresh with 3; 2 verifier agents used across 9
verification passes; two three-stage cross-model challenges. Expected for depth research under
sample revision 3: three to six comparison engagements, roughly 12 to 24 specialist dispatches
plus verification, then one pre-packet assessment and one to two round assessments.

Operator response (2026-12-20, operator, in session, verbatim): "1) proceed with your
recommendations 2) run a second small map refresh. 3) yes". Recorded as: (1) depth research is
authorised on sample revision 3 in the recommended order, first tranche field model, decision
rule and validation (D2, D3, D4), then estimator (D1), then units and history (D5, D6); (2) a
second small map refresh for the four decision-bearing absences runs before that; (3) the review
may propose changes to deck labelling and era windowing themselves (D5, D6 are changeable
decisions, not only inputs). This authorises research and review artifacts only; every project
change still needs its own decision on its own finding.

The second refresh is small (four candidate principles) and is not treated as a material change
to the map or sample, so no third challenge is planned; this is the host's reading of the
operator's decision to proceed.

## Commission packets

### Commission packet — methodology-review-deck-rankings-taxonomy-eras/tranche-1 (D2, D3, D4)

Final as of 2026-12-20, after map refresh 2. Every dispatch references this packet by path.

- **Decision relevance (yield hypothesis):**
  - D2 field model. If outside practice shows that a field built from published lists is
    materially distorted when publication depends on results or arrives late, and that a
    correction or a bound is workable with public data, the decision between keeping the
    recency-weighted published-list field, adding bounds or a selection model, and modelling the
    opponents met by round and record changes. If no workable correction exists, retention with
    an explicit stated limit is supported.
  - D3 decision rule. If ranking by point estimates is shown to be optimistic in a way a
    correction, an uncertainty-averaged rule, a probability-of-best rule, a tail or attainment
    objective, abstention or deferral handles better for a one-event choice, the decision between
    the current two-leader rule (expected performance; best worst pairing) and an alternative
    changes. A question to settle: whether averaging risk over input uncertainty differs from the
    current rule at all when utility is linear in win rate.
  - D4 validation protocol. If decision-level evaluation, ranking validation, risk-coverage
    reporting, vintage reconstruction or overfitting accounting detect failures that
    probability scoring at rolling origins cannot, the decision on what the sealed protocol must
    score, and what may be called validated, changes.
- **Domain map:** `.research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md`
  (refresh 2, 89 entries). Sampled families, baselines and exclusions: the D2, D3 and D4 rows of
  "Sample, revision 4" above.
- **Evidence reuse:** the map's attestations (`msa-*`) at their recorded depth; earlier project
  research as lens only, never as a citation target: `docs/briefs/advisory-methods.md`,
  `.research/briefs/decision-useful-superarchetype-representation/` (sparse and selective
  evidence; validation and decision utility), `docs/analysis/best-call-ranking.md` (the method's
  own development and confirmation scores). The orchestrator's relevance checks own source
  selection.
- **Charter fields:** a competitive player choosing one strategy for an upcoming event from
  public results. Outcomes: calls that hold on later results, honest uncertainty, auditable
  provenance, low burden for one maintainer on one machine. Fixed constraints: public tournament
  results only; published lists are not a census; small samples per pairing; rule changes and
  releases; local reproducible report; no claim beyond the evidence. Hypotheses, not
  constraints: independent per-pair posteriors, the 28-day half-life, the worst-pairing floor,
  probability scoring as the only validation. Scenarios: thin pairing; new strategy after a
  release; a ban; a label hiding two builds; field shifting before the event; local field
  differing from online; a call contradicted by later results (correction path). Criteria:
  outcome quality, evidence, uncertainty, human effort, correction and learning, operating
  burden, applicability.
- **Evidence levels:** separate designed, documented, demonstrated and independently measured;
  a documentation gap is unknown, not absence; an application in another field is not evidence
  of working on tournament data.
- **Evidence feasibility:** D2 mixed, leaning experiment-needed: ask for the decisive
  measurement on the project's own data (for example how publication relates to finish), not a
  verdict. D3 mixed: literature frames the rules; the operator's objective decides. D4
  literature-settleable for protocol shape; experiment-needed for power at this sample size: ask
  for the power question's design.
- **Proposed dials:** intent `calibrate-external`; output_kind
  `[synthesis-brief, questions-list]`; scope authority mixed; verification standard
  (operator-confirmed 2026-12-19).
- **Required output section:** "Decision relevance", non-recommending. Per decision: the
  evidence by level with citations; the conditional (what would have to hold for adopting an
  alternative to be warranted, and what retaining the current method would need); the next
  evidence that would settle it.
- **Coverage asks:** seek maximum variation and disconfirming cases; read load-bearing sources
  at full text where obtainable (PDF text extraction works; the map was read at partial depth);
  record vocabulary differences; flag any source that opens a category absent from the map.
- **Privacy:** no private project content in public searches or external services.

### Commission packet — methodology-review-deck-rankings-taxonomy-eras/tranche-2 (D1), draft

Draft of 2026-12-20, not yet dispatched. The orchestrator's kickoff and Checkpoint A are real
turns with the operator. Every dispatch will reference this packet by path.

- **Decision relevance (yield hypothesis):** D1 estimator and priors. The current method gives
  each pairing its own Beta posterior centred on the deck's overall rate (strength 15) and a
  flat prior where no cell exists. The expanded-outcome evaluation in this record found that
  the deck's overall rate alone predicts later matches about as well as the served cells, and
  that neither is clearly better than 50%. If outside practice shows a structure that extracts
  pairing information from data this sparse (a scalar or sequential strength model, a
  non-transitive or low-rank structure, joint deck-and-pilot effects, partial identification),
  with evidence at comparable sparsity, the choice between keeping independent cells, replacing
  them with a pooled structure, and dropping the pairing layer changes. If the evidence shows
  such structures need far more data than 80% empty cells allow, the choice narrows to
  independent cells against no pairing layer, and to how missing cells should be treated.
- **Domain map:** `.research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md`
  (refresh 2). Sampled families, baselines and exclusions: the D1 row of "Sample, revision 4".
  P10 (joint unit-and-pilot effects) is sampled with the feasibility question asked first:
  whether public results carry stable player identities.
- **Evidence reuse:** the map's attestations at their recorded depth; tranche 1's synthesis
  `.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md` and its attestations
  (`mac1-*`) where they bear on shrinkage and selection; project documents as lens only, never
  as citation targets: `docs/briefs/advisory-methods.md`, `docs/analysis/best-call-ranking.md`,
  `.agents/skills/patterns/two-level-empirical-bayes.md`, and this record's analysis results.
- **Charter fields, evidence levels, privacy:** as in the tranche 1 packet above.
- **Evidence feasibility:** mixed, leaning experiment-needed. Literature can describe each
  structure and its data needs; whether any beats the row rate on this project's data is a
  measurement. Ask for the design of that measurement (the frozen origins and the expanded
  outcomes already exist), not a verdict.
- **Proposed dials:** intent `calibrate-external`; output_kind
  `[synthesis-brief, questions-list]`; scope authority mixed; verification standard.
- **Required output section:** "Decision relevance", non-recommending: evidence by level with
  citations; what would have to hold for each alternative to be warranted and what retaining
  the current estimator would need; the next evidence that would settle it.
- **Coverage asks:** maximum variation and disconfirming cases, especially reports of pooled
  structures failing or adding nothing on sparse paired-comparison data; full-text reads of
  load-bearing sources; vocabulary differences; any category absent from the map.

### Commission packet — methodology-review-deck-rankings-taxonomy-eras/tranche-3 (D5, D6)

Confirmed by the operator at kickoff on 2026-12-21 ("i confirm"). The orchestrator's kickoff and Checkpoint A are real
turns with the operator. Every dispatch will reference this packet by path.

- **Decision relevance (yield hypothesis):**
  - D5 units of analysis and labelling. The current method assigns each list one hard label in
    a three-level hierarchy, from expert-written parent rules plus data-discovered camps behind
    gates, and every estimate downstream treats that label as true and the unit as fixed. If
    outside practice shows that label error or the choice of grouping changes strength
    estimates or the resulting choice by a material amount, and that a workable alternative
    exists for lists of components (membership as a probability, a unit defined relative to
    the decision, lineage, grouping by behaviour against opponents), the decision between
    keeping hard expert-anchored labels, adding label uncertainty or a sensitivity check, and
    changing how units are drawn changes. If the evidence shows grouping choices rarely move
    the decision at this sample size, or that the alternatives need data the public record
    lacks, retention with a stated limit and a sensitivity check is supported.
  - D6 admissible history. The current method cuts history hard at declared events and at
    data-detected boundaries, per unit, and borrows pre-boundary evidence only through priors.
    If outside practice shows that a hard cut loses usable information or that a detected
    boundary is unreliable at these counts, and that a workable alternative exists (strength
    that evolves over time, borrowing weighted by agreement between old and new, transfer
    scoped to what a change touched, borrowing spread but not level, weighting several history
    hypotheses), the decision between keeping hard per-unit cuts, softening them and replacing
    them with a time-varying model changes. If hard cuts with prior borrowing are shown to be
    close to the alternatives at comparable sample sizes, retention is supported.
- **Domain map:** `.research/analysis/campaigns/metagame-strategy-advice-domain-map/parent.md`
  (refresh 2). Sampled families, baselines and exclusions: the D5 and D6 rows of "Sample,
  revision 4".
- **Carried in from tranches 1 and 2** (each to be placed against the map, and reported as a
  possibly new category if it does not fit): detecting a release or boundary from turnover in
  field shares; indexing how severe a rule or content change is; paired-comparison models
  whose strengths vary over time (map row H4), with the interaction between the evidence
  window and drift; the effect of label error on paired-comparison estimates; whether two
  directions of one pairing can come from different windows (review finding METH-013 found
  the served estimates of a pairing do not sum to one).
- **Evidence reuse:** the map's attestations at their recorded depth; the tranche 1 and 2
  syntheses and their attestations (`mac1-*`, `mac2-*`) where they bear on drift, windows and
  units; project documents as lens only, never as citation targets:
  `docs/analysis/best-call-ranking.md`, `docs/briefs/ingestion-archetype-contracts/`, the
  archetype rules, and this record's analysis results.
- **Charter fields, evidence levels, privacy:** as in the tranche 1 packet above.
- **Evidence feasibility:** mixed. Literature can describe each family and what it needs; how
  much the current labels and cuts move this project's estimates and calls is a measurement on
  data the project already holds (relabel or regroup, move or soften a boundary, recompute).
  Ask for the design of those measurements, not a verdict.
- **Proposed dials:** intent `calibrate-external`; output_kind
  `[synthesis-brief, questions-list]`; scope authority mixed; verification standard.
- **Required output section:** "Decision relevance", non-recommending: evidence by level with
  citations; what would have to hold for each alternative to be warranted and what retaining
  the current labels and cuts would need; the next evidence that would settle it.
- **Coverage asks:** maximum variation and disconfirming cases, especially reports where finer
  or probabilistic units, or time-varying strengths, added nothing or did worse than a fixed
  grouping and a fixed window; full-text reads of load-bearing sources; vocabulary differences;
  any category absent from the map.
- **Expected effort (information, not a cap):** one multi-specialist engagement of about four
  specialists, the same gates as tranche 2 (lint, adversarial read, isolated evaluation,
  spot-check), then one independent assessment of the draft findings. Tranche 2 needed three
  adversarial rounds and two evaluation rounds.

## Rounds and assessments

Round count 1 of 5.

- Round 1 (2026-12-22 UTC): fresh Codex assessor (`gpt-6.3-astra`, peeragent job `20261222T183130Z-67c35e2f`), whole charter D1 to D6 on `main` at `2ba217a`. Outcome: **Awaiting decision**. Nine unresolved major findings (METH-001, 002, 005, 006, 008, 013, 014, 017, 018); one new (018), one raised (014). Report: "Round 1 assessment" below and `scripts/methodology_review/codex_assessment_7_round1.md`.

## Findings and decisions

### Operator decisions, tranche 1 packet (2026-12-20 UTC)

The packet asked four things: (1) authorise a read-only analysis package for METH-001, 002,
005, 006 and 008; (2) state the objective for METH-003; (3) accept retention of the field model
for METH-004; (4) accept deferral of the METH-007 documentation note. The operator's whole
reply was: "yes i authorize, let's continue."

| Decision | Recorded response | What it authorises |
|---|---|---|
| 1. Analysis package (METH-001, 002, 005, 006, 008) | Accepted, explicitly. | Two read-only analyses written up in this record: a known-truth simulation shaped like the project's data (floor rules, top-pick optimism) and a new, unsealed expanded-outcome evaluation over the round records held for the confirmation dates, with constant and marginal baselines, intervals and call follow-up coverage. No change to the method, the page, the code or the sealed evaluation artifacts. |
| 2. Objective (METH-003) | Not answered. The reply names no objective. | Nothing. Open; asked again with the analysis results. |
| 3. Field model (METH-004) | Host reads "yes" as accepting the recommendation to retain. This is the host's reading of a one-line reply, open to correction. | Nothing changes. The measured sensitivity stands as the stated limit; the publication-against-finish measurement is not authorised. |
| 4. METH-007 | Host reads "yes" as accepting deferral, same caveat. | Nothing. Held for a later delivery batch. |

### Draft findings, tranche 1 (D2, D3, D4), 2026-12-20 UTC — pre-assessment

Status: drafted by the host from the tranche 1 research
(`.research/analysis/campaigns/metagame-advice-comparison-t1/parent.md`) and read-only host
measurements on `decks/deck-rankings.html` (refreshed this session, corpus through 2026-11-29)
and a scratch copy of `data/legacy.duckdb`. Each was checked against the current project text
named in it. None has been presented to the operator as supported; the step-4 assessor reports
each as supported, uncertain or withdrawn. IDs are stable and qualified by this review
(`MR-DRTE`). No project change is authorised by any of this.

Severity uses the skill's definition: a major finding has evidence of a material threat to an
agreed outcome or consequential decision (invalid method, missing necessary capability,
unjustified burden or decision-blocking uncertainty).

#### MR-DRTE/METH-001 — The floor call favours decks with little evidence (D3) — draft severity: major

- **Observation.** The floor is the minimum posterior mean over every non-mirror opponent with
  positive field share (`src/legacy_engine/advisory/deck_ranking.py`, `floor_candidates` and
  `min(...)`; runbook decision 1). A cell with no results keeps its prior mean. A deck is
  eligible when it has at least one cell with direct results and positive presence
  (`eligible = direct_cells > 0 and presence > 0.0`); no minimum applies to the cell that sets
  the floor. A deck with few results therefore has cells that sit near their priors and a high
  minimum, while a deck with many results has cells that spread and a low minimum.
- **Evidence (host measurement, current page).** Floor leader 4c (no Red) Midrange 0.475: 3
  lists, 65 matches, worst pairing Cradle Control with n = 0. Six of the top eight floor decks
  have a worst pairing with n = 0; 42% of the 85 eligible decks have a worst pairing with n < 5.
  Rank correlation of floor with total matches -0.31 and with the count of empty cells +0.34
  (performance with matches +0.12). Median lists: top-ten floor decks 9, top-ten performance
  decks 62, all eligible 28. Of 22,015 floor cells, 80.7% have n = 0 and 2.6% have n >= 20. The
  page's second summary of the same quantity, the all-opponent minimum interval from draws, is
  about 0.0001 to 0.022 for every eligible deck, while point floors run 0.172 to 0.475.
- **Research.** No source read analyses a worst-pairing statistic. Averaging over input
  uncertainty leaves a share-weighted mean unchanged but can change a minimum; the direction is
  composed in the synthesis and its size is open (Decision relevance, "Which rule picks the
  strategy"; experiment R2).
- **Affected outcome.** "Know each deck's worst realistic pairing" and "calls that hold up on
  later results".
- **Strongest counterargument.** The runbook says the floor "does not claim that unobserved
  opponents are safe", every cell shows W-L/n and prior provenance, and a coverage control lets
  the reader filter rows. A shrunk mean is the model's best estimate for each cell taken alone.
  No held-out result yet shows the floor call failing.
- **Choices.** (a) Retain as is, with the existing disclosure. (b) Authorise a read-only replay
  at the six past origins: for each origin's floor leader and top eight, compare the named
  floor with later results in that pairing and in the deck's worst observed pairing, and
  compare against floor rules that require evidence in the deciding cell (research experiment
  R2). (c) Change floor eligibility or the statistic (for example a minimum n or coverage for
  the deciding cell, or a lower quantile of the drawn minimum) without the replay. (d) Withdraw
  the floor call from the headline and keep the per-deck worst pairing as a table column.
- **Host recommendation.** (b), then decide between (a), (c) and (d) on its result. Confidence
  in the observation: high (it is arithmetic on the page). Confidence that it harms calls:
  medium, untested.
- **What each choice authorises.** (a) nothing. (b) a read-only analysis script and a report in
  this record; no change to the page or method. (c), (d) a scoped delivery item through the
  normal design, test and PR path.

#### MR-DRTE/METH-002 — The headline performance number has no check for the optimism of picking the top of 85 estimates (D3) — draft severity: not major; needs evidence

- **Observation.** The performance call is the largest of 85 share-weighted means of posterior
  means; the page states its value and interval with no adjustment or track record for the
  selected maximum (project mapping row M). Current leader Necro Storm 0.575 (0.535 to 0.613),
  26 lists, 125 matches, 0.27% field share; the gap to second place is 0.014.
- **Research.** Selecting the largest of several noisy estimates overstates its value in
  general; choosing by posterior means carries no expected disappointment when the prior fits,
  qualified for fitted priors (synthesis, rule section; contradiction 4). The size at this
  scale is unmeasured (experiments R1, R3).
- **Counterargument.** Cells are already shrunk; if the priors fit, no further correction is
  due. Averaging over uncertainty would not change this leader: the field draws are generated
  independently of the cell draws, so the mean of the drawn performance equals the point value
  (checked in code; research answer on linear utility).
- **Choices.** (a) Retain. (b) Add a claimed-against-realised record to the replay in METH-001:
  at each past origin, the leader's stated performance against its later share-weighted
  result, with the same for ranks two to eight. (c) Adopt a correction without measurement.
- **Host recommendation.** (b), folded into the METH-001 replay. Authorises only that analysis.

#### MR-DRTE/METH-003 — The competitor's objective is not stated (D3) — operator question, not a defect

- **Observation.** The page offers two leaders (mean win rate against the field; best worst
  pairing) and a Pareto set. The project texts read do not say what the competitor is trying to
  maximise: mean match win rate, the chance of a given finish (for example making a top cut),
  or protection against a bad day.
- **Research.** Tail, regret and attainment rules optimise different quantities, and the
  competitor's payoff decides whether they apply; one practitioner example shows mean and
  finish orderings differing (synthesis, rule section; experiment R4).
- **Choices.** (a) State mean match win rate as the objective and keep the floor as a
  secondary view. (b) State a finish objective, which makes experiment R4 (mean against finish
  ordering on held data) the next step. (c) Leave unstated.
- **Host recommendation.** The operator answers; the host has no basis to choose. An answer of
  (b) authorises only the R4 measurement.

#### MR-DRTE/METH-004 — The field model does not drive the performance call at present (D2) — draft severity: not major; retention supported on current data

- **Observation.** The field counts every published list in the window
  (`src/legacy_engine/advisory/recent_field.py::_query_observations` has no filter on event type
  or result), including 2,196 MTGO league lists of 10,164, which are published only at 5-0
  (21.6% by count, 19.1% by recency weight). The page says lists are "not a census".
- **Evidence (host measurement, approximation from the page's cell means and re-derived
  shares; re-derived shares match the page within 0.0009).** Recomputing performance under
  seven alternative fields (no league lists; MTGO only; paper only; MTGO without leagues;
  half-life 14; half-life 56; uniform) moves the field by 3.7% to 12.9% total variation, moves
  no deck's performance by more than 0.0084, leaves Necro Storm first in all seven and keeps
  nine or ten of the top ten. Removing league lists moves no share by more than 0.0096. The
  project's own half-life diagnostic (`scripts/evaluate_deck_rankings.py`, 2026-08-10 to
  2026-12-19, 110 daily folds) scores 14-day 4.381, 28-day 4.390, 56-day 4.401, uniform 4.420
  in log loss, with no interval.
- **Limits of that evidence.** The variants reweight published lists; they cannot show entrants
  who never appear. Lists cover all players in the 107 MTGO events with standings, 95.6% on
  MTGmelee and 55.6% on Topdeck. The floor uses the field only through which opponents have
  positive share. One refresh date only.
- **Research.** No source measures a published-list count against a full field and no
  correction is shown to work on tournament data; the commission's hypothesis is neither
  established nor refuted (synthesis, field section).
- **Choices.** (a) Retain the field model and record this sensitivity as its stated limit. (b)
  Retain and add the sensitivity table as a standing diagnostic on each refresh. (c) Run the
  research measurements F1 (publication against finish on events with full lists) and F2
  (opponents met by round and record, on the 269 events with round records). (d) Change the
  field model.
- **Host recommendation.** (a) now; (c) only if the operator states a finish objective under
  METH-003, since opponents met by record matter for that objective. Nothing here supports (d).

#### MR-DRTE/METH-005 — The validation record cannot tell the candidate methods apart, and has no reference baseline (D4) — draft severity: major

- **Observation.** The served-model evaluation compares prior scales 0.5, 1, 2 and a plan-prior
  challenger by log loss and Brier (runbook, "Evidence and interpretation"). Development (347.5
  weighted cases): scale 1 0.69699, scale 2 0.69034. Confirmation (92 weighted cases): scale 1
  0.68547, scale 2 0.68641. A constant 50% forecast scores 0.69315 on any outcomes. So the
  production scale scored worse than a constant on development and 0.0077 better on
  confirmation; the scale ordering reversed between phases on differences of 0.0009 to 0.0067.
  No constant or marginal-only baseline is among the declared comparisons of this evaluation
  (a `coin-50` estimator exists only in the separate legacy benchmark,
  `src/legacy_engine/advisory/ranking_benchmark.py`), no interval is reported for any
  difference, and no statement of the smallest difference the design could detect.
- **Research.** No source read gives power for comparing methods at small samples; paired
  tests reject falsely at small samples or under repeated looks (synthesis, validation
  section; experiment V2).
- **Affected outcome.** "Judge how much to trust each number"; honest uncertainty. The page's
  "Checking the method" panel shows the scores without a reference point.
- **Strongest counterargument.** The runbook already says the evaluator "has no publication or
  deployment gate" and that the method has no validation claim; the protocol's sealing is
  sound. With true win rates near 50% the best possible log loss is itself close to 0.693, so
  small margins are expected and are not evidence the estimates are poor.
- **Choices.** (a) Retain. (b) Authorise a read-only re-analysis of the sealed artifacts: add
  constant-50% and subject-marginal baselines, paired event-level intervals for every
  difference, and the detectable difference at this sample (V2). (c) Add those to the
  evaluator and the page panel as a delivery item. (d) Reword the page panel only.
- **Host recommendation.** (b), then (c) or (d) on its result. (b) authorises analysis only.

#### MR-DRTE/METH-006 — The protocol scores cell probabilities, not the two calls the reader acts on (D4) — draft severity: major

- **Observation.** The evaluation's decision-level outputs are the count of origins at which
  leaders changed between methods and the later W-L in each named floor pairing
  (`src/legacy_engine/workflows/deck_ranking_evaluation.py`, `floor_evidence`). It does not
  report how the called decks later performed against the field, against the other candidates,
  or against their stated numbers. The agreed outcome is "calls that hold up on later results".
- **Research.** The hypothesis that decision-level evaluation reveals failures proper scoring
  misses is not established by the sources read; no fetched source shows a proper score
  approving a method whose decisions were poor (synthesis, validation section; experiment V1).
- **Host evidence bearing on it.** METH-001 describes a property of the floor call that cell
  scoring cannot register, because the call is a selection across cells.
- **Counterargument.** With six origins a decision-level replay has six outcomes per call and
  may resolve nothing; the research offers no power figure.
- **Choices.** (a) Retain. (b) Authorise the paired replay named in METH-001 and METH-002 as
  the decision-level check, reporting its own resolving limits. (c) Make decision-level replay
  part of the standing protocol.
- **Host recommendation.** (b). One replay serves METH-001, METH-002 and METH-006.

#### MR-DRTE/METH-007 — Trial and holdout-access accounting (D4) — draft severity: minor

- **Observation.** Development selected scale 2; after confirmation reversed it the declared
  prior stayed at scale 1 (runbook: "retained after the development/confirmation experiment
  rather than selected from confirmation alone"). The confirmation outcomes have therefore
  informed one choice. The record does not state how many configurations were tried before
  sealing, and retrospective labels use the current taxonomy (disclosed).
- **Research.** Sources disagree on how much holdout reuse matters in practice (contradiction
  6) and on what preregistration secures (contradiction 17).
- **Choices.** (a) Retain. (b) Record in the runbook that the current confirmation window is
  spent for selection and keep a trial and access log for future evaluations.
- **Host recommendation.** (b); a documentation-only change if authorised.

#### Incidental observations (not methodological findings)

- **MR-DRTE/OBS-001.** The page data and `legacy-engine ops status` carry a third call from the
  legacy estimator, `practical_recommendation.chosen_action` (currently Aluren), ordered by the
  lower quartile of the older posterior lean (`practical_recommendation_order` in
  `src/legacy_engine/advisory/positioning.py`). The page template does not render it. It
  differs from both served calls.
- **MR-DRTE/OBS-002.** Corpus maximum is 2026-11-29 after this session's refresh on
  2026-12-19; `scripts/session_ops_status.py` reports the scheduled refresh stale since
  2026-10-09.
- **Retention supported, no finding.** Averaging the performance rule over input uncertainty
  would not change its leader (research linear-utility answer; field draws independent of cell
  draws in `rank_matchup_rows`).

### Pre-packet assessment of the tranche 1 drafts (Codex `gpt-6.3-astra`, peeragent job `20261220T162223Z-5117047d`, 2026-12-20 UTC)

Fresh cross-model assessor, assessment brief verbatim, read-only; it changed no files. Not a
round (tranche 1 only): round count stays 0 of 5. Report verbatim, headings demoted:

#### MR-DRTE — Independent tranche 1 assessment
**2026-12-20 · D2, D3, D4 · Baseline `2ba217a`**

Step-4 pre-packet assessment. No round counted, no exit determination, no authorized remedies.

##### Finding statuses

| Finding | Status | Severity |
|---|---|---|
| METH-001 | Supported, with qualifications | Major |
| METH-002 | Uncertain, needs evidence | Non-major |
| METH-003 | Supported | Operator question |
| METH-004 | Supported for performance sensitivity only | Non-major |
| METH-005 | Supported in part, materially misstates existing evidence | Major, narrowed |
| METH-006 | Supported | Major |
| METH-007 | Supported, with qualifications | Minor |
| OBS-001 | Withdrawn as stated | Incidental |
| OBS-002 | Supported | Incidental |
| Retention note | Supported under current model assumptions | No finding |

##### Evidence and corrections

**METH-001 — Floor reliability.** `rank_matchup_rows` and the runbook establish the stated minimum rule. The publisher additionally excludes inactive labels and requires observed candidate presence. No direct support is required in the deciding cell.

Independently recomputed from all 85 eligible page rows:

- 4c (no Red) Midrange leads at 0.475267, three lists, 65 summed nonmirror matches, Cradle Control n=0, fitted prior strength 15.
- Six of eight highest floors have deciding n=0. Overall, 25/85 have n=0 and 36/85 have n<5.
- Spearman correlations with match volume are −0.3075 for floor and +0.1165 for performance. Floor versus empty-cell count is +0.3425. List medians reproduce 9, 62 and 28.
- Of 22,015 cells, 80.66% have n=0, 91.87% have n<5 and 2.57% have n≥20.

**Strongest omitted evidence:** All four Pareto candidates have prior-only deciding cells. Every eligible row shares the same 174 missing Beta(1,1) opponents, representing just 5.11% of field mass. Those draws alone predict a minimum interval of approximately 0.000145–0.02098, explaining nearly the entire reported interval. This is a structural consequence of the missing-cell model and opponent count.

The template correctly distinguishes the named pairing interval from the drawn minimum. Correlation establishes association, without establishing that low volume causes worse actual choices. Major severity follows from the threat to identifying a realistic worst pairing. Research supports the minimum-versus-expectation distinction. **R2 is a known-truth simulation**, whereas the proposed historical replay cannot observe the true minimum.

**METH-002 — Selected maximum.** Necro Storm reproduces at 0.574983, interval 0.534975–0.612931, 26 lists, 125 matches, 0.2676% share and 0.014174 lead. The template exposes estimates through tables and the map, without a dedicated current-leader headline.

Smith–Winkler and the fitted-prior qualifications in contradiction 4 support investigating optimism. They do not establish bias in this posterior ranking. The selected deck's later outcomes also reflect pilot selection, opponent mix and field movement. Keep non-major. Combine the historical ledger with METH-006, retaining R1 as a distinct simulation.

**METH-003 — Objective.** VISION, SPEC and the runbook explicitly establish two independent priorities and Pareto tradeoffs. The unresolved question is the competitor's payoff and priority between them. The Worlds practitioner simulation supports differing orderings, although its author considered the leading finish differences inconclusive. Include an explicit option to retain both objectives without assigning a single utility. No defect established.

**METH-004 — Field sensitivity.** Confirmed 2,196/10,164 league lists, all recorded 5-0, representing 21.61% by count and 19.06% by weight. No transition pseudo-lists apply here.

Reconstructing 28-day shares from dated observations matches the published shares within \(10^{-16}\). Page cells omit mirrors. Restoring structural 0.5 mirrors reproduces performance within \(1.2\times10^{-16}\). The reweighting is exact for fixed cells and global eligibility.

| Alternative | Total variation | Maximum absolute performance change |
|---|---:|---:|
| No leagues | 4.33% | .00406 |
| MTGO | 9.66% | .00668 |
| Paper | 8.69% | .00601 |
| MTGO without leagues | 12.85% | .00842 |
| 14 days | 5.03% | .00312 |
| 56 days | 3.65% | .00269 |
| Uniform | 8.16% | .00607 |

Necro Storm remains first throughout, with nine or ten top-ten survivors. The 110-fold diagnostic reproduces 4.38068, 4.38963, 4.40137 and 4.42024.

Important corrections:

- MTGO without leagues changes the floor leader to Creative combo, whose floor increases from .36486 to .47971. The Pareto frontier shrinks from four to two.
- The reported 95.6% and 55.6% coverage figures are equal-event averages. Entrant-weighted coverage is 97.37% and 70.81%.
- Research requires stronger evidence for retention as a field forecast. These scenarios establish limited performance sensitivity on one date. Publication selection and encountered opponents matter even for mean match performance. F1 need not depend on a finish objective. F2 feasibility is unestablished because `rounds` stores match indices without explicit round numbers.

**METH-005 — Validation resolution.** Independently joined frozen source rounds to deck labels, applied recorded quarantine exclusions and rescored all four frozen methods at all six origins. Scores reproduce.

| Phase | Weight | Scale 1 log loss / Brier | Scale 2 log loss / Brier |
|---|---:|---|---|
| Development | 347.5 | .696988 / .251759 | .690337 / .248590 |
| Confirmation | 92 | .685469 / .246262 | .686405 / .246695 |
| Constant 50% | — | .693147 / .250000 | — |

**The draft incorrectly claims there are no difference intervals.** `_phase_evidence` and the sealed summaries report equal-event paired bootstrap intervals. Scale 2 minus scale 1 yields development −.00833 [−.01437, −.00248] across 32 events and confirmation +.00079 [−.00609, +.00780] across 14.

The draft's blanket inability-to-distinguish claim is withdrawn. Major uncertainty remains around confirmation resolution and generalization, especially given the source restriction below. The page omits these intervals and the served comparison lacks a constant or marginal baseline. Research supports investigating power, without invalidating this bootstrap specifically. V2 requires dependence-aware simulation.

**METH-006 — Decision validation.** Supported. The evaluator retains complete eligible orders and named-floor follow-up for every method, beyond the page's change counts. Nevertheless, scale 1's named floor leader had **zero observed deciding pairings across six origins**. Only five of 48 top-eight named pairings had follow-up, each exactly one match. Performance leaders had 0, 3, 3, 2, 0 and 3 decisive nonmirror matches respectively.

The suggested replay is severely constrained before any comparison begins. Report unavailable outcomes and coverage explicitly. Comparing against the worst later observed pairing introduces another minimum-selection effect. Research supports these feasibility questions without proving that proper scoring chose poorly. Merge replay work across 001/002/006, preserving separate findings.

**METH-007 — Trial accounting.** The operator-supplied scale-2 selection is sealed before confirmation. The runbook explicitly uses confirmation in retaining scale 1. No evidence establishes repeated adaptive access. Contradiction 6 supports caution, while contradiction 17 compares different outcomes. Trial history matters for development claims. Correction 4 properly distinguishes a genuinely untouched confirmation. Minor fits.

**OBS-001.** Aluren exists in legacy metadata and its quartile ordering is correctly described. The publisher replaces `report_utility.practical_call` with Necro Storm, which the refresh workflow preferentially consumes. Stored scheduled status actually says ReaShow. The template renders neither legacy recommendation. Withdraw the claimed current third operational call.

**OBS-002.** Confirmed corpus through November 29 and stale scheduled evidence dated October 9. Legality unavailable, nine release candidates pending.

**Retention note.** Supported in expectation under independent, correctly centered conditional draws. Finite Monte Carlo draws need not agree exactly. Shared real-world data dependence remains outside that conclusion.

##### New major finding — Confirmation population mismatch

**D2/D4, supported.** The frozen confirmation source contains 98 matches across 14 MTGO events. All 196 player appearances belong to standings ranks 1–8. The current database contains 1,745 raw rounds across 37 events for those same dates, including MTGmelee and Topdeck.

Consequently, confirmation provides evidence for a highly selected population. Its generalization to the published field is decision-blocking uncertainty. Distinguish reproducing the sealed study from a newly authorized, separately identified expanded-outcome analysis. The latter cannot restore historical availability.

##### Coverage and limits

Compared against the refreshed map, including specialist briefs:

- **D2:** C1–C5, C8–C9, C11, C13–C15, C17.
- **D3:** D1–D2, D4–D9, D11, D14–D16, D18–D19. D19 has thin, indirect evidence.
- **D4:** V1–V5, V7–V12, V14–V17.

Approved sample exclusions cover C7, D3, D13 under public-data constraints and D10/D12 outside the competitor job. Unexamined or held for feasibility are C10, C12, C16, D20, V6 and V13. No separate operator disposition of those families is inferred.

The isolated research evaluation never approved the synthesis. Operator acceptance followed the lead check and fourth evaluation, with correction 4 unevaluated and seven known minor items.

No finding decisions or changes authorized. No remedies to verify. No files changed. External claims were checked against local attestations only. Actual selection bias, prospective performance and historical access counts remain unverified. The task-specific prohibition on invoking peeragent prevented inbox checks.

### Host adjudication of the assessment (2026-12-20 UTC)

The host re-checked three of the assessor's corrections against the code and data: the
evaluator does report paired-event bootstrap intervals (`_phase_evidence`, 2,000 draws); the
publisher overwrites `report_utility.practical_call` with the performance leader; the current
database holds 1,745 round records in 37 events for the confirmation dates (MTGO 112,
MTGmelee 445, Topdeck 1,188). The frozen-source count of 98 matches, all from standings ranks
1 to 8, is the assessor's measurement and was not re-derived by the host.

| ID | Status after assessment | Severity | Change from draft |
|---|---|---|---|
| MR-DRTE/METH-001 | supported | major | Adds: all four Pareto decks have a prior-only deciding cell; the all-opponent minimum interval is produced almost entirely by 174 absent Beta(1,1) cells holding 5.1% of the field. The draft's replay cannot observe a true minimum; the deciding evidence is a known-truth simulation (research R2). Under "MTGO without leagues" the floor leader changes. |
| MR-DRTE/METH-002 | uncertain, needs evidence | not major | Later results for a called deck also carry pilot, opponent-mix and field effects; R1 is a simulation, kept separate from any ledger. |
| MR-DRTE/METH-003 | supported | operator question | Adds the choice of keeping both priorities without one stated utility. |
| MR-DRTE/METH-004 | supported for performance sensitivity only | not major | Not evidence that the field is a good forecast. List coverage weighted by entrants is 97.4% (MTGmelee) and 70.8% (Topdeck); the draft's 95.6% and 55.6% were per-event averages. F1 does not depend on the objective. F2 is not shown feasible: `rounds` has a match index, no round number. |
| MR-DRTE/METH-005 | supported in part; host misreading corrected | major, narrowed | Withdrawn: "no interval is reported" and "cannot tell the methods apart". Scale 2 minus scale 1: development -0.0083 [-0.0144, -0.0025] over 32 events; confirmation +0.0008 [-0.0061, +0.0078] over 14. Stands: the page omits those intervals; no constant or marginal baseline; confirmation does not resolve the choice. |
| MR-DRTE/METH-006 | supported | major | The existing follow-up is nearly empty: the scale-1 floor leader's deciding pairing was never observed at any of six origins; 5 of 48 top-eight named pairings had follow-up, one match each; performance leaders had 0 to 3 later decisive matches. A replay on the frozen sources would resolve nothing. |
| MR-DRTE/METH-007 | supported | minor | No evidence of repeated adaptive access. |
| MR-DRTE/METH-008 (new, from the assessor) | supported | major | The sealed confirmation outcomes are 98 matches in 14 MTGO events, all between top-eight finishers, while the database now holds 1,745 round records in 37 events for the same dates. The validation record describes a narrow, selected population. |
| MR-DRTE/OBS-001 | withdrawn | | The served utility call is the performance leader; the legacy value is unrendered metadata. |
| MR-DRTE/OBS-002 | supported | incidental | |

Coverage reported by the assessor for D2, D3, D4: compared C1-C5, C8-C9, C11, C13-C15, C17;
D1-D2, D4-D9, D11, D14-D16, D18-D19; V1-V5, V7-V12, V14-V17. Excluded with the sample: C7, D3,
D13, D10, D12. Unexamined or held for feasibility: C10, C12, C16, D20, V6, V13.

### Authorised analysis package, results (host, 2026-12-20 UTC) — before assessment

Both analyses are read-only. Scripts and outputs are in the session scratch folder
session scratch, since copied to `scripts/methodology_review/first_pass/` (`expanded_eval.py`,
`expanded_eval.json`, `simulate.py`, `sim.json`); nothing in the project, the page or the
sealed artifacts under `data/benchmarks/deck-rankings-evaluation-v1/` was changed. The scratch
folder is not durable.

#### Analysis 2: expanded-outcome evaluation (new, unsealed)

Method. The six frozen prediction artifacts were scored unchanged against the round records the
current database (a copy taken 2026-12-20) holds for the same horizons, loaded with the
project's own `load_heldout_outcomes` and scored with the project's half-weight scheme; the
host's scorer reproduces `evaluate_ranking_origin` to six decimals for all four frozen methods
at all six origins. Two reference predictions were scored on the same cases: a constant 50%,
and the row marginal (each cell's own prior mean, or for a missing cell the deck's pooled
record shrunk toward 50% with strength 15). Intervals: the project's paired-event bootstrap
(equal event weight, 2,000 draws), and a pooled match-weighted bootstrap resampling events.

Limits. The outcomes were not available when the predictions froze, so this is not a sealed
confirmation and does not restore historical availability. The taxonomy rules have changed
since the freeze (rules hash differs at all six origins), so later decks carry current labels.
Forecasts and outcomes were both visible to the host when the analysis was written.

Coverage. Decisive, classified, non-mirror matches:

| Phase | Sealed | Expanded | Events | Paper / online | Scored weight |
|---|---|---|---|---|---|
| Development (3 origins) | 420 | 693 | 43 | 587 / 106 | 599.5 |
| Confirmation (3 origins) | 95 | 1,325 | 36 | 1,218 / 107 | 1,163.5 |

Excluded in confirmation: 132 byes, draws or invalid results and 232 with an unclassified deck.

Log loss, match-weighted (lower is better; a constant 50% scores 0.69315):

| Prediction | Development | Confirmation |
|---|---|---|
| Scale 0.5 | 0.70470 | 0.69315 |
| Scale 1 (served) | 0.69673 | 0.68965 |
| Scale 2 | 0.69269 | 0.68852 |
| Plan-prior challenger | 0.70221 | 0.70064 |
| Constant 50% | 0.69315 | 0.69315 |
| Row marginal only | 0.69011 | 0.69077 |

Differences in log loss with 95% intervals (negative favours the first named):

| Comparison | Phase | Event-equal (project's method) | Pooled, events resampled |
|---|---|---|---|
| Scale 1 minus constant | Development | +0.0117 [-0.0045, +0.0281] | +0.0036 [-0.0076, +0.0152] |
| Scale 1 minus constant | Confirmation | -0.0089 [-0.0207, +0.0034] | -0.0035 [-0.0127, +0.0019] |
| Scale 2 minus scale 1 | Development | -0.0062 [-0.0111, -0.0016] | -0.0040 [-0.0084, -0.0004] |
| Scale 2 minus scale 1 | Confirmation | +0.0007 [-0.0029, +0.0043] | -0.0011 [-0.0028, +0.0014] |
| Row marginal minus scale 1 | Development | -0.0151 [-0.0315, +0.0007] | -0.0066 [-0.0206, +0.0064] |
| Row marginal minus scale 1 | Confirmation | +0.0087 [-0.0023, +0.0203] | +0.0011 [-0.0054, +0.0115] |
| Scale 2 minus constant | Confirmation | -0.0083 [-0.0175, +0.0010] | -0.0046 [-0.0111, -0.0006] |

Readings.

- On 1,325 later matches the served cell probabilities are not distinguishable from a constant
  50% (both intervals include zero); in development the served scale is worse than the constant
  on the point estimate.
- Ignoring the opponent entirely (row marginal) scores about the same as the served model in
  both phases. By support stratum in confirmation, served against row marginal: no prior
  matches 0.68331 against 0.68227 (weight 221.5); one to seven 0.69176 against 0.69305 (482);
  eight or more 0.69050 against 0.69249 (460). Pairing-specific data add at most about 0.002.
- The choice between scale 1 and scale 2 stays unresolved with fourteen times the outcomes.
- The plan-prior challenger is worse than a constant in both phases.
- Paper against online in confirmation: served 0.69012 on paper (weight 1,059.5) and 0.68483
  online (104). The narrow sealed population (METH-008) did not hide a different result.

Follow-up on the calls (scale 1):

| Origin | Performance leader | Later matches (won) | Floor leader | Its deciding pairing, later matches | Top-eight floor pairings with any follow-up |
|---|---|---|---|---|---|
| 2026-07-13 | ReaShow | 0 | ReaShow | 0 | 1 of 8 (1 match) |
| 2026-07-20 | Oops! All Spells | 3 (1) | ReaShow | 0 | 1 of 8 (1) |
| 2026-07-27 | Oops! All Spells | 3 (3) | ReaShow | 0 | 0 of 8 |
| 2026-08-17 | Aluren | 137 (80) | Oops! All Spells | 0 | 4 of 8 (7) |
| 2026-08-24 | Dimir Delver | 0 | Oops! All Spells | 0 | 0 of 8 |
| 2026-08-31 | Tron | 5 (2) | Oops! All Spells | 0 | 0 of 8 |

- The floor call stays unobservable: the leader's deciding pairing was never played afterwards
  at any origin, and 6 of 48 named pairings had any follow-up (9 matches in all).
- One performance call had real follow-up: Aluren won 80 of 137 (58.4%); the model's mean
  prediction on 127 of those matches was 57.0%.
- Pooled, the top eight by performance won 251 of 469 later matches against decks outside the
  top eight in confirmation (53.5%; predicted 55.4% on the 430 with a forecast) and 124 of 224
  in development (55.4%; predicted 54.6% on 214). A plain binomial interval is about ±4.5 and
  ±6.5 points; matches are not independent and pilots are not controlled.
- Across eligible decks with at least 20 later matches, estimated performance and realised win
  rate have rank correlation 0.43 in confirmation (30 decks) and 0.28 in development (17).

#### Analysis 1: known-truth simulation

Method. The 85 eligible decks, the 260 opponent labels, the field shares, every cell's match
count and which cells are "missing" come from the published page data. Each replicate draws a
true win-probability matrix (logit: deck strength difference plus an antisymmetric pairing
effect), simulates match results on the real sample-size pattern (candidate-against-candidate
pairs share one sample), applies the served arithmetic (missing cell Beta(1,1); other cells a
Beta prior of strength 15 centred on the leave-cell-out row rate, itself shrunk toward 50% with
strength 15; mirror 0.5) and scores decision rules against the truth. 2,000 replicates per
scenario. The prior emulation matches the page's leave-cell-out prior means to within 0.0005 at
the 90th percentile; cells the page centres on an older-window value are approximated by the
same rule. The host's first version omitted the shrinkage of the row rate and was corrected
before these results.

Scenario choice. With deck strength unrelated to sample size (scenarios A to C, F, G) the
simulated leader's estimate has median 0.60 to 0.62, above the page's 0.575 in 90% to 99% of runs, and thin decks win 50%. On the page, decks with under 50 matches win 40% pooled and
decks with over 1,000 win 51%. Scenario H gives deck strength that gradient (calibrated pairing
effect, sd about 0.09 on the probability scale) and reproduces the page: leader estimate median
0.579 (page 0.575), spread of estimates 0.049 (page 0.051), thin decks 41%, large decks 52%. H
is the reference; the others are sensitivities. H's gradient is fitted to the same data the
page uses.

Floor call, scenario H (regret is the best available true value minus the chosen deck's):

| Rule | Median matches of chosen deck | Deciding cell has no matches | Regret, true minimum over opponents with at least 1% share | Chosen deck in true top eight | Eligible decks |
|---|---|---|---|---|---|
| Current: minimum over all cells | 22 | 77% | 0.165 | 3% | 85 |
| Minimum over cells with 5+ matches | 319 | 0% | 0.075 | 44% | 40 |
| Minimum over cells with 10+ matches | 1,000 | 0% | 0.047 | 66% | 27 |
| Minimum over opponents with 1%+ share | 21 | 3% | 0.160 | 5% | 85 |
| 1%+ share and 5+ matches | 849 | 0% | 0.057 | 57% | 38 |
| Worst 10% of the field, averaged | 21 | n/a | 0.159 | 6% | 85 |
| Lower bound (10th percentile), 1%+ share | 71 | 3% | 0.105 | 37% | 85 |
| Reference: the performance leader | 734 | n/a | 0.078 | 47% | 85 |
| Reference: a random eligible deck | 236 | n/a | 0.136 | 9% | 85 |

- In the reference scenario the current floor rule does worse than choosing a deck at random,
  and its scores have rank correlation 0.10 with the truth. The same ordering holds against the
  other two truth targets (minimum over all opponents; worst 10% of the field).
- In scenarios A, B, C and F the current rule is modestly better than random (regret 0.074 to
  0.117 against 0.088 to 0.135; true top eight 13% to 17% against 8% to 9%); in D it is no
  better (0.116 against 0.114; 8% against 9%). It chooses a deck with a median of 22 to 30
  matches in every scenario. Only where thin
  decks are truly stronger (E) does it do well (top eight 22%), because it then favours them for
  the wrong reason.
- Requiring evidence in the deciding cell is the change that matters; restricting to common
  opponents without an evidence requirement changes nothing. The evidence rules leave 27 to 40
  of 85 decks rankable. In H each rule's own estimate of the floor is 0.06 to 0.27
  above the true value of what it estimates.

Performance call:

| Scenario | Rule | Mean optimism (estimate minus truth) | Regret | True best chosen | True top eight | Chosen deck under 200 matches | 95% interval covers truth |
|---|---|---|---|---|---|---|---|
| H reference | Current | 0.055 (median 0.022, 95th pct 0.194) | 0.048 | 37% | 60% | 38% | 51% |
| H reference | Require 200+ matches | 0.008 | 0.010 | 54% | 92% | 0% | 82% |
| H reference | Highest 10th-percentile bound | 0.039 | 0.032 | 46% | 73% | 26% | 63% |
| A calibrated, no gradient | Current | 0.087 | 0.044 | 12% | 38% | 87% | 10% |
| A calibrated, no gradient | Require 200+ matches | 0.029 | 0.023 | 23% | 70% | 0% | 58% |
| G no real differences | Current | 0.106 | 0 | n/a | n/a | 98% | 0.1% |

- In H the optimism is concentrated where the leader is thin: 0.131 when the chosen deck has
  under 200 matches, 0.078 with 100 to 199 (the page's leader has 125), 0.008 with 200 or more.
- With no real differences at all (G) the leader still shows a median estimate of 0.60; the
  page's 0.575 falls at about the 10th percentile of that distribution. The page's leader
  estimate alone therefore does not show a real edge.
- A minimum-matches requirement helps in every scenario with real differences except E, where it is slightly worse (regret 0.040 against 0.037).

Limits. One family of generating models; independent match results; the field treated as
known; taxonomy as given; no pilot or event effects; 200 matches and the 5 and 10 match
thresholds were not tuned. The results show what the rules do under these assumptions, not
what the true Legacy matrix is.

### Assessment of the analysis package (Codex `gpt-6.3-astra`, peeragent job `20261220T193543Z-e711d67e`, 2026-12-20 UTC)

Status success; no repository file changed. Not a root round. Report verbatim:

> ## Errors found
>
> - **Simulation prior fidelity — `simulate.py:70–84`.** The approximation fits the 4,258 direct cells well (90th-percentile prior error 0.000441). It replaces 1,497 window-specific marginals and 1,470 pre-disturbance priors with a common row estimate. Replaying actual page wins through this approximation changes 25/85 worst opponents, replaces the floor leader, and raises Necro Storm from 0.57498 to 0.60282. This materially weakens both simulated conclusions about the served method.
> - **Undisclosed eligibility restriction — `simulate.py:140–150`.** Evidence rules additionally require qualifying cells to cover 50% of nonmirror field mass. The 5- and 10-match thresholds alone leave 77 and 67 candidates, respectively. The reported 40 and 27 incorporate this extra restriction. In H, applying the coverage restriction alone to the current floor gives regrets **0.071 and 0.045**, slightly better than the reported combined rules’ 0.075 and 0.047. The conclusion attributing improvement to evidence in the deciding cell is unsupported.
> - **Tie-breaking — `simulate.py:158–159`, `scripts/refresh_best_call_ranking.py:2112`.** The simulation chooses the first maximum. Publication breaks floor ties by performance, then name. H has tied maxima in 44% of replicates. Correcting this changes 22.5% of selections and reduces regret from 0.1647 to 0.1610. The worse-than-random ordering survives.
> - **“Ignoring the opponent entirely” — `expanded_eval.py:107–112`.** The baseline uses opponent-specific leave-cell-out and historical pairing priors. Pre-disturbance values account for 99 confirmation weight. An independently computed, genuinely opponent-independent pooled row baseline scores 0.68941 development and 0.69051 confirmation. The broad similarity survives, but the claimed isolation of pairing information does not.
> - **Coverage and lower bounds — `simulate.py:128,177,187`.** These are normal approximations using fixed field shares. Publication uses posterior draws and Dirichlet field uncertainty (`deck_ranking.py:301–310,377–389`). The reported coverage measures the approximation.
> - **Rank correlation — `expanded_eval.py:246–249`.** Ties receive arbitrary successive ranks. Standard midranks give 0.2710 development and 0.4321 confirmation, versus 0.2843 and 0.4309 reported.
>
> ## Numbers reproduced
>
> Independently rescored all six origins and reran the essential H and G arithmetic for 2,000 replicates each.
>
> | Quantity | Reproduced | Assessment |
> |---|---:|---|
> | Development decisive matches / weight | 693 / 599.5 | Match |
> | Confirmation decisive matches / weight | 1,325 / 1,163.5 | Match |
> | Served log loss, development / confirmation | 0.696730 / 0.689650 | Match |
> | Scale 2 confirmation | 0.688519 | Match |
> | Host marginal confirmation | 0.690774 | Match |
> | H floor regret / random regret | 0.164656 / 0.136075 | Match |
> | H performance optimism / regret | 0.055292 / 0.047801 | Match |
> | H optimism, 100–199 matches | 0.078180 | Match |
> | G median leader / fraction ≤0.575 | 0.602279 / 10.4% | Match |
>
> All six performance follow-ups and the six of 48 floor pairings with nine matches reproduce. The frozen 14 confirmation events rescored with current labels reproduce sealed scale-1 and scale-2 losses exactly. All 196 frozen player appearances are top-eight finishers.
>
> The half-weight scoring, common forecast grids, paired-event bootstrap and pooled bootstrap are sound for their stated estimands. Independent 20,000-draw pooled confirmation intervals reproduce the reported conclusions.
>
> Candidate-pair sample counts and observed wins are reciprocal. Shared simulation samples, mirror treatment, missing Beta(1,1) cells, strength 15, the 85-candidate base eligibility, and full-candidate regret calculations check out. No rule directly accesses simulated truth.
>
> ## Overstatements and missing caveats
>
> - **Constant 50%.** Both served comparison intervals include zero. That establishes inconclusive evidence, not equivalence. Only 1,231 of 1,325 confirmation matches receive any score. The pooled weights imply approximately 7.2 equally weighted events’ worth of concentration across 36 events.
> - **Marginal and support strata.** Similar pooled scores are descriptive. “At most 0.002” is a point-estimate observation, with no uncertainty bound. The genuine pooled-row baseline above narrowly beats 50% in my exploratory pooled bootstrap in both phases, although confirmation’s equal-event interval crosses zero.
> - **Scale choice and challenger.** Confirmation remains unresolved. Scale 2 beats the constant under pooled weighting only. The challenger’s losses exceed the constant in both phases, but both event-equal difference intervals include zero.
> - **Population.** Paper and online served scores reproduce. Scale 2 beats scale 1 on paper and loses online. The claim that selection hid no different result is too strong. Current labels, changed coverage, source composition and retrospective availability can affect methods differently.
> - **Follow-up.** The named floor is unobserved in these records. Among forecast-covered matches, Aluren won 75/127, and top-eight decks won 229/430 confirmation and 119/214 development. These are the appropriate comparisons with predicted means. The correlations pool changing forecasts and opponent mixes.
> - **Scenario H.** Fitting a popularity gradient is legitimate sensitivity analysis. It builds a strong advantage for volume-based selection into truth, then uses the same page to justify that assumption. The twelve thin decks supply just 315 matches. Moreover, the emulated page leader is 0.60282, approximately the 87th percentile of H and the median of G. The reported calibration comparison mixes estimators.
> - **Floor readings.** Worse-than-random in H is robust within that generator. The corrected paired regret difference is 0.0249, Monte Carlo SE 0.0016. Other scenarios establish sensitivity to the gradient. Common-opponent restriction changes regret modestly. The reported optimism also compares restricted minima against broader truth sets, conflating omitted opponents with estimation error.
> - **Performance readings.** The optimism figures and threshold ordering reproduce conditionally. They combine selection, prior approximation and model misspecification. The 100–199 subgroup does not identify Necro Storm’s bias. G illustrates selection risk, without establishing the real leader’s lack of advantage.
>
> ## Omitted analyses
>
> - **001/002:** Faithful historical-prior generation, separate coverage and cell-threshold effects, matched-estimator calibration, independently estimated popularity gradients, selection versus fixed-deck bias, and actual published-interval coverage.
> - **005:** Dependence-aware resolving power, meaningful equivalence margins, genuine row-only comparisons and uncertainty by support stratum.
> - **006:** Decision-level comparisons across methods on identical covered cases, with origin-specific forecasts, opponent mix, pilot/event concentration and unavailable outcomes accounted for.
> - **008:** Frozen-versus-current label crosswalk, matched-event and additional-event decomposition, source-specific uncertainty and sensitivity to missing classifications.
>
> ## Finding statuses
>
> | Finding | Status | Severity | Reason |
> |---|---|---|---|
> | METH-001 | Supported | Major | Sparse-evidence preference is established. Its actual harm and the mechanism behind alternative rules remain uncertain. |
> | METH-002 | Supported in part | Major | Substantial selection risk appears across generators. The served leader’s actual optimism remains unidentified. |
> | METH-005 | Supported in part | Major | Confirmation remains inconclusive and the standing comparison lacks simple baselines. Development distinguishes some methods. |
> | METH-006 | Supported | Major | Cell scores and sparse follow-up cannot establish the two calls’ decision quality. |
> | METH-008 | Supported | Major | The sealed population is demonstrably selected. Expanded retrospective evidence does not establish transportability. |
>
> No repository changes remain. Two logs generated by the older `peeragent inbox` executable were moved into the authorized scratch directory. Verification completed without substantive blockers. The local operations status remains stale, with legality unavailable and nine pending release candidates.

### Host adjudication of the analysis assessment (2026-12-20 UTC)

All six errors are accepted; none was re-derived by the host beyond reading the cited lines.
The results section above is left as written and is superseded by this table where they differ.

| Claim in the results section | Status after assessment |
|---|---|
| Scenario H is the reference because it reproduces the page | Withdrawn. The emulated estimator gives the real page data a leader estimate of 0.603, not 0.575, so the comparison mixed estimators; 0.603 is the median of scenario G (no real differences) and the 87th percentile of H. H is one sensitivity among eight, and it builds an advantage for high-volume decks into the truth. |
| The simulation emulates the served method | Narrowed. Faithful for the 4,258 direct cells; about 2,970 cells with window-specific or pre-disturbance priors are approximated, which changes 25 of 85 worst opponents and the floor leader when real wins are replayed. Simulated results describe the approximation. |
| Requiring evidence in the deciding cell is the change that matters | Withdrawn. The evidence rules also required 50% field coverage, which the record did not state; that coverage requirement alone gives regret 0.071 and 0.045 in H. The mechanism is not identified. |
| The current floor rule does worse than random in H | Stands within that generator after correcting tie-breaking (regret 0.161 against 0.136). In the other scenarios it is modestly better than random or equal. |
| The current floor rule chooses a deck with a median of 22 to 30 matches in every scenario | Stands for the approximation; consistent with the real page (leader has 65 matches and an unobserved deciding cell). |
| Top-pick optimism figures | Conditional on generator and approximation. They show selection risk; they do not identify the real leader's bias, and the 100 to 199 match figure does not apply to Necro Storm specifically. |
| The served probabilities are not distinguishable from a constant 50% | Reworded: inconclusive, not equivalent. 1,231 of 1,325 confirmation matches receive a score; event concentration is equivalent to about 7 equally weighted events. |
| Ignoring the opponent entirely scores about the same | Corrected. The host's baseline used pairing-specific priors. The assessor's opponent-independent pooled row baseline scores 0.68941 (development) and 0.69051 (confirmation), against the served 0.69673 and 0.68965. The broad similarity stands; "pairing data add at most 0.002" is a point estimate with no interval. |
| The narrow sealed population did not hide a different result | Withdrawn as too strong. Scale 2 beats scale 1 on paper and loses online. |
| Follow-up percentages | Use forecast-covered matches: Aluren 75 of 127; top eight 229 of 430 (confirmation) and 119 of 214 (development). Rank correlations with midranks: 0.27 and 0.43. |

Finding statuses after this evidence (assessor's, accepted by the host): METH-001 supported,
major (the preference for thin evidence is established; the size of the harm and which
alternative rule helps are not). METH-002 supported in part, major (selection risk appears under
every generator; the real leader's optimism is unidentified). METH-005 supported in part, major.
METH-006 supported, major. METH-008 supported, major (the sealed population is selected; the
expanded evidence is retrospective and does not establish transportability).

Analyses the assessor names as still missing: a simulation with faithful historical priors,
coverage and cell-threshold effects separated, and a popularity gradient estimated
independently (001, 002); dependence-aware resolving power and an equivalence margin, with a
genuine row-only comparison by support stratum (005); decision-level comparison of methods on
identical covered cases (006); a frozen-against-current label crosswalk and a matched-event
against added-event decomposition (008).

### Operator decisions on the analysis results (2026-12-20 UTC)

Reply, verbatim: "1) yes, let's do one bounded second pass. 2) both for now 3) decide after second pass".

| Decision | Response | What it authorises |
|---|---|---|
| 1. Second analysis pass | Accepted. | One bounded, read-only second pass: a simulation with the model's real priors, coverage and cell-threshold effects separated, the sample-size gradient estimated independently; and a resolving-power calculation for the evaluation. No project change. |
| 2. Objective (METH-003) | "both for now": both priorities stay, with no single stated objective. | Nothing changes. Recorded as a provisional retention; the finding is dispositioned for now and may be reopened by the operator. |
| 3. Floor call in the meantime | Deferred until after the second pass. | Nothing. No page change. |

### Second analysis pass, results (host, 2026-12-20 UTC) — before assessment

Read-only. Files in session scratch, since copied to `scripts/methodology_review/second_pass/` (`run_real.py`,
`worker.py`, `gradient.py`, `aggregate.py`, `expanded_eval2.py`, `power.py` and their JSON
outputs; replicates in `out/`). Not durable.

#### Simulation through the real pipeline

Method. The production projection (`_production_inputs` and `project_ranking_rows`, parent rows,
scale 1) run on the database copy reproduces the published page exactly (Necro Storm 0.5750;
floor leader 4c (no Red) Midrange 0.4753 against Cradle Control; 85 eligible). Each replicate
copies the database, replaces every decisive result between two differently labelled decks
(about 84,500 matches, all dates) with a draw from a known true matrix, and runs that same code,
so priors, windows, pre-disturbance values, eligibility and intervals are the served ones. The
field (lists and shares) is unchanged. Truth: logit strength difference plus antisymmetric
pairing effect (sd 0.36 logit, about 0.09 in probability; residual deck sd 0.11 logit). Three
scenarios: no real differences (33 replicates); real differences with no relation to volume
(32); real differences with the volume gradient estimated below (32). Floor ties are broken by
performance, as the publisher does. Standard errors are across replicates.

Volume gradient. A logistic fit on 84,688 decisive matches gives +0.066 logit per log-unit of
a deck's list count (event-cluster interval 0.057 to 0.074); before 2026-08-10: 0.070 (0.062 to
0.078); from 2026-08-10: 0.035 (0.016 to 0.071). Same corpus as the page, not independent data.
It may partly reflect which lists get published.

Performance call:

| Scenario | Rule | Optimism | Regret | True top eight | Median matches of pick | Published 95% interval covers truth |
|---|---|---|---|---|---|---|
| No real differences | Current | 0.085 ± 0.004 | n/a | n/a | 42 | 0% |
| No real differences | 200+ matches | 0.046 ± 0.002 | n/a | n/a | 300 | 15% |
| No gradient | Current | 0.058 ± 0.004 | 0.031 ± 0.004 | 50% | 150 | 13% |
| No gradient | 200+ matches | 0.030 ± 0.004 | 0.022 ± 0.003 | 72% | 415 | 59% |
| No gradient | 500+ matches | 0.012 ± 0.002 | 0.020 ± 0.003 | 75% | 990 | 88% |
| Gradient | Current | 0.050 ± 0.007 | 0.040 ± 0.006 | 53% | 158 | 34% |
| Gradient | 200+ matches | 0.015 ± 0.004 | 0.019 ± 0.004 | 84% | 552 | 81% |
| Gradient | 500+ matches | 0.008 ± 0.002 | 0.018 ± 0.003 | 91% | 1,166 | 94% |
| Gradient | Highest lower interval bound | 0.035 ± 0.007 | 0.028 ± 0.005 | 75% | 302 | 50% |
| Gradient | Random eligible deck | n/a | 0.090 ± 0.006 | 3% | n/a | n/a |

- The leader's estimate has median 0.584 with no real differences (5th to 95th percentile 0.558
  to 0.628), 0.594 with no gradient and 0.582 with the gradient. The page's 0.575 lies inside
  the 5th-to-95th percentile ranges with no real differences and with the gradient (0.563 to
  0.606), and just below the no-gradient range (0.578 to 0.622), so it does not distinguish a
  real edge from none.
- The current rule is far better than a random deck where differences are real, and the leader
  is in the true top eight about half the time. Its estimate is 0.05 to 0.06 too high on
  average and its published interval contains the truth in 13% to 34% of replicates.
- Taken deck by deck, without selection, estimates are unbiased, but the published 95% interval
  covers the truth for 71% of decks under 100 matches, 74% to 79% at 100 to 199, 85% to 89% at
  200 to 999 and 88% to 94% at 1,000 or more. The intervals are too narrow, most for thin decks.
- A minimum of 200 matches for the performance call lowered regret and optimism in both
  scenarios with real differences. The thresholds were not tuned.

Floor call (regret against the true minimum over all opponents; top eight by that truth):

| Rule | No gradient: regret | top eight | Gradient: regret | top eight | Eligible |
|---|---|---|---|---|---|
| Current: minimum over all cells | 0.053 ± 0.006 | 31% | 0.072 ± 0.006 | 22% | 85 |
| Coverage only (cells with 5+ matches on half the field) | 0.073 ± 0.007 | 13% | 0.071 ± 0.008 | 31% | 40 |
| Cell threshold only, 5+ matches | 0.079 ± 0.005 | 6% | 0.105 ± 0.007 | 6% | 77 |
| Cell threshold only, 10+ matches | 0.086 ± 0.007 | 9% | 0.110 ± 0.007 | 9% | 67 |
| Both | 0.082 ± 0.008 | 3% | 0.093 ± 0.007 | 16% | 40 |
| Deck threshold only, 200+ matches | 0.068 ± 0.008 | 28% | 0.068 ± 0.009 | 34% | 44 |
| Reference: the performance leader | 0.058 ± 0.007 | 31% | 0.080 ± 0.009 | 19% | 85 |
| Reference: a random eligible deck | 0.088 ± 0.007 | 9% | 0.107 ± 0.008 | 16% | n/a |

- Through the real pipeline the current floor rule is better than a random deck in both
  scenarios and about as good as simply taking the performance leader. The first pass's "worse
  than random" came from the host's approximation and is withdrawn.
- The current rule's deciding cell has no matches in 75% to 84% of replicates, and its pick has
  a median of 60 to 119 matches. The preference for thin evidence is real; a resulting loss
  against the tested alternatives is not shown.
- Requiring matches in the deciding cell made the call worse, about as bad as random: a deck
  with few qualifying cells has fewer chances to show a low one. No tested alternative beat the
  current rule by more than about one standard error.

Limits. 32 replicates per scenario; one generating family; independent match results; real
field and labels held fixed; the gradient fitted to the same corpus.

#### Resolving power of the evaluation

An opponent-independent baseline (the deck's pooled record, shrunk toward 50% with strength 15)
was added to the expanded-outcome evaluation. Pooled log-loss differences, events resampled
(5,000 draws):

| Comparison | Development (599.5 scored, 43 events, about 20 effective) | Confirmation (1,163.5 scored, 36 events, about 7 effective) |
|---|---|---|
| Row baseline minus constant 50% | -0.0037 [-0.0080, -0.0004] | -0.0026 [-0.0052, -0.0001] |
| Served minus constant 50% | +0.0036 [-0.0078, +0.0158] | -0.0035 [-0.0128, +0.0019] |
| Served minus row baseline | +0.0073 [-0.0050, +0.0213] | -0.0009 [-0.0088, +0.0034] |
| Scale 2 minus scale 1 | -0.0040 [-0.0084, -0.0004] | -0.0011 [-0.0029, +0.0015] |

- The deck's overall record alone beats a coin flip in both phases. The served pairing model
  shows no advantage over it in either phase.
- Scored matches needed for 80% power (two-sided 5%) to show the served model beating the row
  baseline, at the observed event concentration: about 22,000 to 52,000 if the true gain is
  0.002; 3,600 to 8,400 if 0.005; 900 to 2,100 if 0.010. Confirmation had 1,163.5.
- For scale: a model that knew every true pairing probability under the simulated spread
  (sd 0.09) would gain roughly 0.016 over a coin flip.

### Assessment of the second pass (Codex `gpt-6.3-astra`, peeragent job `20261220T211307Z-dcf7070a`, 2026-12-20 UTC)

Status success; no repository file changed. Not a root round. Report verbatim:

> ## Errors found
>
> - **Interval fidelity.** `run_real.py` uses 2,000 posterior draws. Publication uses 10,000. All 92 parent rows reproduce exactly for point estimates, eligibility, worst opponent, cell counts, wins, priors and shares. All 92 performance intervals differ, by up to 0.00318 per endpoint. The embedded 10,000-draw production projection reproduces the published intervals exactly. This difference is too small to explain the substantial undercoverage.
> - **Match population.** Production uses stored `decks.archetype` labels and rejects ambiguous player names. `worker.py` rewrites 84,534 matches, including all 84,523 accepted decisive nonmirror matches and 11 excluded matches. No accepted result is missed. `gradient.py` counts 84,688 joined observations because it lacks the ambiguity guard. Using production eligibility changes the fitted slope from 0.06557 to 0.06602. No material result leakage found.
> - **Unbiasedness.** The claim is incorrect. Under the gradient, mean signed errors are +0.00582 ± 0.00156 below 100 matches and −0.00573 ± 0.00054 above 1,000. Pooled near-zero bias does not establish individual-deck unbiasedness.
> - **Deciding-cell terminology.** `aggregate.py` removes insufficiently observed opponents before computing the minimum. This differs from requiring the existing worst opponent to have evidence. Its `decide_n0` diagnostic also incorrectly uses the unrestricted minimum for the combined rule. The reported current-rule percentages survive checking actual named opponents.
>
> ## Numbers reproduced
>
> Independently rescored all 97 replicates, reran the gradient fit, rebuilt the event bootstrap and compared the real projection with the generated page.
>
> | Quantity | No gradient | Gradient |
> |---|---:|---:|
> | Performance optimism | 0.05767 | 0.04975 |
> | Performance regret | 0.03114 | 0.04029 |
> | Performance regret, 200+ | 0.02188 | 0.01870 |
> | Selected interval coverage | 12.5% | 34.4% |
> | Current floor regret | 0.05319 | 0.07247 |
> | Five-match floor regret | 0.07868 | 0.10471 |
> | Current floor deciding cell empty | 84.4% | 75.0% |
> | Named opponent actually worst | **0/32** | **0/32** |
>
> The null median maximum is 0.58367. All reported gradient estimates and bootstrap intervals reproduce. Eligibility counts, performance tie-breaking, field-weighted truth including mirrors, and full nonmirror minimum truth check out.
>
> Served minus pooled-row loss is +0.007323 development and −0.000863 confirmation. All eight reported event-bootstrap intervals reproduce. The pooled-row forecast is genuinely opponent-independent on the common scored grid.
>
> ## Overstatements and missing caveats
>
> - **0.575 and a real edge — follows narrowly.** The maximum alone is unexceptional under the null, with 21/33 null maxima at least this high. It cannot establish whether Necro Storm has an edge. The whole observed dataset could contain distinguishing information.
> - **Published intervals — supported conditionally.** Severe undercoverage occurs even under the null, including 71.7% coverage below 100 matches before selection. The estimator conditions on fitted priors and omits their estimation uncertainty. The generator also induces shared deck effects across cells. Holding truth's field fixed while retaining Dirichlet uncertainty generally adds interval width. This is a meaningful calibration failure under these generators, without establishing real-world coverage.
> - **Performance selection — follows.** Both generators show substantial optimism and better-than-random performance. The 200-match threshold reduces regret by 0.00926 ± 0.00450 and 0.02159 ± 0.00626 respectively, using paired errors. The first is borderline. Neither optimality nor general applicability follows.
> - **Floor versus random — follows.** Averaging over every eligible random choice gives paired advantages of 0.02958 ± 0.00545 and 0.02730 ± 0.00627. Advantages over the performance leader are 0.00509 ± 0.00685 and 0.00723 ± 0.00924. Similar observed results, with equivalence unresolved. Attribution of the first-pass reversal solely to approximation is unsupported because the generator and evaluation target also changed.
> - **Cell thresholds — supported for the tested rule.** Five-match filtering increases paired regret by 0.02549 ± 0.00855 and 0.03224 ± 0.00822. Its winner has exactly one qualifying opponent in 28/32 and 29/32 runs. This supports the proposed mechanism. An exploratory restriction requiring the original named worst opponent to have five matches instead changes regret by only +0.00627 and +0.00175.
> - **Resolving power — arithmetic correct, interpretation conditional.** The stated ranges reproduce from \(W(2.8\,SE/\delta)^2\). They assume independent additional events with similar size and dependence distributions. Accumulating matches within existing events offers no such guarantee. Confirmation has 7.21 effective events by weight concentration. These are approximate projections in scored-weight units.
> - **Row baseline — follows narrowly.** Both pooled row-versus-constant intervals exclude zero, barely in confirmation. Equal-event confirmation crosses zero. Neither pooled served-versus-row interval establishes superiority or equivalence.
> - **0.016 ceiling — rough scale only.** The quadratic approximation gives \(2(0.09)^2=0.0162\). Actual mean oracle gains over 50%, weighting opponents by field and candidates equally, are 0.0180 and 0.0197. The full generator includes deck-strength differences. Incremental gain over the row baseline is a different quantity.
>
> ## Replicate sufficiency
>
> 32 replicates support the large optimism, thin-deck undercoverage, floor-versus-random advantage and degradation from unrestricted opponent filtering within these generators. They provide weaker evidence for modest threshold differences, precise top-eight rates, tail quantiles, equivalence and mechanism attribution. A 50% proportion has roughly nine percentage points of Monte Carlo standard error. The two non-null scenarios reuse seeds.
>
> ## Finding statuses
>
> | Finding | Status | Severity | Reason |
> |---|---|---|---|
> | METH-001 | Supported | **Major** | Thin-evidence preference persists. The chosen deck's estimated floor exceeds its true minimum by 0.203 and 0.166 on average, and the named opponent is never the actual worst in either scenario. Better-than-random deck selection does not resolve the reader's worst-pairing decision. Comparative harm remains unproved. |
> | METH-002 | Supported in part | Major | Selection optimism and undercoverage are substantial across generators. The actual leader's bias remains unidentified. |
> | METH-005 | Supported in part | Major | Expanded evaluation adds valid baselines. Confirmation remains inconclusive, and the standing protocol still lacks those comparisons. Development resolves some differences. |
> | METH-006 | Supported | Major | Cell scoring cannot establish either call's decision quality. The simulation directly demonstrates divergence between deck selection and worst-opponent identification. |
> | METH-008 | Supported | Major | The sealed population remains selected. Expanded retrospective scoring does not establish transportability. |
>
> No repository changes remain. Verification completed without substantive blockers. A log generated by the older `peeragent inbox` executable was moved into the authorized scratch directory. Local operations status remains stale, with legality monitoring unavailable and nine pending release candidates.

### Host adjudication of the second-pass assessment (2026-12-20 UTC)

All four errors accepted. Corrections to the second-pass section, which is otherwise left as
written:

- "Taken deck by deck, estimates are unbiased" is withdrawn. Under the gradient, thin decks
  (under 100 matches) are estimated 0.006 too high and large decks (1,000 or more) 0.006 too
  low; only the pooled bias is near zero.
- The simulation used 2,000 posterior draws where the page uses 10,000; interval endpoints
  differ by up to 0.003, too little to explain the under-coverage.
- "Requiring matches in the deciding cell" described a rule that drops thin opponents before
  taking the minimum. Its winner had exactly one qualifying opponent in 28 and 29 of 32 runs,
  which supports the stated mechanism. Requiring the originally named worst opponent to have
  five matches instead changes regret by +0.006 and +0.002.
- The first-pass reversal on the floor cannot be attributed to the approximation alone; the
  generator and target also changed.
- Added by the assessor and accepted: the opponent the current floor names was the deck's true
  worst opponent in 0 of 32 replicates in both scenarios, and the chosen deck's stated floor
  exceeded its true minimum by 0.203 and 0.166 on average. Paired advantage of the current
  floor rule over a random deck: 0.030 ± 0.005 and 0.027 ± 0.006; over the performance leader:
  0.005 ± 0.007 and 0.007 ± 0.009. Paired gain from the 200-match rule: 0.009 ± 0.005 (no
  gradient, borderline) and 0.022 ± 0.006 (gradient).
- Under-coverage of the published intervals is a calibration failure under these generators
  (71.7% for decks under 100 matches even with no real differences); it does not establish
  real-world coverage. The resolving-power figures assume additional independent events of
  similar size.

Statuses after both passes (assessor's, accepted): METH-001 supported, major: as a way to
choose a deck the floor ranking is better than random and similar to the performance ranking,
but the floor value and the named worst opponent do not describe the deck's actual worst
pairing. METH-002 supported in part, major. METH-005 supported in part, major. METH-006
supported, major. METH-008 supported, major.

### Operator decisions after the second pass (2026-12-20 UTC)

Reply, verbatim: "let's go w your recommendations.  please continue". The packet's
recommendations, each of which files a design item only (no implementation without feature
design and a PR):

| Decision | Recommendation accepted | Authorises |
|---|---|---|
| 1. Floor presentation (METH-001) | Relabel: keep the floor ranking; stop presenting the value and named opponent as the deck's worst matchup; mark floors whose deciding pairing has no matches as unobserved. | Filing a design item for that change. |
| 2. Performance call (METH-002) | Design a minimum-evidence condition for the headline call (threshold set in design) and disclose that the intervals are too narrow for thin decks. | Filing a design item. |
| 3. Validation disclosure (METH-005, 008; 006 as a stated limit) | Add coin-flip and overall-record baselines and the intervals to the evaluator and the method panel; state that the matchup model is not shown to beat a deck's overall record. | Filing a design item. |
| 4. Tranche 2 (D1) | Start. | Opening the research engagement with the drafted packet; its kickoff and Checkpoint A remain operator turns. |

Not authorised: any implementation, any change to the estimator, priors or field model, and
copying the analysis scripts into the repository (asked, not answered).

### Operator decisions, 2026-12-20 UTC (tranche 2 kickoff and evidence retention)

Reply, verbatim: "i confirm, let's do it.  and yes, let's record the outputs.  keep going".

- Tranche 2 (D1): the four-facet split by model structure and the settings (mixed scope
  authority, standard verification; adversarial read and isolated evaluation both run) are
  confirmed. This is the orchestrator's kickoff and Checkpoint A.
- Evidence retention: authorised. Scripts, summary outputs and the three assessor reports were
  copied to `scripts/methodology_review/`; the database snapshot, the page data object and the
  97 replicate files to `data/benchmarks/methodology-review-deck-rankings-2026-12-20/` (local
  only, `data/` is untracked). Scratch paths named earlier in this record refer to the same
  files.

### Host measurements for tranche 2 (2026-12-21 UTC) — before assessment; SUPERSEDED by the served figures in "Host adjudication of the tranche 2 assessment"

Read-only on the 2026-12-20 snapshot, through the project's own `_production_inputs` and
`project_ranking_rows` at the published settings. Scripts and outputs:
`scripts/methodology_review/tranche2/{shape2.py,shape.json,weight.py,weight.json}`. Nothing in
the project, the page or the sealed artifacts was changed.

Table shape (92 deck rows against the 86 opponents that carry field share; mirrors excluded;
current-window cells):

- 7,826 deck-against-opponent pairings. 4,256 (54%) have no matches in the current window;
  1,321 have one; 1,237 have two to four; 518 five to nine; 238 ten to nineteen; 256 twenty or
  more. 44% have no matches in the fallback window either. The 80.7% figure recorded for
  tranche 1 counts all 259 labelled opponents, including those with no field share; both are
  correct on their own base.
- For the median deck, 23% of the field weight sits on pairings with no matches and 84% on
  pairings with fewer than five.
- Matches per deck row: quartiles 35, 115, 276; maximum 1,468. 19 rows have under 30 matches,
  45 under 100, 25 have 200 or more.
- Comparison graph: one connected group of 86 decks and 6 decks with no observed pairing; 2
  decks with matches have only wins or only losses.
- Closed three-deck sets with every pairing observed at least 3 times: 5,028, touching 72
  decks; at least 5 times: 2,555, touching 58; at least 10 times: 1,007, touching 35.
- Whole corpus: 106,578 round records from 2023-12-31 to 2026-11-29 (MTGmelee 84,069 in 1,003
  events; Topdeck 16,851 in 283; MTGO 5,658 in 809, about seven per event). Round numbers are
  not stored, only a match index within the event.

How much of the performance number is pairing data (85 eligible decks). For each deck, the
field-weighted average of n / (n + prior strength) over its pairings, taking the cell the
projection selects (current window if present, otherwise fallback). This approximates the
served projection; explicit overrides are not applied.

- Median 14% (quartiles 6% and 31%; maximum 66%). For the 24 decks with 200 or more matches
  the median is 51%.
- The published performance number correlates 0.85 with the deck's overall record shrunk toward
  50% with strength 15 (rank correlation 0.79; 0.89 for decks with 200 or more matches). Mean
  absolute difference 0.026 (0.015 for 200 or more); largest 0.108. The spread across decks is
  0.051 for the performance number and 0.063 for the shrunk overall record.
- The published leader (Necro Storm, 0.575 on 70 matches) has 8.5% of its number from pairing
  data and is also first by shrunk overall record (0.618).

### Draft findings, tranche 2 (D1), 2026-12-21 UTC — pre-assessment

Drafted while the tranche 2 synthesis
(`.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md`) is in verification;
"finding N" below refers to its "Cross-facet findings". Not yet assessed. Severities are the
host's drafts.

#### MR-DRTE/METH-009 — Most of each performance number is prior, and the pairing layer is not shown to add anything (D1) — draft severity: major

- **Observation.** For the median eligible deck, 14% of the performance number comes from
  pairing data and the rest from priors; 84% of its field weight sits on pairings with fewer
  than five matches (host measurements above). The number tracks the deck's shrunk overall
  record (correlation 0.85). On later matches the served cells were not distinguishable from
  the opponent-blind overall record: served minus overall record +0.0073 [-0.0050, +0.0213] on
  development and -0.0009 [-0.0088, +0.0034] on confirmation (expanded-outcome evaluation,
  second pass). Doubling the prior strength scored better on development (-0.0040 [-0.0084,
  -0.0004]) and no differently on confirmation.
- **Research.** No source compares per-pairing shrinkage with a one-strength model or an
  opponent-blind rate at a few matches per pairing (finding 1). The nearest outside test is
  close to the served form: a per-pairing rate shrunk toward 50% with ten pseudo-games was
  behind a single rating per player on sparse game sets (39 to 201 games per player) and slightly ahead
  only at thousands of games per player. Richer pairing models were ahead or level on accuracy
  on sparse data only in StarCraft II (finding 2). An opponent-blind rate was within 0.3 to 1.3
  points of rating systems with matches in random order, and 1.7 to 2.2 points behind the best
  under the study's preferred order (finding 3). Dense deck data show pairing
  structure exists when data allow, on a recovery task (finding 2). The differences at stake
  are small against the test sets used to find them (finding 10).
- **Affected outcome.** "Which deck to bring" and "how much to trust each number". The pairing
  layer also carries most of the method's operating burden: matrices per window, fallback
  windows, overrides.
- **Strongest counterargument.** The decks most readers choose among are the popular ones,
  where pairing data carry about half the number. The field re-weighting could matter when the
  field shifts, which a static comparison would not show. The evaluation is inconclusive in
  both directions, not evidence that the pairing layer is worse. The matchup table and the
  floor call need pairing estimates whatever the headline uses.
- **Choices.** (a) Retain; the limit is already to be stated under
  `feature-deck-rankings-call-honesty`. (b) Authorise a read-only comparison on the whole
  corpus (about 106,000 round records, against roughly 1,760 scored weights in the six frozen
  origins): rolling cut-offs; a constant, the overall record, per-pairing shrinkage in the
  current form, a shrunk one-strength model, and per-pairing shrinkage toward the one-strength
  prediction; identical test matches; results by the pairing's prior match count; paired
  intervals resampled by event; a combination test; plus a known-truth simulation at the real
  observation pattern under a one-strength truth and a cyclic truth (synthesis experiments 1
  to 3). These are estimator classes rerun from round records, not the served pipeline at each
  cut-off. (c) File a design item to make the overall record the headline number, with pairing
  data as supporting detail. (d) Replace the pairing layer with a one-strength model.
- **Host recommendation.** (b), analysis only; choose between (a) and (c) on its result. (d)
  has no support at this sparsity in either direction. (b) authorises no change to the method.

#### MR-DRTE/METH-010 — No number accounts for who was playing the deck (D1) — draft severity: not major; needs evidence

- **Observation.** Every list carries a player name; 6,254 names appear with two or more
  archetypes and cover 84% of lists and 72% of match sides, so separating player from deck
  looks feasible on counts. Names are matched by lower-cased text; 891 appear in more than one
  source and identity across sources is unverified (`player_aliases` is empty). No estimate
  carries a player term and no limit is stated.
- **Research.** No source applies a joint player-and-strategy model to card-game tournament
  data; player terms added accuracy in one game and not in another; reported adjustment sizes
  run from 0.2 to about 3.5 points on scales that cannot be compared (finding 5; synthesis
  contradictions 8, 9 and 11). Identity resolution is a precondition with its own error modes.
- **Affected outcome.** "Which deck to bring": a deck's number includes the strength of the
  people who chose it.
- **Strongest counterargument.** The advice is for a reader who will be one of those people;
  for a deck played by a broad population the mix may wash out; the adjustment can add bias if
  the skill measure is built from results with the same deck.
- **Choices.** (a) Retain and add the stated limit to `feature-deck-rankings-call-honesty`.
  (b) Authorise a read-only census and comparison: players seen under two or more decks, the
  connected set before and after leave-one-out trimming, a hand audit of a sample of name
  matches, and deck-only against deck-plus-player predictions on later events (synthesis
  experiments 5 and 6). (c) Defer.
- **Host recommendation.** (a) and (b). (b) is analysis only.

#### MR-DRTE/METH-011 — Which matches exist depends on earlier results, and its effect on the estimates is unmeasured (D1) — draft severity: not major; needs evidence

- **Observation.** Paper events pair by record each round; MTGO records are elimination
  matches only (about seven per event, 5% of round records). The estimator treats every match
  alike.
- **Research.** Every identifiability or recovery guarantee read assumes that which pairings
  are observed does not depend on realised results; one simulation finds one-strength
  estimates pushed to the extremes under record-based pairing; no source measures the effect on
  real tournament pairing estimates, and none compares elimination-only with all-round
  estimates (finding 4). The mechanism is established; its size is not.
- **Affected outcome.** Pairing estimates and the overall record alike.
- **Strongest counterargument.** Record-based pairing matches players of similar record, which
  may balance pilot strength within a match; elimination matches are a small share of the
  records; no source shows the per-pairing form is affected.
- **Choices.** (a) Retain with a stated limit. (b) Authorise a read-only check: pairing rates
  from elimination-only records against all-round records for the same pairings, and from
  early against late matches within paper events using the match index, with event-resampled
  intervals; and within-player early-against-late contrasts (synthesis experiment 4). The
  online-against-paper difference is confounded with the elimination difference and would be
  reported as such. (c) Defer.
- **Host recommendation.** (b) inside the METH-009 comparison, since it reuses the same data
  preparation.

#### MR-DRTE/METH-012 — The prior strength, the treatment of empty pairings and the interval method are untested design choices (D1) — draft severity: not major; extends METH-002

- **Observation.** Prior strength is fixed at 15. 29% of pairings (2,249 of 7,826) have two or
  more matches, which is where a strength could be estimated from. An empty pairing takes a
  row-level or pre-disturbance prior value; a pairing absent from the table takes a uniform
  prior. Intervals omit prior uncertainty and treat pairings in a row as independent; measured
  coverage was about 72% for decks under 100 matches (second pass).
- **Research.** Intervals that treat an estimated prior as known under-cover in normal-model
  studies, with no binomial or tournament result; average coverage does not protect a selected
  or outlying pairing (findings 6, 8). No source compares treatments of an unobserved pairing
  (finding 7). A minimum over shrunk values is pulled toward the centre, and a true minimum in
  an empty pairing cannot be reported (finding 9), consistent with METH-001's result that the
  named worst opponent was never the true worst. A fixed-recipe shrinker matched a fitted
  hierarchy on one error measure and not another in the one comparison read.
- **Affected outcome.** "How much to trust each number".
- **Strongest counterargument.** The disclosure already authorised under METH-002 addresses
  the reader-facing risk; a fitted strength may be weakly identified and no better.
- **Choices.** (a) Retain; disclosure only, as authorised. (b) Authorise read-only checks:
  performance with strength fixed at several values and fitted from pairings with two or more
  matches; whether the spread of pairing rates around the row rate depends on match count;
  empty-pairing treatments scored on later matches; and interval coverage by match-count band
  with a shared row-level error term added (synthesis experiments 7 to 10). (c) Design an
  interval change now.
- **Host recommendation.** (b) inside the same package; decide (c) in the feature design for
  `feature-deck-rankings-call-honesty` once (b) reports.

### Assessment of the tranche 2 drafts (Codex `gpt-6.3-astra`, peeragent job `20261222T003512Z-630b95b5`, 2026-12-21 UTC)

Verbatim, headings demoted. Also saved as
`scripts/methodology_review/codex_assessment_4_tranche2_drafts.md`.

#### MR-DRTE — Independent tranche 2 assessment

##### Errors found

**The host measurements describe a different table from the served projection.** This materially changes METH-009 and METH-012.

- `shape2.py` measures the legacy era ledger. `weight.py` obtains the published performance correctly, then compares it with statistics calculated from that ledger. Neither uses the selected projection cells for its explanatory measurements.
- `scripts/refresh_best_call_ranking.py:1829–1840,1954–1958` constructs fresh recency-weighted shares and applies positive-support interval overrides. `deck_ranking_projection.py:175–218` and `deck_ranking.py:99–116` resolve override first, then era if present, then fallback. An era cell with zero matches wins over a populated fallback absent an override.
- Of 7,826 ledger cells, 4,351 receive overrides, 2,174 change wins or sample size, and 4,350 change prior mean. Of 838 empty era cells with populated fallbacks, 442 gain direct evidence through overrides and 396 remain empty.
- All 260 published field labels have positive share. The 174 opponents outside the ledger account for 5.11% of field mass and receive weak Beta(1,1) priors. All 7,826 ledger shares differ from their published equivalents. Structural mirrors contribute 50% to performance.
- `n/(n+K)` is the correct coefficient on a selected cell's observed rate conditional on its prior. It does not measure the fraction of the performance number attributable to matching information. Every positive-support selected cell here uses a strength-15 leave-cell-out marginal (`analytics/eras/consume.py:875–902`). Other cells borrow marginal or pre-disturbance evidence, potentially including earlier results of that very pairing. The prior is itself estimated from matches.
- The draft's overall-record formula matches the second pass's `row-pooled` formula, but its inputs differ for **all 85 eligible decks**. `expanded_eval2.py:98–122` pools selected source cells. The first pass's `row-marginal` is a different, opponent-dependent comparator.

The synthesis's adversarial gate remains open. My source checks also found material qualifications below.

##### Numbers reproduced

I independently reran the production inputs and projection read-only. All 92 performance values and all 23,834 published non-mirror cells' wins, counts, means and prior parameters matched the retained page exactly.

| Measurement | Host calculation reproduced | Served calculation |
|---|---:|---:|
| Empty non-mirror cells, 92 rows | 4,256/7,826 = 54.38% | 19,483/23,834 = 81.75% |
| Median non-mirror field mass under five matches, 92 rows | 83.45% | 55.13% |
| Same, 85 eligible rows | 81.10% | 53.09% |
| Median direct coefficient, eligible rows | 13.94% | 23.40% |
| Median direct coefficient, 200+ matches | 50.88%, 24 decks | 45.61%, 44 decks |
| Performance versus shrunk pooled record, Pearson | 0.849 | 0.974 |
| Same, tie-aware Spearman | 0.784 | 0.963 |
| Mean absolute difference | 0.02586 | 0.01111 |
| Necro Storm matches / direct coefficient | 70 / 8.46% | 125 / 16.06% |
| Necro Storm shrunk pooled record | 0.6176 | 0.6107 |

Served direct coefficients use the full performance denominator, assigning zero direct coefficient to mirrors. Renormalizing over non-mirrors gives 23.60% and 45.92%. Holding the host's original 24 large decks fixed gives 55.65% on the full denominator. Necro Storm remains first by both performance and pooled record.

The earlier 80.7% empty figure is correct for eligible rows, 17,757/22,015. The published median empty field mass there is 15.93%. Among eligible decks, 1,489 of 3,570 unordered pairs have at least two matches. The draft's 2,249 are directed legacy cells. Its graph also confuses six isolated vertices with six zero-match rows. Grixis Stompy has 14 ledger matches but lacks a reverse field column.

The expanded-outcome differences and intervals agree with `second_pass/power.json`. The source/event counts reproduce. The 6,254 mover names and 891 cross-source names reproduce. The 72% mover share is approximately right among event-and-name-linked sides, 143,026/198,402. Across all recorded sides it is 69.66%.

##### Finding by finding

**METH-009.** The corrected correlation strengthens the descriptive similarity; the corrected weights weaken the account of extreme sparsity. Neither establishes incremental predictive value. Strong shrinkage is expected at low counts and can be optimal. A small coefficient on a systematic departure can still change a close decision. The strongest counterargument is that the pooled rate inherits historical opponent mix, whereas the headline targets a specified future field. The matchup table and floor also retain independent uses, so the claimed avoidable operating burden is unmeasured.

The Tang attestation confirms `(5+w)/(10+n)`, the 38.7–200.7 games-per-player range, losses to scalar ratings on documented sparse sets, and the slight dense Hearthstone advantage. Its neutral prior differs materially from a fitted deck prior. The StarCraft II accuracy gains are real but contested across samples and metrics. Tennis also had a reported accuracy tie, and Dota 2 little improvement. Dense deck results concern recovery.

The Bober CS:GO comparison is mischaracterized. Its prediction is `(1+w(A)−w(B))/2`, explicitly using the opponent. Random acquisition gives the quoted 0.3–1.3 points against team rating systems. Weighted acquisition gives 1.7–2.2 against Glicko-2, **2.5–3.1 against the best player-based system**. Acquisition was nonchronological. This is weak evidence for the project's opponent-blind baseline.

**METH-010.** The served estimates omit player effects. The template already cautions that intervals omit some pilot effects. The existing experimental `feature-player-effect-diagnostic` and `analytics/players/` distinguish player-aware prediction from player-neutral deck assessment. That distinction is missing from the proposal. The strongest counterargument concerns the target population and whether adjustment would remove relevant familiarity or introduce selection bias.

Chen's source records show player terms improved accuracy in **both** games, by 3.20 and 0.37 points. Interactions added 1.42 and a nonsignificant 0.13. The cited chess figure is a residual adjusted difference; the informal Hearthstone range extends to −4.64 points. These are incomparable quantities, not a common adjustment range.

**METH-011.** Hamilton and Tawn support extremising finite-sample Bradley–Terry bias under simulated Swiss schedules. Crippa explicitly excludes outcome-selected graphs. Shah and Fang describe fixed or homogeneous random settings. These results do not establish bias in the served estimator.

The unsourced counterargument is mathematically substantive. With complete observed history, a correctly specified conditional outcome model and a parameter-independent pairing rule given that history, the sequential likelihood factors into outcome terms and ignorable scheduling terms. Finite-sample estimator bias can remain. Missing earlier rounds, omitted skill, changing strength and selective publication can violate the conditions. Pilot skill is one possible channel; its dominance is unproved.

**METH-012.** “Untested” is inaccurate. Strength scales 0.5, 1 and 2 and plan borrowing were scored. Interval coverage was simulated. The unresolved questions concern calibration, causes and alternatives. Strength 15 applies to supplied cells here; absent cells have strength 2.

Yoshimori–Lahiri supports the corrected plug-in coverage ranges of 88.1–94.8% overall and 78.1–88.0% for a difficult area. Armstrong and Hoff support the average-versus-selected coverage warning. These are normal-model analogies. Jensen's fixed recipe nearly matched MAE, 4.41 versus 4.40, with worse RMSE. The 71.7% project coverage is generator-specific. An empty pairing **can** be named lowest, including through a pre-disturbance prior. The synthesis's inference about an average row prior cannot be generalized to this pipeline.

##### Can the proposed analysis settle it

**Partly.** The whole-corpus comparison can measure retrospective relative predictive performance of estimator classes under declared historical conditions. It cannot establish the best current served headline by itself.

- The 106,578 records include exclusions, training observations and multiple regimes. Approximately 84,500 were decisive differently labelled matches in the earlier simulation. Effective test volume depends on event concentration, overlapping origins and eligibility.
- Fixed retrospective taxonomy introduces hindsight. Era-specific results and recent-regime replication matter more for transfer than a pooled historical victory. Simple implementations omit consequential differences in selected evidence, prior construction and field weighting.
- A cheaper discriminating comparison uses frozen selected cells, pooled rows, a reciprocal two-row baseline and an explicit pairing residual ablation on identical outcomes. End-to-end checks at additional recent origins distinguish estimator effects from pipeline effects. A decision-relevant tolerance and call-level outcomes are needed to establish equivalence or practical benefit.
- METH-010 can establish incremental prediction for recognizable repeat handles. It cannot identify causal deck strength or the reader's expected advantage. Source-local identities, earlier-event-only histories and player-neutral evaluation distinguish those questions. Under source-specific matching, excluding Unknown/Conflict and requiring separate events, only 787 mover handles cover 6,586 of 30,478 current-regime match sides.
- METH-011's online/paper contrast confounds venue with selection. `ingestion/cache.py:46–60` flattens rounds and `store.py:678` enumerates matches. Index alone establishes neither chronology nor round boundaries. Within-player comparisons still condition on survival. Verified within-event round metadata or simulated adaptive schedules would isolate more of the mechanism.
- METH-012 can compare prediction and simulated coverage. Single later binary outcomes cannot directly verify latent probability interval coverage. Uniform and strength-15 neutral priors give identical empty-cell point predictions. Spread comparisons need to account for binomial noise, reciprocal duplication and estimated row means.

##### Coverage

| Domain-map families | Coverage |
|---|---|
| P2, P3, P4, P5, P6, P8, P10, P12 | Substantively compared, with P6's applicability narrowed and P8's evidence qualified above |
| P1, P7, P11, P14, P15 | Examined as baselines, neighbours or analogies; little direct decision evidence |
| P9, P13 | Explicitly excluded under the public-results constraint |

No sampled P-family appears wholly omitted from the synthesis. The proposed empirical package covers considerably fewer families. P15 remains particularly remote from an operational event-level comparison.

I broadly agree with the category crosswalk. Within-player contrasts are not automatically negative controls. Data thinning is distinct from temporal validation. Graph topology remains diagnostically relevant even when active sampling is unavailable. Forecast combination is broader than shrinking toward a model prediction. Identity resolution is a genuine prerequisite. The P6 correction is justified.

##### Finding statuses

| Finding | Status | Severity | Assessment |
|---|---|---|---|
| MR-DRTE/METH-009 | Supported in part | Not major independently | Incremental benefit remains unresolved. Restate separately from METH-008, which concerns selected validation populations. The disclosure overlaps METH-005/008; the estimator question is distinct. |
| MR-DRTE/METH-010 | Supported in part | Not major | Player composition is unadjusted. Material distortion of the intended deck comparison remains unmeasured. |
| MR-DRTE/METH-011 | Supported in part | Not major | Selection mechanisms exist. Evidence does not establish consequential bias in these estimates. |
| MR-DRTE/METH-012 | Supported in part | Not major independently | Several choices have already been tested. The demonstrated interval risk remains material under METH-002. |

**Missing D1 finding — reciprocal inconsistency. Supported, major.** Among 3,570 eligible unordered pairs, observed wins and counts are perfectly reciprocal, yet 625 estimated probability sums differ from one by over ten percentage points. The maximum discrepancy is 36.14 points. Averaging each direction with the complement of its reverse, holding other cells fixed, changes the performance leader from Necro Storm to Sultai Hogaak and the floor leader from 4c (no Red) Midrange to Dimir Reanimator. This is a sensitivity result, not evidence that either replacement wins more. For the same decisive match scored in both directions, convexity guarantees that this reconciliation cannot worsen their equally weighted log or Brier loss. The existing evaluator already records reciprocity discrepancies.

METH-001 remains supported and major, METH-002 supported in part and major, and METH-008 supported and major. The corrected measurements reinforce the importance of distinguishing the actual served estimator from approximations.

**Verification and workspace.** Read-only DuckDB and independent projection checks completed. No tracked files changed. Scratch work stayed in the specified directory. The initial legacy `peeragent inbox` executable created one ignored failure log under `.peeragent/runs/`; subsequent inbox checks used the current executable. The local operations projection reports a stale refresh and pending release candidates. No refresh or external search was performed.

### Host adjudication of the tranche 2 assessment (2026-12-21 UTC)

All of the assessor's corrections are accepted. The host re-measured on the served cells
(`scripts/methodology_review/tranche2/served.py`, `served.json`) and reproduced every figure in
the assessor's "Served calculation" column and its reciprocity result exactly.

| Assessor's point | Host disposition |
|---|---|
| The host measurements used the legacy ledger, not the served cells (overrides, published shares, 260 opponents) | Accepted. The "Host measurements for tranche 2" section above is superseded by the served figures below; `shape2.py` and `weight.py` are kept as run and marked superseded in the README. |
| n / (n + K) is a coefficient on a cell's own rate, not the share of the number due to matchup information; the prior is itself built from matches | Accepted. "Most of each performance number is prior" is withdrawn as a statement about information. |
| A low coefficient is what shrinkage looks like at low counts and does not show the pairing layer adds nothing | Accepted. METH-009 is restated as an unresolved estimator question. |
| The outside "opponent-blind" study uses both units' rates and a non-chronological order | Accepted; corrected in the synthesis (correction 4). |
| METH-012 "untested" is inaccurate: three strength scales and a plan prior were scored, coverage was simulated; absent cells have strength 2; an empty pairing can be named lowest | Accepted; the draft is corrected. |
| The whole-corpus comparison cannot by itself establish the best current headline; a cheaper design uses frozen selected cells with ablations on identical outcomes | Accepted; the recommendation changes to that design. |
| Mover coverage under source-specific identity is far lower in the current regime (787 handles, 6,586 of 30,478 sides) | Accepted; replaces the host's corpus-wide count as the feasibility figure. An existing item `feature-player-effect-diagnostic` and `analytics/players/` cover part of this and were missed by the host. |
| Round numbers are not stored and the match index gives no round boundaries | Accepted; the early-against-late design in METH-011 is withdrawn. |
| New finding: reciprocal inconsistency | Accepted and reproduced; filed as METH-013. |

Served measurements (85 eligible decks, published cells and shares):

- 80.7% of non-mirror pairings have no matches (81.7% over all 92 rows). The median deck has
  53% of its non-mirror field weight on pairings with fewer than five matches and 16% on
  pairings with none.
- Median coefficient on a pairing's own matches, field-weighted: 23%; 46% for the 44 decks with
  200 or more matches.
- The performance number correlates 0.974 with the deck's overall record shrunk toward 50%
  (mean absolute difference 0.011, largest 0.074). The first three decks by performance are
  the first three by shrunk overall record.
- 1,489 of 3,570 unordered eligible pairs have two or more matches.
- Reciprocity: for all 3,570 pairs the wins and counts in the two directions agree, but the
  two estimated probabilities do not sum to one: 1,390 pairs are off by more than 5 points, 625
  by more than 10, the largest by 36; median 3.5. Averaging each direction with the complement
  of its reverse changes the performance leader from Necro Storm (0.575) to Sultai Hogaak
  (0.546), with Necro Storm third (0.541), and the floor leader from 4c (no Red) Midrange to
  Dimir Reanimator. This is a sensitivity result, not evidence that either replacement wins
  more.

Finding statuses after assessment (the assessor's, accepted):

| Finding | Status | Severity | Statement after assessment |
|---|---|---|---|
| MR-DRTE/METH-009 | supported in part | not major on its own | Whether the pairing layer improves the headline over a deck's overall record is unresolved: the two correlate 0.974 and the evaluation cannot tell them apart. No outside source settles it. Distinct from METH-008 (validation population). |
| MR-DRTE/METH-010 | supported in part | not major | Player mix is unadjusted; whether it distorts the deck comparison is unmeasured. Feasibility is weaker than first counted. |
| MR-DRTE/METH-011 | supported in part | not major | Selection mechanisms exist; no evidence of consequential bias in these estimates. The data cannot support an early-against-late check. |
| MR-DRTE/METH-012 | supported in part | not major on its own | Strength scales and coverage were tested; calibration by band and alternatives are open. The interval risk stays under METH-002. |
| MR-DRTE/METH-013 (new, from the assessor) | supported | major | The same pairing gets two estimates that do not sum to one, by more than 10 points for 625 of 3,570 pairs, because each direction is shrunk toward its own deck's prior. Reconciling them changes both published leaders. |
| MR-DRTE/METH-001, 002, 008 | unchanged | major | |

Coverage reported by the assessor for D1: compared P2, P3, P4, P5, P6, P8, P10, P12; examined
as baselines or analogies P1, P7, P11, P14, P15; excluded with the sample P9, P13; none
unexamined.

### Operator decisions, tranche 2 packet (2026-12-21 UTC)

Reply, verbatim: "i approve, let's keep going". It answered a packet that ended "Do you approve
recommendations 1 to 5 as stated, or which would you change?" The recommendations, and so what
the reply authorises and nothing more:

| # | Finding | Decision | Authorises |
|---|---|---|---|
| 1 | Tranche 2 research gate | Accept on the host's check | Treating the tranche 2 synthesis as verified with the limit recorded in its `dispatch.md`: corrections 3 and 4 were not re-read by a fresh reader. |
| 2 | MR-DRTE/METH-013 | Accept, design only | Filing one design item for reciprocal pairing estimates. No implementation. |
| 3 | MR-DRTE/METH-009, METH-013 | More evidence | One read-only analysis on the frozen served cells scoring served, reconciled, overall-record and pairing-adjustment-removed predictions on identical later matches. |
| 4 | MR-DRTE/METH-010, METH-011 | Accept as stated limits | Adding two stated limits (player mix; results-dependent pairing) to `feature-deck-rankings-call-honesty`. No further analysis on either. |
| 5 | MR-DRTE/METH-012 | Accept, carried | Carrying interval calibration by match count into that item's design. No separate action. |

No change to the method or the page is authorised.

### Pairing-layer ablation, results (host, 2026-12-21 UTC) — before assessment

Script and output: `scripts/methodology_review/tranche2/ablation.py`, `ablation.json`. Read-only
on the 2026-12-20 snapshot. It takes the frozen scale-1 cells at the six benchmark origins
(`data/benchmarks/deck-rankings-evaluation-v1/<origin>/predictions.json`) and scores six
predictions built from those same cells on the same later matches, both directions of each
match at half weight, mirrors left out:

- served: the frozen probability;
- reconciled: the mean of the served probability and the complement of the reverse cell's;
- ablated: the cell's own prior mean, which is the served value with the pairing's own matches
  removed (identical to served where the pairing has no matches);
- pooled-row: the deck's pooled record over its selected cells, shrunk to 50% with strength 15;
- two-row: the pooled-row values of both decks combined on the log-odds scale, so the two
  directions sum to one;
- constant: 50%.

Checks: the script reproduces the earlier served minus pooled-row differences (+0.0073
development, -0.0009 confirmation) and the same scored weights (599.5 and 1,163.5); recomputing
each origin's served performance from its cells matches the frozen value to 1e-15.

Log loss, all scored cases (lower is better):

| Phase | Events | Weight | served | reconciled | ablated | pooled-row | two-row | constant |
|---|---|---|---|---|---|---|---|---|
| Development | 43 | 599.5 | 0.6967 | 0.6958 | 0.6909 | 0.6894 | 0.6861 | 0.6931 |
| Confirmation | 36 | 1,163.5 | 0.6896 | 0.6889 | 0.6910 | 0.6905 | 0.6880 | 0.6931 |

Paired differences, match-weighted, 95% intervals from 2,000 resamples of events:

| Difference | Development | Confirmation |
|---|---|---|
| served minus ablated | +0.0058 [-0.0069, +0.0190] | -0.0013 [-0.0120, +0.0051] |
| served minus pooled-row | +0.0073 [-0.0054, +0.0208] | -0.0009 [-0.0096, +0.0033] |
| served minus two-row | +0.0107 [-0.0033, +0.0262] | +0.0017 [-0.0063, +0.0059] |
| served minus reconciled | +0.0009 [+0.0007, +0.0012] | +0.0008 [+0.0007, +0.0009] |
| reconciled minus two-row | +0.0097 [-0.0041, +0.0250] | +0.0009 [-0.0071, +0.0051] |
| two-row minus pooled-row | -0.0033 [-0.0075, -0.0000] | -0.0025 [-0.0052, -0.0001] |
| served minus constant | +0.0036 [-0.0084, +0.0155] | -0.0035 [-0.0130, +0.0016] |
| two-row minus constant | -0.0071 [-0.0156, -0.0004] | -0.0052 [-0.0102, -0.0003] |
| pooled-row minus constant | -0.0037 [-0.0082, -0.0003] | -0.0026 [-0.0052, -0.0002] |

By the pairing's own match count at the origin (served minus ablated): 1 to 7 matches +0.0091
[-0.0051, +0.0233] development (weight 209), -0.0013 [-0.0109, +0.0056] confirmation (482);
8 or more matches +0.0053 [-0.0178, +0.0285] development (297.5), -0.0020 [-0.0221, +0.0104]
confirmation (460). Cases on pairings with no matches: weight 93 and 221.5.

Host reading, before assessment:

- The pairing adjustment (served against ablated) shows no detectable gain or loss; the sign
  differs between the phases, and it is not detectable even where pairings have eight or more
  matches. METH-009 stays unresolved on this evidence. No equivalence tolerance was declared,
  so "no detectable difference" is not "equivalent".
- Served minus reconciled is positive in both phases with a narrow interval, but this is
  guaranteed by construction: each match is scored in both directions, and the loss of an
  averaged probability is never above the average of the two losses. It measures the cost of
  the inconsistency under this score (0.0008 to 0.0009), not a discovered advantage.
- The two-row prediction is the lowest in both phases and is the only one of the non-constant
  predictions whose interval against the constant and against pooled-row excludes zero in both.
  The margins are small, eleven comparisons were made without adjustment, and the evaluation is
  retrospective and unsealed. The served prediction is not distinguishable from it.
- Calls: the performance leader differs between served and reconciled at two of the six origins
  (2026-08-17: Aluren against Dimir Tempo; 2026-08-24: Dimir Delver against Dimir Tempo) and
  between served and two-row at two (2026-07-13, 2026-08-24). The leaders' later records are
  too thin to compare (0 to 137 matches; most under 6), so call-level outcomes do not
  discriminate. Pooled-row and two-row leaders here carry no minimum-evidence condition.

### Assessment of the pairing-layer ablation (Codex `gpt-6.3-astra`, peeragent job `20261222T025841Z-a0045337`, 2026-12-21 UTC)

Verbatim; also saved as `scripts/methodology_review/codex_assessment_5_pairing_ablation.md`.
Line numbers in it refer to this record as it stood when assessed. Not a root assessment round.

#### Independent assessment — pairing-layer ablation

**The numerical results reproduce exactly. Both finding statuses should remain unchanged.** The main corrections concern what was ablated, incomplete directional coverage, and how much of the two-row result follows mechanically from reciprocity.

#### 1. Is the script correct?

**Yes for the implemented comparison, with qualifications about its interpretation.** I reran the calculation against the specified snapshot, capturing the output in memory. The complete JSON matched, including intervals and leader follow-ups.

##### Prediction construction

| Prediction | Assessment |
|---|---|
| Served | Correct. Uses the frozen scale-1 probability. |
| Reconciled | Correct where both directions exist. Otherwise retains served. |
| Ablated | Correct removal of the selected cell's direct likelihood contribution, conditional on its frozen prior. It does not remove every historical result of that pairing. |
| Pooled-row | Correct selected-cell aggregate with 7.5 pseudo-wins and 15 pseudo-matches. |
| Two-row | Correct reciprocal log-odds difference. An absent opponent row implicitly receives 50%. |
| Constant | Correct at 50%. |

Source: `scripts/methodology_review/tranche2/ablation.py:89–125`.

##### Ablation and evidence provenance

I checked every non-mirror scale-1 cell across the six origins.

| Source | Cells | What ablation retains |
|---|---:|---|
| Current-direct | 14,235 | Leave-cell-out marginal |
| Localized-clean-direct | 3,164 | Leave-cell-out marginal |
| Era, pre-disturbance | 10,809 | Historical pairing-sensitive prior |
| Era, marginal | 9,580 | Frozen marginal |
| Missing | 17,385 | Weak 50% prior |

All 17,399 positive-support cells were direct overrides. Their posterior means matched `(wins + K × prior_mean)/(n + K)`. All era and missing cells had zero support and were unchanged by ablation.

The direct priors explicitly exclude selected observation IDs (`analytics/eras/consume.py:875–902,950–978`). Positive-support overrides replace the original source (`scripts/refresh_best_call_ranking.py:1952–1977`). The ablation correctly uses the selected override's prior.

However, the era construction explicitly shrinks earlier results of the same pairing into the pre-disturbance prior (`analytics/matchup.py:994–1016`). I found **7,674 zero-support pre-disturbance cells with earlier records of that pairing** in the training snapshots.

Consequently, the proposed wording at review record lines 1638–1639 is too broad. This is a **direct-evidence ablation with frozen priors and evidence selection**. It does not rerun source selection after deleting matches or establish a pairing-free estimator.

##### Pooling and leakage

I reconstructed the selected observations from each training snapshot using its recorded windows and physical match IDs.

- All 17,399 positive-support cells matched their stored observation digest, count and wins.
- Zero duplicate physical IDs occurred within a deck's pooled row.
- **504 of 519 nonempty rows combined different selected windows.**
- Only 1,541 of 17,399 direct priors equalled the pooled-row calculation with that cell subtracted.

The pooling therefore measures a selected, heterogeneous-window record. Calling it a deck's unrestricted overall record overstates its scope. The two-row model also uses the historical head-to-head observations through both decks' strength estimates. This is legitimate for a strength-only prediction, although those estimates are dependent.

Sources: `analytics/match_results.py:865–883,1008–1031`, `expanded_eval2.py:98–122`, `ablation.py:89–100`.

I found no later-match leakage into predictions. All six training snapshot hashes matched their forecast metadata, their latest tournament dates preceded cutoff, and training and held-out event IDs had zero overlap within each origin.

There is a separate taxonomy limitation. All six frozen rules hashes differ from the current rules hash. The color-split hashes matched. The script disables the rules-hash check, so current classification determines evaluation labels (`ablation.py:75–85`, `workflows/ranking_benchmark.py:814–830`). This is consistent with the earlier expanded evaluation's disclosed limitation.

##### Scoring and bootstrap

The physical-match deduplication, exclusion of mirrors, complementary outcomes, log loss and paired event resampling are correctly implemented (`ablation.py:53–55,127–144,187–207`, `workflows/deck_ranking_evaluation.py:486–515`).

The directional coverage needs explicit reporting.

| Phase | Both directions | One direction | Neither | Scored weight |
|---|---:|---:|---:|---:|
| Development | 568 | 63 | 62 | 599.5 |
| Confirmation | 1,096 | 135 | 94 | 1,163.5 |

The script scores available directions at half weight. It does not score every physical match in both directions.

The bootstrap resamples whole events jointly across methods and recomputes weighted ratios. This is appropriate for the stated match-weighted comparison conditional on the frozen predictions. It does not capture training uncertainty, shared pilots across events or variation across future regimes. Confirmation is particularly concentrated. Its three largest events contribute 684.5 of 1,163.5 weight, or 58.8%.

No quarantine fallback occurred at any origin (`ablation.json:3–82`).

##### Leader recomputation

The field-weighted recomputation is correct for the frozen eligible rows. Maximum absolute error was `5.55 × 10⁻¹⁶`. Mirrors retain 50%, and all methods inherit the same eligibility flags (`ablation.py:146–181`).

The host's statement that pooled-row and two-row have no minimum-evidence condition requires qualification. Production eligibility already requires positive direct support and presence (`advisory/deck_ranking.py:353–358,387–397`). The comparison imposes no **additional** minimum sample size.

#### 2. Assessment of the host's reading

**Pairing adjustment — supported within the tested comparison.** Served minus ablated changes sign across phases. Both overall intervals and both eight-or-more-match intervals include zero. The evidence does not establish equivalence (`ablation.json:104–110,286–292,470–476`, and the confirmation `n>=8` block).

**Reconciliation — correct mathematical conclusion, inaccurate premise.** For a complete match, let \(x\) and \(y\) be the two forecasts' probabilities assigned to the outcome that occurred. The loss difference is

\[
L_{\rm served}-L_{\rm reconciled}
=\log\left(\frac{x+y}{2\sqrt{xy}}\right)\geq 0.
\]

Equality holds when the directions agree. For a one-sided match, the reconciliation fallback leaves the prediction unchanged. Its difference is exactly zero.

Thus non-negativity is guaranteed for the overall score and every whole-event resample here. Strict positivity and the size of the gap depend on observed disagreements. The host's assertion that each match is scored twice is false, but its conclusion survives the correction.

The reproduced differences are **0.0009203 and 0.0007822**. Among complete matches alone, they are approximately 0.0009713 and 0.0008303. This is the measurable penalty under symmetric scoring. It provides no independent evidence that reconciliation improves the directional headline decision.

**Two-row — numerically supported, inferentially fragile.** It has the lowest point loss in both phases. The reported intervals against both pooled-row and constant exclude zero. The exact upper endpoints against pooled-row are −0.00001395 and −0.00012484 (`ablation.json:139–145,505–511`).

Two qualifications matter.

- The script omits ablated versus constant and ablated versus pooled-row from its eleven comparisons (`ablation.py:44–48`). My additional 100,000-event-resample calculation found both differences crossed zero in both phases. The uniqueness claim survives that check.
- The two-row advantage over pooled-row partly arises from repairing directional disagreement. Section 5 quantifies this.

The host correctly identifies multiplicity, retrospective reuse and inconclusive comparisons against served. The results justify continued evaluation of two-row, with insufficient evidence to select it.

**Calls — mostly supported.** The named leader changes reproduce. The leader follow-ups range from zero to 137, and 18 of 24 method-origin entries have fewer than six matches.

The description understates one informative disagreement. On August 17, Aluren went 80/137 and Dimir Tempo 50/111. On August 24, Dimir Delver had no follow-up and Dimir Tempo went 29/55 (`ablation.json:1163–1191,1257–1285`). One substantial disagreement and one unobservable comparison cannot establish a better selection policy. The records also reflect different realized opponents and pilots.

#### 3. Finding statuses

| Finding | Status | Severity | Change |
|---|---|---|---|
| MR-DRTE/METH-009 | Supported in part, unresolved | Not independently major | Unchanged |
| MR-DRTE/METH-013 | Supported | Major | Unchanged |

**METH-009.** The direct ablation and pooled comparison provide more relevant evidence than the earlier correlation. Neither demonstrates incremental benefit or establishes that the pairing layer is dispensable. Served minus pooled-row was +0.007323 in development and −0.000863 in confirmation, with both intervals crossing zero. The headline's field-standardized decision remains unevaluated.

**METH-013.** The inconsistency is a genuine probability-coherence defect under the shared decisive-match target. The existing published-page measurement found 625 of 3,570 eligible pairs disagreeing by over ten percentage points and changes to both published leaders (review record:1589–1595). The present analysis adds two performance-leader changes across six historical origins. Its mechanically favorable loss comparison reinforces the coherence concern without validating a particular remedy.

#### 4. What remains unknown and the cheapest decision evidence

This comparison cannot establish superior future deck selection, field-standardized headline accuracy, floor quality, uncertainty calibration, or equivalent predictive performance. It also cannot separate the value of opponent strength from the value of pairing-specific deviations.

I recommend two bounded steps.

1. **Reuse the existing frozen cells.** Compare reconciled served, reconciled pooled-row, two-row, and a reciprocal strength model with a shrunk head-to-head residual. Hold coverage and eligibility fixed. Report complete-direction and one-sided cases separately, event concentration, leave-one-event-out sensitivity, and predictions for actual leader disagreements. This isolates the contribution of reciprocity, opponent strength and pairing-specific information.
2. **Freeze the decision rule before fresh outcomes.** Specify an acceptable loss difference, a headline decision criterion and minimum follow-up coverage. Evaluate untouched chronological origins with aligned taxonomy and event-level uncertainty. Compare candidate calls against a common target field where support permits. Report abstentions where that comparison is unsupported.

If reciprocal probabilities are a product requirement, the current served representation already fails it. That decision can be taken independently of a predictive superiority test. The choice between reconciliation and strength-only replacement requires the second step.

#### 5. Additional findings

**Approximately half of two-row's advantage over pooled-row is obtainable mechanically.**

I added an in-memory comparator that averages pooled-row with the complement of its reverse wherever available, preserving pooled-row otherwise.

| Log loss | Development | Confirmation |
|---|---:|---:|
| Pooled-row | 0.689407 | 0.690513 |
| Reconciled pooled-row | 0.687675 | 0.689260 |
| Two-row | 0.686077 | 0.687989 |

Reconciliation alone accounts for **52% and 50%** of the observed improvement. With 100,000 paired event resamples, the remaining two-row minus reconciled-pooled differences were:

- Development −0.001598 [−0.005541, +0.001588]
- Confirmation −0.001271 [−0.003872, +0.001229]

This weakens the case for specifically choosing the log-odds combination.

**Two-row cannot express matchup-dependent ranking reversals.** Its probability is strictly increasing in the subject's pooled strength for every fixed opponent (`ablation.py:122–124`). Under a shared field, its performance ordering therefore follows pooled strength. Changes in the target field can change predicted performance but cannot reorder those strengths.

Pooled-row's structural mirror treatment can change the ordering. On August 17, Aluren's underlying pooled rate was 0.56878 versus 0.56818 for 4c (no Green) Reanimator. Their different mirror shares reversed the published-style weighted values to 0.5663 and 0.5676 respectively (`ablation.json:1134–1152`). The latter deck had only seven selected matches.

That distinction matters for METH-009. A strength-only replacement would remove a substantive capability of the headline, even if its average match loss proved competitive.

#### Changes and verification

- **Project code, review record, benchmark artifacts and data:** unchanged. No commit.
- **Verification:** exact JSON reproduction, six snapshot checks, selected-match reconstruction, directional coverage audit and additional in-memory bootstrap comparisons completed.
- **Incidental files:** the initial PATH-resolved `peeragent inbox` command produced two ignored failure logs under `.peeragent/runs/` (`20261222T025851.365518000Z-31651-codex.log` and `20261222T025901.972943000Z-31671-codex.log`). Subsequent inbox checks used the installed 0.11.1 executable successfully. No analysis files were created.
- **Blockers:** none for this assessment. The local operations status independently reports a stale refresh, unavailable legality monitoring and pending release checks. No refresh or network call was performed.

### Host adjudication of the ablation assessment (2026-12-21 UTC)

All corrections accepted. The numbers stand (the assessor reproduced the whole output); the
wording of the host's reading above is corrected as follows, and the reading is not rewritten.

| Assessor's point | Host disposition |
|---|---|
| "Ablated" removes only the selected cell's own direct matches under a frozen prior and frozen source selection; 7,674 cells with no current matches still carry earlier results of that pairing through the pre-disturbance prior | Accepted. The comparison is a direct-evidence ablation, not a pairing-free estimator. |
| Pooled-row is a selected record mixing windows (504 of 519 rows), not a deck's unrestricted overall record | Accepted; "overall record" in this record's ablation and earlier evaluation means this selected pooled record. |
| Not every match is scored in both directions (development 568 both, 63 one, 62 neither; confirmation 1,096, 135, 94) | Accepted; the host's premise was wrong. Served minus reconciled is still non-negative by construction, and exactly zero on one-sided cases. |
| About half of two-row's advantage over pooled-row comes from reciprocity alone; the remainder is not distinguishable from zero | Accepted. The host's reading that two-row stands out is weakened: reciprocity, not the log-odds form, is the supported part. |
| A strength-only model cannot express a deck being better placed against a particular field; it orders decks by pooled strength | Accepted; recorded as a cost of that alternative under METH-009. |
| Current rules classify the later matches (all six frozen rules hashes differ) | Accepted; the same disclosed limit as the earlier expanded evaluation. |
| Confirmation is concentrated: three events carry 58.8% of the weight | Accepted as a limit on the confirmation intervals. |
| Eligibility already requires direct support and presence; the comparison adds no further minimum | Accepted. |

Statuses after this assessment: MR-DRTE/METH-009 supported in part, unresolved, not major on its
own (unchanged); MR-DRTE/METH-013 supported, major (unchanged). The assessor separates two
questions the host had joined: whether a pairing's two directions must agree (a coherence
requirement that can be decided without a prediction test) and which coherent estimator to use
(reconciled cells, strength only, or strength with a shrunk pairing residual), which needs a
pre-declared comparison on fresh outcomes.

The assessor proposes two further steps, neither authorised: (1) on the same frozen cells,
compare reconciled served, reconciled pooled-row, two-row and a reciprocal strength model with a
shrunk head-to-head residual, with one-sided cases, event concentration and leave-one-event-out
reported; (2) freeze a decision rule, tolerance and minimum follow-up before scoring untouched
later origins. Both are put to the operator.

Design item filed under decision 2: `.work/active/features/feature-deck-rankings-reciprocal-pairings.md`.

### Host measurements for tranche 3 (2026-12-22 UTC) — before assessment

Script and output: `scripts/methodology_review/tranche3_shape.py`, `tranche3_shape.json`.
Read-only on the 2026-12-20 snapshot through the production projection (the served cells, 85
eligible decks, 3,570 unordered eligible pairings, 7,140 directed cells among eligible decks).

- Source of each served cell among eligible decks: 3,489 current-direct (median 3 matches),
  769 localized-clean-direct (median 7), 2,967 era cells, all with zero current matches. The
  remaining 14,790 cells in the rows face ineligible opponents and carry the weak 50% prior.
- Of the 2,967 era cells, 1,470 serve a "pre-disturbance value" exactly (served mean equals the
  prior mean): the pairing's own pre-boundary record shrunk toward pre-boundary marginals
  (`analytics/matchup.py`, `_cross_era_prior`). They span 31 distinct boundary dates from
  2024-05-13 to 2026-11-09; 625 have a boundary after the current regime start (2026-08-10).
  The other 1,497 era cells serve a marginal.
- Pre-disturbance cells carry a median 7.5% of a deck's non-mirror field weight (all era cells
  10.8%) and are the deciding floor cell for 24 of 85 decks (era cells 25 of 85).
- The two directions of a pairing always come from the same source kind and the same prior
  type; 7 of 3,570 pairings differ in window start. The reciprocity defect of METH-013 is
  therefore not produced by different windows per direction.
- Unlabelled lists at the six benchmark origins (from `second_pass/expanded_eval2.json`): 420
  later matches were excluded as "unclassified" (a side with no unit label) against 2,018 scored
  and 92 mirrors: about 17% of decisive later matches.

### Draft findings, tranche 3 (D5, D6), 2026-12-22 UTC — pre-assessment

Research: `.research/analysis/campaigns/metagame-advice-comparison-t3/parent.md` (after
correction 2; its adversarial gate was still open when these drafts were written).

**MR-DRTE/METH-014 (D5), draft. Unit labels are treated as exact, and the effect of label error
or of the choice of grouping on the calls has not been measured.**
- Observation: every estimate downstream takes a list's label as true. About 17% of decisive
  later matches at the benchmark origins fall outside the labelled units and are not scored.
  The outside research finds no measurement of label error on pairing estimates or choices in
  any game; in other fields the size ranges from no significant difference to a reversed sign,
  depending on class separation, on whether errors relate to results, and on label error
  relative to sampling error (synthesis finding 2). No source compares an expert grouping with
  a results-based one on a later period (finding 4).
- Affected outcome: both calls, if labels near the leaders are unstable or unlabelled lists
  differ systematically.
- Strongest counterargument: at a few matches per pairing, sampling error probably dominates
  label error (the synthesis marks this as inferred, untested); in several outside analyses
  correction changed little; the project's rules are expert-written and gated.
- Draft status: an evidence gap, not a shown defect. Not major on its own.
- Choices: retain with a stated limit; or one read-only sensitivity analysis (compare the
  project's label with the source-supplied archetype name where one exists, as a second label;
  build the confusion table; redraw labels from it and recompute both calls; report how often
  the calls change, and how unlabelled lists perform); or defer.

**MR-DRTE/METH-015 (D6), draft. Where a pairing has no matches since its boundary, the page
serves its pre-boundary value at face value, and no check shows those values still hold.**
- Observation: 1,470 of 7,140 directed cells among eligible decks serve a pre-disturbance value
  with zero current matches, across 31 boundary dates; they decide the floor for 24 of 85 decks.
  The cut is hard for which matches count as current, but the pre-boundary estimate is what is
  published where nothing newer exists. The outside research finds no comparison of a hard cut
  with soft or time-varying history on game data (finding 7); borrowing with a fixed strength is
  the documented failure when old and new evidence differ, in one clinical-trial simulation
  (finding 8); declared changes in other games reach elements they do not name (finding 5).
- Affected outcome: the floor call most directly (METH-001), and performance through 7.5% of
  median field weight.
- Strongest counterargument: a pre-boundary value may be the best available estimate for an
  unplayed pairing, and better than 50%; the alternative families have no evidence on tournament
  data; the earlier ablation could not separate these cells.
- Draft status: supported in part as an untested assumption. Not major on its own; it adds to
  METH-001.
- Choices: retain with a stated limit; or one read-only analysis at the six frozen origins
  scoring later matches that fall on pre-disturbance cells under the served value, the deck's
  pooled record and 50%, with a placebo that moves each boundary; or defer.

**MR-DRTE/METH-016 (D6), draft. The reliability of per-deck boundary detection at these counts
is not established by outside evidence.**
- Observation: boundaries are detected per entity from presence, composition and share series
  with permutation p-values and a certification step (`analytics/eras/`). Outside, measured
  detection reliability exists only for single binary streams (56 to 239 observations to flag
  a 0.1 shift), for global models at 400 or more comparisons per segment, and on annotated
  series where no detector was significantly better than reporting no change at default settings
  (finding 6). The host has not checked what false-alarm and power evidence the project already
  holds for its own detectors.
- Draft status: provisional; depends on what the project's own certification evidence shows.
- Choices: retain if existing certification evidence covers false alarms and power at these
  counts; otherwise a read-only reliability check (permuted series for false alarms, injected
  shifts for power); or defer.

Draft coverage, D5 and D6 (to be confirmed by the assessor). D5: compared U2, U3 as primary
definition, U4, U6, U7, U8, U10, U11, U12 against U1; U5 and U9 examined without a new source.
D6: compared H1 and H3 variants, H4, H5, H8, H9, H11 against H2; H6 and H7 examined with no
tournament evidence. Categories the specialists report as possibly absent from the map are
listed in the synthesis and not yet checked against the whole map.

### Assessment of the tranche 3 drafts (Codex `gpt-6.3-astra`, peeragent job `20261222T152359Z-8f172bad`, 2026-12-22 UTC)

Verbatim; also saved as `scripts/methodology_review/codex_assessment_6_tranche3_drafts.md`. Line
numbers refer to this record as assessed. Not a root assessment round.

#### Independent assessment — tranche 3, D5 and D6

Baseline `2ba217a153946dea6ae4747a24b88635b27e4c88`, December 22, 2026. I reproduced the measurement script in memory, checked the published snapshot, reconstructed the six evaluation periods and inspected the research and detector evidence.

**The most consequential finding is that excluded ban-exposure evidence can re-enter through pre-disturbance priors. Removing it changes the published floor leader.** The host missed this pathway.

#### 1. Measurement accuracy

The script uses the correct production projection, including positive-match interval overrides. Its JSON reproduced exactly after serialization. The host's interpretation contains several errors.

##### Served population

| Measure | Host | Reproduced among eligible opponents |
|---|---:|---:|
| Directed non-mirror cells | 7,140 | 7,140 |
| Current-direct | 3,489 | 3,420 |
| Localized-clean-direct | 769 | 764 |
| Era | 2,967 | 2,956 |
| Pre-disturbance | 1,470 | 1,468 |
| Pre-disturbance boundary after August 10 | 625 | 624 |

The host counted all opponents of eligible subjects in the source totals. The extra 85 cells face `Unknown`, which is excluded as a candidate but retained as an opponent. The other 14,790 cells use the missing-cell prior. The complete served population comprises 22,015 directed non-mirror cells.

The source medians of three and seven matches, 7.53% median pre-disturbance field weight, 10.78% era weight, 24 pre-disturbance floors and 25 era floors reproduce.

Evidence in `scripts/methodology_review/tranche3_shape.py:12–32,49–68`, `workflows/deck_ranking_evaluation.py:184–240`, `scripts/refresh_best_call_ranking.py:1942–1976,2007–2020` and the reproduced `deck-rankings-D.json`.

##### What a pre-disturbance value means

All 1,470 served pre-disturbance cells have zero direct matches. Their posterior mean equals their prior mean to numerical precision. The prior has strength 15. Literal floating-point equality holds for 1,377.

However, **460 have no pre-boundary head-to-head match either**. Those serve the subject's historical shrunk marginal. The remaining 1,010 have historical pairing observations. All 24 deciding pre-disturbance floors have earlier pairing observations.

The underlying scan covers all available history before the boundary. It does not isolate the immediately preceding stable era.

Evidence in `analytics/matchup.py:85–105,294–298,992–1016,1040–1051` and `advisory/deck_ranking.py:348–355`. My independent reconstruction of all 1,470 means had maximum absolute error `1.11e-16`.

##### Boundaries and direction

The 31 dates are effective pairing cutoffs contributed by detected entity horizons. They span May 13, 2024 through November 9, 2026. I identified 51 contributing entities. Their winning boundaries had 33 unattributed, 15 ban and three release attributions. Attribution follows detection. These are neither 31 declared events nor independently detected pairing changes.

The seven apparent direction differences are a measurement bug. `tranche3_shape.py:20–22` stringifies the entire directional `pair_window` when `since` is null. Reversing subject and opponent changes that string. All seven are full-history cases. Published interval strings agreed across every reciprocal pair, as did counts and complementary wins.

Evidence in `analytics/eras/run.py:337–355`, `eras/consume.py:320–348,495–514`, `matchup.py:977–990,1030–1046`. METH-013 survives, with no observed directional-window explanation.

##### The approximately 17% figure

I reconstructed 2,519 decisive matches.

| Disposition | Matches |
|---|---:|
| Classified non-mirrors | 2,018 |
| Unclassified | 420 |
| Decisive mirrors | 77 |
| Card metadata quarantine | 4 |

The fraction is 16.67%. The interpretation is wrong. All 420 involved missing round-to-deck matches, including 328 with one missing side and 92 with both missing. All were paper results. The snapshot contains zero null deck archetypes.

`Unknown` is a classifier output and survives classification. It appears in 62 otherwise valid later non-mirrors. The current-regime count of 124/10,164 is also `Unknown`.

The reported 92 mirrors include nondecisive records. The 2,018 are valid evaluation cases, of which 1,862 received at least one scale-one prediction.

Evidence in `workflows/ranking_benchmark.py:823–881`, `workflows/deck_ranking_evaluation.py:486–515,572–585`, `archetype/matcher.py:127–131,144–177` and review record lines 1874–1877.

#### 2. Finding assessments

| Finding | Status | Severity | Disposition |
|---|---|---|---|
| METH-014 | Supported in part | Non-major | Correct the population and narrow the evidence gap |
| METH-015 | Supported in part | Non-major as drafted | Retain with corrected description |
| METH-016 | Supported in part | Non-major | Replace provisional wording with the specific calibration gap |
| Proposed METH-017 | Supported | **Major** | Assess admission of excluded exposure evidence through priors |

##### METH-014 — Label error and grouping

Hard classification is real. The claim that grouping effects have gone entirely unmeasured is too broad. Existing decision-unit diagnostics measure parent versus camp floors, composition and pilot overlap. The published snapshot has 27 usable comparisons. Eldrazi's pooling uplift is 2.98 percentage points and its parent-minus-weighted-camp floor gap is 9.14 points. The September benchmark's `decision-units.json` had 16 comparisons among 29 parents.

These are descriptive differences. They do not establish which grouping makes better forward decisions. See `docs/analysis/best-call-ranking.md:133–143` and `archetype/labeler.py:74–103`.

**Strongest counterargument.** Sparse pairing evidence, existing expert rules and descriptive camp checks can make additional classification complexity unjustified.

**Proposed analysis.** The suggested independent source label is unavailable. I inspected all 3,272 cached ledger payloads containing 81,999 deck records. Their deck fields contain no archetype name. Matching the September and December databases by tournament, player and exact card-list fingerprint gave 68,929 common labelled lists and zero label differences. These are repeated project labels, unsuitable as independent truth. See also `ingestion/store.py:65–73,667` and `docs/briefs/ingestion-archetype-contracts/parent.md:48–57`.

The cheapest useful test is to reuse the existing camp diagnostics, perturb plausible splits and merges, and recompute both calls. Separately measure sensitivity to fallback labels, conflicts and `Unknown`. A confusion-based correction requires independent adjudication or explicit hypothetical error scenarios. Move unmatched-round selection to METH-008/011.

##### METH-015 — Historical borrowing

The zero-current-match observation stands with the corrections above. The cross-era rule is conditional on an era-sourced boundary and `n < 100`. Positive direct interval overrides supersede the scalar estimate. The current method already admits selected clean historical observations directly.

**Strongest counterargument.** Historical pairing information may outperform an unconditional marginal or 50% when current support is absent. Its age alone establishes no error.

**Proposed analysis.** Feasible but weakly discriminating. I joined the six frozen scale-one grids to reconstructed later outcomes. Only **162 physical matches** touched a pre-disturbance prediction, 133 in both directions and 29 in one. The origin counts were 25, 18, 6, 91, 22 and zero. One event supplied 40 of the 91.

Start with those existing predictions, report event-cluster uncertainty, and separate historical head-to-head support from marginal-only borrowing. The previously proposed pooled record mixes windows in 504/519 rows (record:1873). A boundary placebo requires rebuilding evidence selection and priors. It is a more expensive second step. Freeze a meaningful difference before interpreting the comparison.

##### METH-016 — Detector reliability

The implementation combines Fisher exact presence tests, selection-corrected permutation tests for composition and share, minimum-p merging, fleet-wide BH correction and a 30-deck floor. Win rate corroborates an existing candidate. The BOCPD alarm is separate.

Evidence in `analytics/eras/detect.py:183–211,302,324–373,404–452,481–487`, `ensemble.py:112–120,143–193` and `run.py:48–63,337–362`.

Existing evidence includes:

- Zero accepted boundaries on 100 deterministic stationary entities, synthetic null candidates and a seeded 40-entity stochastic fleet with 30 buckets and at least 12 decks per bucket (`tests/analytics/eras/test_ensemble.py:70–100,327–385`).
- Three real Flow State adoption fixtures detected within one bucket, a rejected secondary Dimir change and a recorded but initially unaccepted Tron cliff (`test_ensemble.py:103–158`).
- Composition-shift and parameter sensitivity tests (`test_detect.py:87–105,219 onward`).
- Separate recurrent-equivalence controls, a candidate calibration profile and explicit rejection of candidate authority (`src/legacy_engine/data/eras/certification-v1.json:1–22`, `certification-controls-v1.json:1–12`, `eras/consume.py:632–646`).

The snapshot contains 170 detector entities. Among the 51 contributing historical cutoffs, 33 use four-week buckets, six use two-week buckets and 12 use weekly buckets. Median complete-bucket deck counts range from zero to 23.5, with median nine. Thirty-three entities fall below the stochastic fixture's 12-deck minimum. Post-boundary deck counts range from 33 to 1,266.

**Strongest counterargument.** Existing controls provide meaningful regression evidence, and conservative rejection may be appropriate. They do not estimate operating false-alarm rates, power or delay over this observed density distribution. The served snapshot has no recurrent certificate run.

**Proposed analysis.** Retain the reliability experiment, using observed bucket sizes, event dependence, shared field denominators, card selection and the complete detector-to-BH pipeline. Inject presence, composition and share changes separately and jointly. Permuting match outcomes alone tests the wrong signals. Compare against no detection and declared-only cuts. Begin with sparse and leader-relevant entities.

#### 3. External evidence

The current synthesis includes correction 3, subsequently approved by its third adversarial and isolated evaluation passes (`parent.md:291–295`).

- **014:** Supported when restricted to the reviewed sources. The simulation and sign-reversal evidence concerns other estimands and domains. No game-specific effect size follows. Random label draws can themselves worsen bias (`parent.md:60–74,99,213`).
- **015:** Overstates the clinical analogy. A fixed 0.5 power-prior discount produced elevated type I error under heterogeneity. That differs from this project's fixed 15-pseudomatch prior with zero current observations. Spillover evidence is observational (`mac3-drift-vanrosmalen-historical-data.md:19–22`, `mac3-bound-he-patch-hte.md:19–22`).
- **016:** The quoted delays and global simulation sizes are supported. The exclusivity claim omits independent multi-series experiments in which local exact tests outperformed global tests under sparse changes. The no-change benchmark qualification applies to default settings (`parent.md:117–122`, `mac3-bound-de-exact-cpd.md:18–22`, `mac3-bound-vdburg-cpd.md:20–24`).

None of these external results establishes failure of this particular ranking system.

#### 4. Missed findings and consolidation

##### Proposed METH-017 — Exposure exclusions do not consistently govern borrowed history

The localized-ban policy excludes affected exposure periods from selected direct evidence. The scalar cross-era prior scans unrestricted pre-boundary history.

I reconstructed the policy's exposure gaps with `analytics/affectedness.py:88–154` and compared them with every served pre-disturbance cell.

| Historical pairing evidence | Directed cells |
|---|---:|
| Entirely inside excluded gaps | 497 |
| Partly inside excluded gaps | 182 |
| Entirely outside excluded gaps | 331 |
| No earlier pairing matches | 460 |

Of 24 deciding pre-disturbance floors, 20 use some excluded pairing history and 12 use exclusively such history.

Holding eligibility, field and other estimates fixed, removing gap observations from historical pairing tallies changes 19 worst opponents and the floor leader from **4c (no Red) Midrange at 47.53% to Esper Delver at 50.00%**. Filtering historical marginals too changes 23 worst opponents and retains that alternative leader. Necro Storm remains the performance leader. The sensitivity also survives reciprocal reconciliation.

This establishes a material decision dependency. It does not establish that removing all historical borrowing improves future performance. The strongest counterargument is that a deliberately discounted prior can admit information unsuitable for direct evidence. The existing interval contract permits disjoint pre-disturbance priors, while the localized-exposure contract specifically restricts selected history (`.work/active/features/epic-recurrent-stable-era-evidence-interval-consumption.md:110–114`, `feature-ban-localized-evidence-recovery.md:85–101`). Adjudicate whether that distinction is intentional and sufficiently disclosed.

Other corrections:

- D5 should distinguish label uncertainty, unit definition and missing deck coverage. `Unknown` itself determines Ad Nauseam Tendrils' 35.19% floor from five matches concentrated in one event.
- D6 includes mechanism-scoped clean-history recovery already. The host mapping understates it (`eras/consume.py:759–790`).
- Keep METH-015's historical-validity question separate from METH-001's decision-rule defect, but consolidate prior-strength questions with METH-012.
- Withdraw the directional-window explanation under METH-013. Preserve the existing major coherence finding.
- Test grouping and boundary choices jointly where feasible. Changing membership also changes detector inputs and historical admissibility (`parent.md:145–149`).

#### 5. Domain-map coverage

| Decision | Substantively compared | Baseline, analogy or limited examination | Remaining gaps |
|---|---|---|---|
| D5 | U2, U3, U4, U7, U8 | U1 baseline, U5 map only, U6 documented, U9 conceptual, U10 dense-game analogy, U11 disputed lineage, U12 decision-relative analogy | Independent local labels, forward expert-versus-regrouped comparison, embedding and concept-first alternatives at decision level |
| D6 | H1/H3 variants, H2 windows, H4 evolving strength, H5 borrowing | H6 mechanism analogy and existing local implementation, H7 theory, H8 recurring-stream analogy, H9 forecasting, H11 meta-analysis | Direct hard-cut versus evolving-strength comparison, local detector calibration, scoped-transfer validation, historical-prior admissibility |

References include record lines 139–156, synthesis lines 155–172, 203–246 and 270–282, `specialists/unit-membership.md:92–102` and `specialists/borrowing-and-drift.md:86–94`.

No active U/H family was explicitly excluded by the operator. H10 is retired. Proprietary telemetry, agent play and own testing remain outside the public-results constraint. The specialist-reported categories still require whole-map reconciliation.

#### Changes and verification

- **Repository changes:** None. No commits. Two incidental diagnostic logs from the incompatible PATH `peeragent` executable were relocated to the external job directory. Subsequent inbox checks used the installed compatible executable.
- **Verification:** Read-only snapshot reproduction, published-artifact comparison, cached-source inspection, six-origin reconstruction, detector evidence inspection and in-memory sensitivity analyses completed. No external requests.
- **Operational status:** Local refresh projection is stale since October 9, with legality unavailable and nine release candidates pending. No refresh attempted.
- **Outstanding:** Independent label truth and detector operating characteristics remain unavailable. The historical-prior admission decision warrants operator adjudication before a clean assessment.

### Host adjudication of the tranche 3 assessment (2026-12-22 UTC)

All corrections accepted. The drafts above are left as written; these statements replace them.

| Assessor's point | Host disposition |
|---|---|
| Source totals counted 85 cells facing `Unknown`; among eligible opponents: 3,420 current-direct, 764 localized, 2,956 era, 1,468 pre-disturbance | Accepted; the host's totals included one non-candidate opponent. |
| 460 of the pre-disturbance cells have no earlier pairing matches and serve a historical marginal; the pre-boundary scan covers all earlier history, not the preceding stable era | Accepted. |
| The 31 dates are pairing cutoffs contributed by 51 detected entity horizons (33 unattributed, 15 ban, 3 release), not declared events | Accepted. |
| "7 of 3,570 pairings differ in window start" is a bug in the host script; the two directions always agree | Accepted. METH-013 has no directional-window explanation. `tranche3_shape.py` is kept as run. |
| The "about 17% unclassified" matches are paper results with a missing round-to-deck link, not lists without a unit label; `Unknown` is a classifier output | Accepted. The host misread the exclusion; it belongs with METH-008 and METH-011 (who is observed), not with labelling. Withdrawn from METH-014. |
| No independent second label exists in the data (cached source payloads carry no archetype name) | Accepted; the analysis proposed in METH-014 is replaced by the assessor's design. |
| Grouping effects are partly measured already (decision-unit diagnostics; 27 comparisons on the page) | Accepted; missed by the host. |
| Only 162 later matches touch a pre-disturbance prediction at the six origins | Accepted; the analysis proposed in METH-015 would be weakly discriminating. |
| The clinical fixed-discount result is not the same thing as a fixed 15-pseudo-match prior with zero current matches | Accepted; the analogy is withdrawn from METH-015. |
| Existing detector evidence: stationary-fleet and synthetic null tests, three real adoption fixtures, sensitivity tests; no operating false-alarm, power or delay figures at the observed densities; 33 of 51 contributing entities fall below the stochastic fixture's 12-deck minimum | Accepted; METH-016 restated as that calibration gap. |
| The method already has mechanism-scoped clean-history recovery (`eras/consume.py`) | Accepted; the project mapping understates it (map row H6). |
| New finding: excluded ban-exposure history re-enters through pre-disturbance priors | Accepted; host reproduction below. Filed as METH-017. |

Host reproduction for METH-017 (`scripts/methodology_review/tranche3_gaps.py`, `tranche3_gaps.json`;
counts only, with a simpler join of rounds to decks than the pipeline's): of 1,470 served
pre-disturbance cells, 499 rest on pairing history entirely inside localized-ban exposure gaps,
190 partly, 341 entirely outside, 440 have no earlier pairing rows (assessor: 497, 182, 331,
460). Of the 24 floor-deciding pre-disturbance cells, 12 rest entirely on excluded history, 8
partly, 4 on none: the assessor's figures exactly. The host has not reproduced the assessor's
re-estimation (removing gap matches changes 19 worst opponents and moves the floor leader from
4c (no Red) Midrange at 47.53% to Esper Delver at 50.00%; the performance leader is unchanged).

Finding statuses after assessment:

| Finding | Status | Severity | Statement after assessment |
|---|---|---|---|
| MR-DRTE/METH-014 | supported in part | not major | Labels are hard and the forward effect of label or grouping choices on the calls is unmeasured; descriptive parent-against-camp diagnostics exist. No independent second label is available. `Unknown` as an opponent decides one deck's floor. |
| MR-DRTE/METH-015 | supported in part | not major | 1,468 served cells with no current matches publish a pre-boundary value (460 of them a historical marginal). Whether those values still hold is untested, and only 162 later matches exist to test it. |
| MR-DRTE/METH-016 | supported in part | not major | Detector tests show no false boundaries on synthetic stationary fleets and catch three real adoptions; false-alarm rate, power and delay at the observed densities are not estimated, and most contributing entities are sparser than the test fixture. |
| MR-DRTE/METH-017 (new, from the assessor; counts reproduced) | supported | major | History that the localized-ban policy excludes from direct evidence still reaches the page through pre-disturbance priors. 20 of 24 floor-deciding pre-disturbance cells use some excluded history, 12 only excluded history; removing it changes the floor leader (assessor's re-estimation). Whether the two existing contracts intend this is for the operator. Not evidence that removing it picks better decks. |
| MR-DRTE/METH-013 | unchanged | major | No directional-window explanation. |

Coverage reported by the assessor. D5: compared U2, U3, U4, U7, U8; baseline, analogy or
limited: U1, U5, U6, U9, U10, U11, U12. D6: compared H1 and H3 variants, H2, H4, H5; analogy or
limited: H6 (also partly implemented), H7, H8, H9, H11. None excluded by the operator.
Categories the specialists report as possibly absent from the map still need reconciling with
the whole map.

### Operator decisions, tranche 3 packet (2026-12-22 UTC)

Reply, verbatim: "i approve". It answered a packet that ended "Do you approve recommendations 1
to 4 as stated, or which would you change?" The recommendations, and so what the reply
authorises and nothing more:

| # | Finding | Decision | Authorises |
|---|---|---|---|
| 1 | MR-DRTE/METH-017 | Accept, design only | Filing one design item that first settles whether the two existing contracts intend excluded exposure history to reach the page through priors, then designs either the exclusion or the disclosure, coordinated with the floor relabelling item. No implementation. |
| 2 | MR-DRTE/METH-014 | More evidence | One read-only analysis on a snapshot copy: perturb plausible deck splits and merges, vary how `Unknown` and fallback labels are treated, and report how often either call changes. |
| 3 | MR-DRTE/METH-015 | Accept as a stated limit | Adding to `feature-deck-rankings-call-honesty` the limit that pre-boundary values are published where no newer matches exist. No analysis. |
| 4 | MR-DRTE/METH-016 | Accept as a stated limit; study deferred | Adding the stated limit that boundary detection is not calibrated at the densities in use. The calibration study is deferred; revisit trigger: the METH-017 design settling how boundaries feed the page. |

No change to the method or the page is authorised.

### Label and grouping sensitivity, results (host, 2026-12-22 UTC) — before assessment

Authorised by decision 2 of the tranche 3 packet (METH-014). Scripts and outputs:
`scripts/methodology_review/tranche3_label_kinds.py`, `tranche3_label_kinds.json`,
`tranche3_labels.py`, `tranche3_labels.json`. The snapshot database was opened read-only; each
scenario relabelled or removed lists in a throwaway copy, re-ran the served pipeline end to end
(boundaries, field, pairings, projection; cutoff 2026-11-30, same seed) and read both calls. The
copies were deleted. This is sensitivity only: no scenario is scored against later results, so
nothing here says which labelling picks better decks.

How labels are reached. Re-running the classifier reproduces all 81,024 stored labels. Of the
10,164 lists since 2026-08-10: 6,903 by a deck rule, 1,163 by a rule variant, 1,883 (18.5%) by
a fallback pile (most similar generic pile, named with the list's colours), 91 conflicts, 124
`Unknown`. The database does not store which route produced a label.

Baseline (repeat run identical): performance leader Necro Storm 0.5750 (26 current lists, all
rule-labelled); floor leader 4c (no Red) Midrange 0.4753 (3 current lists; 61 of its 69 lists
in the whole record are fallback-pile labels). `Unknown` carries a median 1.4% of field weight
and decides one floor (Ad Nauseam Tendrils).

| Scenario class | Scenarios | Performance leader changed | Floor leader changed |
|---|---|---|---|
| `Unknown` lists removed | 1 | 0 | 0 |
| Conflicts removed, or resolved to the first or second named deck | 3 | 0 | 1 |
| Fallback-pile lists relabelled `Unknown`, removed, or pooled per pile without colour | 3 | 1 | 3 |
| One deck split into its camps (12 decks with two or more camps of 20+ current lists) | 12 | 0 | 1 |
| All 12 split at once | 1 | 0 | 1 |
| One family merged (9 same-base-name colour families; the curated White creature family) | 10 | 1 | 2 |
| All 9 base-name families merged at once | 1 | 1 | 1 |
| Random error, 2%, 5%, 10% of all lists to `Unknown`, 3 seeds each | 9 | 2 | 1 |
| Random error, 2%, 5%, 10% of family lists to a same-base sibling, 3 seeds each | 9 | 3 | 0 |
| All | 49 | 8 | 10 |

Details:

- The floor leader changes in all three fallback scenarios, to Dimir Reanimator 0.4618 (the
  baseline runner-up). Two of the ten floor changes relabel the floor leader itself (the
  Midrange merge and the all-families merge), so the change is by construction there.
- The performance leader changes to Creative combo or Cradle Control, the baseline second and
  third (0.5608, 0.5598). It changes in one of three seeds at 2% random error to `Unknown`,
  and in two of three seeds at 10% sibling error. Necro Storm stays first under every single
  split and every base-name merge; it loses first place when the curated White creature
  family is merged.
- Order among decks common to baseline and scenario is stable for performance (Spearman 0.90
  to 1.00; 0.93 or higher outside 10% sibling error) and less so for the floor (0.82 to 1.00).
  The named worst opponent changes for 0 to 15 decks under single changes, 42 under the
  all-split scenario and 21 to 37 at 10% random error.

Limits. The scenarios are the host's choice of plausible alternatives, not a sample of real
label error; no real error rate is known because no independent label exists. Random error is
applied uniformly, which real misclassification is not. Split and merged units get new names,
so any curated input keyed by deck name no longer applies to them. Camps use the stored
`variant` column. One cutoff and one seed.

Host reading, for the assessor to check. (1) The performance call is stable to single regroupings
but its lead is narrow enough that small random label error can reorder the top three; this
repeats METH-002 from another direction. (2) The floor call names a unit whose label is mostly
a fallback pile and which has 3 current lists; every alternative treatment of fallback labels
replaces it. This was not known when METH-014 was assessed as not major. Whether it changes
METH-014's severity, or belongs under METH-001 and METH-002 (floor labelling and minimum
evidence), is put to the round assessment.

### Round 1 assessment (Codex `gpt-6.3-astra`, peeragent job `20261222T183130Z-67c35e2f`, 2026-12-22 UTC)

Verbatim report: `scripts/methodology_review/codex_assessment_7_round1.md` (stored there in full
rather than copied here). Exit outcome: Awaiting decision.

### Host adjudication of the round 1 assessment (2026-12-22 UTC)

All corrections accepted. Earlier sections are left as written; these statements replace them.

| Assessor's point | Host disposition |
|---|---|
| New METH-018: the same event published under two URLs is counted as two events by the evaluator's match de-duplication and by its event resampling. Removing the second copy of event 12852808 from the sealed confirmation (14 to 13 events, weight 92 to 85) reverses the sign of the scale 2 minus scale 1 comparison (+0.000788 to -0.001191, interval [-0.007299, +0.005853]); the runbook and page cite that confirmation direction as a reason for keeping scale 1. | Accepted as supported, major. Host reproduced the duplicate counts on the snapshot: both copies of 12852808 present; 14 groups of identical publications since 2026-08-10 with 15 extra publications, 480 list rows and 105 round rows (the assessor's figures exactly). The host has not rerun the corrected sealed scores. The ingestion defect is already parked (`bug-mtgo-event-url-alias-duplicates`); the finding is its effect on validation and support counts. |
| Two of the floor leader's three current lists are the same player's result in event 12854074 published twice. | Reproduced. |
| The label analysis did not re-run boundary detection: copies keep the stored `entity_eras` table; merged and pile units have no stored boundaries and fall back to ban-only handling. | Accepted. The host's description ("re-ran the served pipeline end to end (boundaries, ...)") was wrong. The scenarios test the served projection under altered labels with stored boundaries. |
| In five of the ten floor changes the baseline floor leader stops being a candidate (all three fallback treatments and both merges that include it); in the other five it stays a candidate and is overtaken. All eight performance changes happen with Necro Storm still a candidate. | Accepted; confirmed from `tranche3_labels.json`. The host's statement that fallback treatments "replace it with the runner-up" should read: they remove it from candidacy, and the runner-up becomes leader. |
| The floor leader exists as a candidate only because of fallback labelling: 180 of its 220 full-history match sides come from fallback lists, the inclusion threshold is 176.11, both its matches against its deciding opponent are fallback lists. Raises METH-014 to major for the identity and auditability of the recommended unit. | Accepted: METH-014 supported in part, major. Not evidence that those lists are misclassified or that another grouping wins more. |
| Secondary diagnostics: rank helper lacks the publisher's tie-break; common-label correlations exclude vanished units; per-deck grids were not kept. | Accepted as limits. |
| The frozen-cell comparison scored a two-row log-odds prediction beyond the four predictions the operator authorised on 2026-12-21. | Accepted. The host exceeded the authorisation by one extra prediction on the same frozen data; reported to the operator. `feature-deck-rankings-reciprocal-pairings` now labels that result exploratory. |
| METH-017 interaction: with reciprocal reconciliation, the floor-leader change survives when exposed pairing rows are excluded, but not when exposed rows are also excluded from historical marginals (leader returns to 4c (no Red) Midrange). | Accepted; not reproduced by the host. Carried into the three design items. |
| Design-item wording: call-honesty row for METH-005/008 should name the pooled selected-window record and account for 018; its simplification note has no authorisation; reciprocal item conflates pooled-row windows with pair windows; excluded-history item overstates survival under reconciliation. | Accepted; the three items are corrected (work-side edits within the existing decisions). |
| Coverage: label-error correction of downstream quantities (audit samples, prediction-powered correction) is a genuine gap in the map next to U2/U8; other tranche 3 candidates are variants of existing families. Player identity resolution is an uncovered prerequisite. | Recorded as coverage limits for the operator; no map refresh started. |
| Player-effect count: 780 handles and 6,533 sides when conflicts are also excluded. | Accepted; conclusion unchanged. |

Finding statuses after round 1:

| Finding | Status | Severity | Disposition |
|---|---|---|---|
| METH-001, 002, 005, 008 | supported (002, 005 in part) | major | design item filed, remedy not delivered |
| METH-006 | supported | major | accepted as a stated limit |
| METH-013 | supported | major | design item filed, remedy not delivered |
| METH-017 | supported | major | design item filed; contract intent to be decided in design |
| METH-014 | supported in part | major (raised) | **awaiting decision** |
| METH-018 | supported | major (new) | **awaiting decision** |
| METH-003, 004, 007, 009, 010, 011, 012, 015, 016 | as before | not major | decided, retained or deferred as recorded |

Effort against the charter estimate (assessor's table): 3 comparison engagements (expected 1 to
3), 14 comparison specialist dispatches (about 6 to 12), 2 completeness challenges (1), 6
pre-round assessments (1), 1 round (1 to 2).

### Operator decisions, round 1 (2026-12-22 UTC)

Reply, verbatim: "i approve, let's keep going". It answered a packet that ended "Do you approve
filing design items for METH-018 and METH-014 as recommended, or would you change either?" What
the reply authorises and nothing more:

| # | Finding | Decision | Authorises |
|---|---|---|---|
| 1 | MR-DRTE/METH-018 | Accept, design only | Filing one design item: the evaluation counts each verified event once and a corrected retrospective result is disclosed beside the untouched sealed result. No implementation. |
| 2 | MR-DRTE/METH-014 | Accept, design only | Filing one design item for disclosing when a recommended deck depends on fallback labels and how much distinct evidence it has, coordinated with the minimum-evidence condition. No implementation. |

No change to the method, the page or the sealed artifacts is authorised.

Review status after these decisions: **Awaiting change or evidence**. Eight major findings have
an accepted direction and a filed design item but no delivered, verified remedy (METH-001, 002,
005, 008, 013, 014, 017, 018); METH-006 is a major risk retained as a stated limit. A second
round on the unchanged baseline would add no evidence, so round 2 waits for delivered changes
or new evidence. Round count stays 1 of 5.

## Delivery

- `feature-deck-rankings-call-honesty` (feature, drafting): bundled design item for METH-001, 002, 005, 008; stated limits METH-006, 010, 011, 015, 016; METH-012 carried into its design. Authorised 2026-12-20, 2026-12-21 and 2026-12-22 for design only.
- `feature-deck-rankings-reciprocal-pairings` (feature, drafting): METH-013; authorised 2026-12-21 for design only.
- `feature-deck-rankings-excluded-history-in-priors` (feature, drafting): METH-017; authorised 2026-12-22 for design only.

- `feature-deck-rankings-evaluation-event-identity` (feature, drafting): METH-018; authorised 2026-12-22 for design only.
- `feature-deck-rankings-fallback-label-disclosure` (feature, drafting): METH-014; authorised 2026-12-22 for design only.

## Tranche 1 research status (2026-12-20 UTC)

- Engagement `.research/analysis/campaigns/metagame-advice-comparison-t1/`: six specialist briefs,
  synthesis `parent.md` (three corrections), `acquisitions.md`, verification record in its
  `dispatch.md`. Orchestrator Checkpoint B answered by the operator: "yes, please proceed".
- Gates: lint clean (378 citations, none broken); adversarial read APPROVED at round 3; isolated
  evaluation NEEDS-REVISION at rounds 1 to 4 (material items 7, 7, 2, 1), each corrected. The
  orchestrator's stop rule was met after round 3; the operator answered on 2026-12-20 UTC:
  "accept on your check. run one more isolated eval, then continue". Round 4's one material
  point (trial count wrongly listed among failures a sealed confirmation cannot reveal) is
  fixed in correction 4, which is not re-evaluated; seven minor items are recorded as known.
  `verification_status: attested` on that basis; record in the campaign's `dispatch.md`.
- Host measurements of the current method (read-only, 2026-12-20; from
  `decks/deck-rankings.html` as refreshed this session and `data/legacy.duckdb`), to be checked
  by the step-4 assessor before any finding is presented as supported:
  - Field: every published list in the window is counted, including 2,196 league 5-0 lists of
    10,164 (21.6% by count; 19.1% by 28-day recency weight)
    (`src/legacy_engine/advisory/recent_field.py::_query_observations`).
  - Performance: share-weighted mean of posterior means
    (`src/legacy_engine/advisory/deck_ranking.py` line 375); leader Necro Storm 0.575
    (0.535 to 0.613), 26 lists, 125 matches.
  - Floor: minimum of posterior means over every positive-share opponent (line 377). Leader
    4c (no Red) Midrange 0.475 with 3 lists, 65 matches, and a worst pairing with n = 0. Six of
    the top eight floor decks have a worst pairing with n = 0; 42% of 85 eligible decks have a
    worst pairing with n < 5. Rank correlation of floor with total matches -0.31, with count of
    empty cells +0.34. Of 22,015 floor cells, 80.7% have n = 0, 91.9% n < 5, 2.6% n >= 20. The
    all-opponent minimum interval is about 0.0001 to 0.022 for every eligible deck.
  - Validation record on the page: development log loss 0.6970 (scale 1) and 0.6903 (scale 2)
    over 347.5 weighted cases; confirmation 0.6855 and 0.6864 over 92; a constant 50% forecast
    scores 0.6931; no constant-forecast baseline is among the declared comparisons.
  - Data held: round records for 269 events since 2026-08-10; lists cover all players in MTGO
    events with standings, 95.6% on MTGmelee and 55.6% on Topdeck.
  - The page also carries a `practical_recommendation` (Aluren) beside the performance and
    floor calls; its presentation is unchecked.

### Check of tranche 1's "possibly new categories" against the whole map (host, 2026-12-20 UTC)

The synthesis flagged candidates from partial readings of the map. Checked against every
family in the map's jobs 2, 5 and 6, under the map's rule for "same family" (divergence at the
principle level or on a decision dimension that matters):

| Flagged item | Mapped family it falls under | New family? |
|---|---|---|
| Enumerating what exists but is unpublished | C9 bounds, C10 capture-recapture (count the missing) | no, variant |
| Bounded-confound check on tournament data | C9, V11 | no, instance on game data |
| Naive against econometric share forecasting | C4, C14 with a no-change baseline | no, baseline |
| Indirect standardisation of finishing-layer counts; opponent-mix-adjusted slices | C5 reweighting, C13 | no, variants |
| A prediction ledger | V8 predicted-versus-actual monitoring | no |
| Probability of good selection; most probable best; hybrid inference | D2, D3, D15 | no, variants |
| Crowd-avoiding return; standing-to-finish models | D9 tournament-structure objectives, D6 | no, instances |
| Multi-stage simulation with an endogenous next field; live conditional simulation | C13 with D9 | no, combination |
| Gating a change on a lower bound; decision-weighted calibration | V5, V11, V1 | no, variants |
| Conditional predictive ability; holdout budget; disclosure audits; plasmode simulation | V4, V3, V14, V16 | no, variants |
| Release detection from share turnover; patch-severity indexing | job 4 (admissible history) | not checked here: carried into the tranche 3 packet (D6) |

Result: no family absent from the map bears on D2, D3 or D4, so no map refresh or re-challenge
is triggered by tranche 1. This is the host's reading, open to the assessor.

## Tranche 2 research status (2026-12-20 UTC)

- Engagement `.research/analysis/campaigns/metagame-advice-comparison-t2/` registered
  (`dispatch.md`, `decomposition-rationale.md`); four specialists dispatched: `unit-strength`,
  `pair-structure`, `pilot-and-selection`, `cell-priors-and-intervals`.
- All four returned with matching discipline hashes. Bibliographies merged (blocks 2000-2399);
  lint per brief: 241, 223, 187, 179 citations, 0 broken, 0 thin; 64 new source records
  (`mac2-*`). Five sources were attested separately by two specialists. Checkpoint B
  (contradictions before the cross-join) presented to the operator 2026-12-21 with six
  disagreements and a proposal to carry each side by side and to leave one specialist's own
  simulation out of the evidence. Operator reply, verbatim: "yes, please proceed".
- Cross-specialist synthesis composed 2026-12-21:
  `.research/analysis/campaigns/metagame-advice-comparison-t2/parent.md` (about 7,900 words; lint
  256 citations, 0 broken, 0 thin, in `lint-parent.txt`). `acquisitions.md` consolidated (nothing
  promoted; five candidates held back because their naming is not in a source record).
  Adversarial read dispatched (fresh context, read handshake); isolated evaluation and lead
  spot-check follow it.
- Adversarial read, round 1 (`verification-checklist.md`): NEEDS-REVISION, 18 material and 26
  minor items, 78 source records opened. All applied as correction 1 (see the synthesis's
  "Revisions"). Three items needed the fetched source: the rating study's per-pairing baseline
  is shrunk toward 50% with ten pseudo-games, not unshrunk (the specialist's reading was wrong;
  the record is extended); the StarCraft sample size and the model dimension are confirmed and
  added to the record; a composition paper's statement on unseen compositions is added. Lint
  after correction: 277 citations, 0 broken, 0 thin. Round 2 (affected scope) and the isolated
  evaluation dispatched.
- Adversarial read, round 2 (`verification-checklist-round2.md`): NEEDS-REVISION on one material
  item (three variance estimators misdescribed, carried from a specialist brief) and 15 minor;
  42 of 44 round-1 items resolved. Isolated evaluation, round 1 (`campaign-evaluation.md`):
  NEEDS-REVISION; main points: decision relevance incomplete per option, the sense of "sparse"
  not located for a strategy table, headline smoothing (StarCraft II is contested, not an
  exception), finding 4 over-attributed to one-strength sources, bounds merged with identified
  sets. All applied as correction 2 (lint 302 citations, 0 broken, 0 thin). History windowing,
  drift and label error were answered by scoping them to tranche 3 in the synthesis's limits.
  Round 3 of the adversarial read and round 2 of the evaluation dispatched on the affected
  scope. Per the stop rule, a third NEEDS-REVISION on the same failure goes to the operator.
- Families the isolated evaluator expected and did not find (its general knowledge, unsourced,
  not added to the research): time-varying paired-comparison models; one hierarchical model
  with a random pairing term shrunk toward the strength difference; borrowing across decks by
  card content or family; the point that pairing which depends only on observed past results is
  ignorable for likelihood-based estimates, so much of the bias under record-based pairing
  would run through pilot skill; distribution-free intervals and reliability curves; stacking
  or averaging across options; false-discovery framing for lopsided pairings; game-against-match
  level and draws; deck-label error; practice at high-volume matchup-statistics services. Held
  for the assessor: the first is map row H4 (tranche 3), the second is now in the synthesis as
  an option with no evidence found, the third is near U5 and P13's neighbours, the ignorability
  point bears on METH-011's counterargument and is unsourced.
- Isolated evaluation, round 2 (`campaign-evaluation-round2.md`): APPROVED with 8 minor items.
  Adversarial read, round 3 (`verification-checklist-round3.md`): NEEDS-REVISION on one material
  item that correction 2 introduced (finding 4 narrowed further than the source records
  support, after the evaluator asked for narrowing and the reader for restoring) and 13 minor.
  All applied as correction 3 (lint 304 citations, 0 broken, 0 thin). Stop rule reached: two
  successive revisions each introduced one new material error, so the gate is surfaced to the
  operator. Correction 3 is unverified by a fresh read; the verification record in
  `dispatch.md` says so. The gate is not closed.
- Duplicate source records compared: one figure differed between two specialists' records of the
  same paper (8.8% against 9.1%); traced to the paper's table, where both are correct for
  different columns. Stated in the synthesis's limits.
- Host feasibility measurement for joint deck-and-pilot effects (P10), read-only on the
  2026-12-20 snapshot: 81,024 lists all carry a player name; 14,848 distinct names (matched by
  lower-cased, trimmed name within and across sources); 6,254 names appear with two or more
  archetypes and account for 84% of lists and 72% of match sides; 762 names have 20 or more
  lists; 891 names appear in more than one source. Name matching across sources is not verified
  as identity (MTGO handles against paper names). Separation of player from deck looks feasible
  on counts; whether it is reliable is for the research and a later measurement.

### Categories reported as possibly new by tranche 2 specialists (host's check against the whole map)

Each specialist read only its own rows of the map. Checked here against all rows of refresh 2.
This is the host's reading, open to the assessor.

| Reported category | Nearest map row | Absent from the map as a family? |
|---|---|---|
| Combining a rating with a pair signal (forecast encompassing) | P2 (shrink toward a model-predicted value) with P3; V4 | no, combination |
| Shrinkage by graph-induced covariance | P3 (the map cites the same paper) | no, variant |
| Lack-of-fit tests for transitivity; selection of a few cycles; clustering pairs into levels | P5 | no, diagnostics and variants |
| Weighted or debiased completion under non-uniform sampling | P12 | no, variant |
| Opponent-blind rate as an evaluated baseline | P8 | no, evidence for an existing row |
| Comparison-topology design; active selection of matches | D3 | no; not available to a user of public results |
| Measurement-error-corrected skill control | P7 | no, variant |
| Within-player contrasts across rounds | C8, V14 | no, a measurement |
| Trimming bounds | C9, P6 | no, variant |
| Bias in strength estimation under results-dependent pairing | P3 with C13 | no, a failure mode of an existing row |
| Risk-estimated binomial shrinkage; precision-dependent priors; coverage per unit; estimating spread without shrunk values | P2 | no, variants |
| Ranking by posterior tail probability | D15, D12 | no, variant (decision rule, tranche 1 scope) |
| Data thinning for evaluation | V2, V9 | no, variant |
| Identity resolution (linking one player across events and sources) | none; nearest is dimension C, basis of unit identity, which concerns strategies | yes, but it is a precondition of P10 and P7, not an alternative for any mapped job |

Result: no family absent from the map bears on D1 as an alternative. Identity resolution is
recorded as a coverage limit: it decides whether P10 or P7 is feasible and is carried into the
D1 findings as a precondition, with the host's own count (891 names in more than one source,
identity unverified). No map refresh or re-challenge is triggered on this reading.

Map wording to correct at the next refresh: row P6 describes partial identification as applying
"when pairing is not random". The paper read at full text in tranche 2 allows the comparison
graph to depend on latent merit and excludes dependence on realised outcomes, so elimination
brackets are outside it without an added selection model. The map is not edited here; the
corrected scope is stated in the tranche 2 synthesis.

## Next step

Awaiting change or evidence (2026-12-22 UTC). Five design items await feature design:
`feature-deck-rankings-call-honesty`, `-reciprocal-pairings`, `-excluded-history-in-priors`,
`-evaluation-event-identity`, `-fallback-label-disclosure`. Round 2 of 5 runs when a remedy is
delivered or new evidence exists. Open housekeeping: map coverage gap (label-error correction of
downstream quantities; player identity resolution), acquisition-queue promotion for tranches 2
and 3 (operator-confirmed only), OBS-002 (scheduled refresh status stale since 2026-10-09).

### Candidate families from the isolated evaluator (unsourced; held for the challenge)

The research evaluator, reading only the map, listed families it expected and did not find. They
are its general knowledge, not sourced, and were not added to the map. They are compared with the
blind challenger's list after that list is recorded, never shown to the challenger beforehand:
matchup estimates from simulation or self-play; pair prediction from component features; keeping
or dropping history per unit by whether the changed components touch it; field-share estimation
correcting for truncated publication; forecasting an event's field from online play; expected
utility integrated over estimate uncertainty; choice adjusted for pilot familiarity; validation
against synthetic ground truth.
