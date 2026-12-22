---
provenance: agent-synthesis
updated: 2026-12-19
facet: in-domain-practice
campaign: metagame-strategy-advice-domain-map
---
# In-domain practice: how competitive-game metagame analytics actually work

Neutral landscape of how card-game and other competitive-game communities perform the six jobs (unit of analysis; field estimate; pairwise strength; evidence validity across rule changes; choice under uncertainty; validation). No approach is ranked. Source depth: most sources were read as tool-processed extracts (`search-summary`), and many sites publish no methodology at all, so "unknown" below means "not found in what was read."

## Jobs and outcomes (in the field's terms)

| Job | Practitioner phrasing | Typical outcome |
|---|---|---|
| 1 Units of analysis | "archetype", "deck type", "comp", "character", "hero/champion" | a label per entry; sometimes author reclassification [msa-practice-karsten-pt-mom]{102}, algorithmic ID from cards played [msa-practice-vs-drr-faq]{101}, or the character itself as the unit where the choice is a roster slot [msa-practice-ewgf-about]{115} |
| 2 Field composition | "meta share", "metagame breakdown", "usage", "presence", "contest rate" | share table for the latest window; occasionally a predicted shift [msa-practice-magicgg-big-data]{109} |
| 3 Pairwise strength | "matchup spread", "matchup table", "matrix" | win-loss(-tie) records per pair [msa-practice-limitless-matchups]{114} |
| 4 Evidence validity | "patch", "snapshot", "new set" | usually implicit: window = current patch/set, or none stated |
| 5 Choice | "win rate vs the field", "Power Ranking", "tier", "Nash mix", "counter-pick" | a ranked list, an index, or a mixed strategy |
| 6 Validation | "backtest" is rare; "did the tier hold" is mostly informal | see evidence section |

## Decision dimensions with values

- **Evidence origin**: opt-in client/tracker telemetry; platform-operator data; tournament standings/pairings; polled opinion; sampled ladder matches.
- **Skill handling**: none/pooled; stratified by rank bracket; rating-weighted per player; per-audience thresholds; unaddressed.
- **Unit labelling**: algorithmic from observed contents; hand-assigned by editor; entity chosen at selection (character/hero); catch-all "Other" bucket.
- **Matchup estimator**: raw record per cell; both-sides average; role-split splits; none (no matchup layer); formula undisclosed.
- **Sparse-cell handling**: show with no minimum; drop/blank low-sample entries; fill with neutral 50%; exclude ties/mirrors; unspecified.
- **Uncertainty reporting**: none; sample count only; occasional interval with undisclosed method; sensitivity by resampling.
- **Window/rule-change handling**: current patch only; patch-to-patch rule bands; weekly snapshot; not stated.
- **Aggregation to a choice**: single composite index; threshold flags over several metrics; field-weighted win rate; equilibrium mix; expert narrative; refusal to aggregate.
- **Validation**: none stated; retrospective narrative; resampling stability; later-patch check of the tool's own predictions.

## Approach families described natively

### F1. Telemetry-weighted win-rate indices (tracker/ladder dashboards)
*Concepts*: opponents' decks are observed by software from players who opt in; the site reports archetype share, per-pair win rates and a composite. *Workflow*: collect, ID decks algorithmically (identification reported above 95%), average the two directions of each pair ("simple average of the two win rates"), compute each deck's frequency-weighted win rate ("Power Ranking"), blend with popularity into a "Meta Score" (simple average of Power and Frequency scores) [msa-practice-vs-drr-faq]{101}. *Context*: ladder play, weekly cadence. *Stated assumptions*: "sufficiently large" sample and similar builds; no interval or minimum threshold published; patch handling not described [msa-practice-vs-drr-faq]{101}. Instances: Vicious Syndicate's report [msa-practice-vs-drr-faq]{101}; mtgmeta.io describes a comparable "expected performance" from per-archetype win rates weighted by meta share with a user-editable expected meta, formulas unspecified [msa-practice-mtgmeta-io]{117}.

### F2. Event-record tabulation (tournament standings → per-event matchup pages)
*Concepts*: results of rounds are attributed to deck labels already assigned by organizers/editors; the tool shows records and win percentage. *Workflow*: one page per event shows opponent archetype, player count, W-L-T record and win %; a Day-2 filter exists; rows with one player appear at 100% or 0% with no stated minimum; ties appear to be counted as a fraction of a win (an extractor's inference from the arithmetic) [msa-practice-limitless-matchups]{114}. Hand analysis in the same family: Swiss-only rounds, mirrors/draws/byes removed, editor-defined archetype splits, and an occasional 95% interval whose method is not stated [msa-practice-karsten-pt-mom]{102}. *Context*: paper/online events with published pairings. Selection of what to bring is left to the reader.

### F3. Field-weighted matchup-matrix models
*Concepts*: estimate pair win rates, project a field, score each deck as Σ(share × win rate). *Workflow in a practitioner example*: archetype-vs-archetype outcomes from one event day; ties deleted; unplayed pairings set to 50% "somewhat arbitrarily"; field = each deck's share of appearances; rank by projected win rate vs the field [msa-practice-sixprizes-matchup-model]{112}. The author names limits: round-to-round meta not modeled, skill uncontrolled, sparse cells pull toward the mean, weaker decks drop more often [msa-practice-sixprizes-matchup-model]{112}. Variants appear in F1 (tracker data) [msa-practice-vs-drr-faq]{101}[msa-practice-mtgmeta-io]{117}.

### F4. Equilibrium / game-theoretic analysis of the matrix
*Concepts*: treat the matrix as a symmetric (or symmetrized constant-sum) game and compute a mixed strategy; compare equilibrium share with actual share to label decks over/underplayed. *Instances*: a Hearthstone ladder analysis (15 archetypes + "Other", ~4.8M games pooled across rank and region, equilibrium shifts "significantly over time", results average over all players, "Other" changed the answer) [msa-practice-hsreplay-game-theory]{104}; a 2026 Pokémon TCG preprint on a 14-archetype matrix from events of at least 50 players, reporting a "popularity paradox", unique seven-deck-support equilibrium of the symmetrization and 10,000-iteration resampling stability; its handling of sparse cells is not stated in the abstract [msa-practice-pokemon-nash-arxiv]{105}. Only the abstract was read for the preprint; its representativeness claims are `{confidence: abstract-only}`.

### F5. Skill-weighted usage statistics (no win-rate layer)
*Concepts*: measure what is used, weighted by how good the users are, because pairing on rating makes raw win/loss uninformative about skill. *Workflow*: each team weighted by the probability its player's true Glicko2 rating exceeds 1500, P = (1+erf((r−1500)/(√2·RD)))/2; variants at 1850/2200; unweighted "Raw"/"Real" columns kept; older method used a fixed 3.4% usage cutoff over three months with weights 5/6, 1/8, 1/24 [msa-practice-smogon-weighted-stats]{103}. Tiers derive from usage thresholds in this community [msa-practice-smogon-weighted-stats]{103}. Deliberately does less: no matchup estimation. Critic in-thread argues bottom-ladder players distort threat lists; unresolved [msa-practice-smogon-weighted-stats]{103}.

### F6. Rule-banded, audience-split balance monitoring (developer-side)
*Concepts*: the unit is flagged against thresholds, separately per skill audience. *Workflow*: Average/Skilled audiences use win rate plus ban rate (e.g., flagged when win rate exceeds 54.5% with below-average ban rate, tapering to 52.5% at 5× ban rate); Elite uses presence and ban rate because win-rate samples are too small; Pro uses presence (≥90% on one patch or ≥80% on consecutive patches); overpowered if over the top end for ANY audience, underpowered only if below for ALL [msa-practice-riot-balance-framework]{106}. Stated exclusions: new/reworked units for about a month, play rate (except at highest levels), mastery curves, regional splits; the framework does not say how to fix a unit [msa-practice-riot-balance-framework]{106}. Later revisions widened the Elite audience because group size was too small for win rates, tightened bands, and added a check of predicted vs actual post-patch win-rate change [msa-practice-riot-framework-update]{107}. Intended for the party that can change the rules, not for a competitor choosing a pick.

### F7. Composite tier lists from sampled ranked matches
*Concepts*: a letter tier per comp from average placement, top-4 rate and win rate "measured together"; cutoffs, formula and minimum games undisclosed; filtered to current set/patch; "snapshot ... not a guarantee for a single lobby" [msa-practice-seemeta-tft]{113}. Multi-placement (8-player) games use placement metrics rather than head-to-head pairs [msa-practice-seemeta-tft]{113}.

### F8. Opinion- and results-based tier lists (fighting games)
*Concepts*: two competing constructions. Results-based: placements from 10–20 events a week, online excluded, weighted by participant prominence. Preference-based: average of ~20 pros' tier lists from the past 50 days. Each side criticizes the other: results-based is "sensitive to character popularity" and a single strong player can lift a character; preference-based is "more theoretical." Lists agreed at the extremes with "chaos in the middle" (Shulk 14th vs tied 36th) [msa-practice-ringer-smash-tiers]{108}. Developer-published matrices are a related variant: a chart attributed to the developer's "official data in-game" with mirrors excluded and no disclosed sample, bracket or period; a commentator reads "no cell above 70%" as "balanced" [msa-practice-kakuchopurei-fatalfury]{116}. A Tekken 8 statistics site reports ranked-only character win rates and matchups from server data and notes that disconnects go unrecorded, so losses can be avoided [msa-practice-ewgf-about]{115}.

### F9. Expert judgement plus targeted testing (pro preparation)
*Concepts*: data narrow the field; humans decide. Pros use matchup win rates against top decks rather than overall rates (overall rates inflate for top decks vs non-tier decks), verify flukes, test matchups with teammates ("only way to find out the true win percentage"), weigh comfort, and predict what opponents will predict; shared data lose edge quickly and a deck that looked strong pre-event "performed among the worst" afterwards [msa-practice-magicgg-big-data]{109}. Editorial analysis at the same level hedges: small samples, skill confounded with deck, and advice to attack the expected popular deck rests on those samples [msa-practice-karsten-pt-mom]{102}.

## Scenarios

- **Typical**: a player reads an event matchup page [msa-practice-limitless-matchups]{114}, a tracker meta score [msa-practice-vs-drr-faq]{101}, and decides with testing [msa-practice-magicgg-big-data]{109}.
- **Adverse – thin cells**: single-player rows at 100%/0% appear unflagged [msa-practice-limitless-matchups]{114}; unplayed pairings assigned 50% [msa-practice-sixprizes-matchup-model]{112}; interval of 47.2–59.4% for the most-played deck [msa-practice-karsten-pt-mom]{102}.
- **Adverse – metagame response**: a deck's win rate before an event did not carry through once the field reacted [msa-practice-magicgg-big-data]{109}; the equilibrium share is expected to move quickly [msa-practice-hsreplay-game-theory]{104}.
- **Adverse – feedback**: forum claim that tier lists become "a historical record" because copying popular decks feeds back into the statistics [msa-practice-blizzard-hsreplay-accuracy]{111}. `{contested: forum assertion, no test}`
- **Correction path**: developer-side framework revised after buff-heavy patches and an Elite group that missed problem units [msa-practice-riot-framework-update]{107}; weighting formula moved from 3.4% cutoffs to rating probability [msa-practice-smogon-weighted-stats]{103}.
- **Disagreement path**: two Smash list-builders disagree in the middle and expect convergence as results shape opinions [msa-practice-ringer-smash-tiers]{108}.

## Evidence by level per family

Levels: designed/advocated · documented · demonstrated · independently measured. "Unknown" = not found in what was read.

| Family | Designed/advocated | Documented | Demonstrated | Independently measured |
|---|---|---|---|---|
| F1 telemetry indices | yes [msa-practice-vs-drr-faq]{101} | partly (formulas for composite; no CI, patch handling unknown) [msa-practice-vs-drr-faq]{101} | unknown | unknown; forum doubts untested [msa-practice-blizzard-hsreplay-accuracy]{111} |
| F2 event tabulation | yes [msa-practice-limitless-matchups]{114}[msa-practice-karsten-pt-mom]{102} | thin (no methodology on page) [msa-practice-limitless-matchups]{114} | unknown | unknown |
| F3 field-weighted matrix | yes [msa-practice-sixprizes-matchup-model]{112} | yes, informal [msa-practice-sixprizes-matchup-model]{112} | no prediction check shown [msa-practice-sixprizes-matchup-model]{112} | unknown |
| F4 equilibrium | yes [msa-practice-hsreplay-game-theory]{104}[msa-practice-pokemon-nash-arxiv]{105} | partial; appendix absent [msa-practice-hsreplay-game-theory]{104}; abstract only [msa-practice-pokemon-nash-arxiv]{105} | resampling stability [msa-practice-pokemon-nash-arxiv]{105} | unknown |
| F5 skill-weighted usage | yes [msa-practice-smogon-weighted-stats]{103} | yes, formula [msa-practice-smogon-weighted-stats]{103} | unknown | unknown |
| F6 rule-banded monitoring | yes [msa-practice-riot-balance-framework]{106} | yes, thresholds [msa-practice-riot-balance-framework]{106} | self-check of predicted vs actual post-patch win rate described [msa-practice-riot-framework-update]{107} | unknown |
| F7 composite tiers | yes [msa-practice-seemeta-tft]{113} | formula undisclosed [msa-practice-seemeta-tft]{113} | unknown | unknown |
| F8 tier lists / dev matrices | yes [msa-practice-ringer-smash-tiers]{108}[msa-practice-kakuchopurei-fatalfury]{116} | partly; dev matrix method undisclosed [msa-practice-kakuchopurei-fatalfury]{116} | agreement/disagreement shown between two lists [msa-practice-ringer-smash-tiers]{108} | unknown |
| F9 pro practice | reported by participants [msa-practice-magicgg-big-data]{109} | n/a | anecdotes [msa-practice-magicgg-big-data]{109} | unknown |

## Disconfirming analysis

- Searched attested sources for any backtest of a published ranking against later results: none found. Closest are Riot's predicted-vs-actual post-patch check [msa-practice-riot-framework-update]{107} (about balance changes, not competitor advice) and resampling stability [msa-practice-pokemon-nash-arxiv]{105} (within-sample). Absence here is "not found in sources read," not proof none exist.
- Searched for any family claiming to handle rule changes explicitly: F6 [msa-practice-riot-balance-framework]{106}[msa-practice-riot-framework-update]{107} and F7 (current patch filter) [msa-practice-seemeta-tft]{113} do; the tracker FAQ [msa-practice-vs-drr-faq]{101} and event pages [msa-practice-limitless-matchups]{114} do not state it.
- Claim "win rate is the common input": disconfirmed by F5 (usage only) [msa-practice-smogon-weighted-stats]{103} and by F6 where Elite relies on ban rate because win rates are too sparse [msa-practice-riot-balance-framework]{106}[msa-practice-riot-framework-update]{107}.
- Claim "tools publish uncertainty": mostly disconfirmed; one interval with undisclosed method [msa-practice-karsten-pt-mom]{102}, none in [msa-practice-vs-drr-faq]{101}, sample counts only in [msa-practice-limitless-matchups]{114}.
- Practitioners questioning aggregates: individual outcomes differ from archetype means [msa-practice-blizzard-winrate-critique]{110}; overall win rates inflate for dominant decks [msa-practice-magicgg-big-data]{109}.

## Contradictions

- **Skill treatment**: pool all ranks and accept "average results over all players" [msa-practice-hsreplay-game-theory]{104} vs weight each player by rating-based probability [msa-practice-smogon-weighted-stats]{103} vs split by audience [msa-practice-riot-balance-framework]{106}. `{incommensurable: pooled-average vs weighted-population targets}`
- **Win rate as signal**: used as the core signal [msa-practice-vs-drr-faq]{101}[msa-practice-sixprizes-matchup-model]{112} vs excluded at the elite tier because samples are too small, replaced by ban/presence [msa-practice-riot-balance-framework]{106}[msa-practice-riot-framework-update]{107}; and forum claim that popularity is a better description than strength [msa-practice-blizzard-hsreplay-accuracy]{111}.
- **Results vs opinion lists**: each of two Smash list-builders names the other's weakness [msa-practice-ringer-smash-tiers]{108}. `{contested: which better reflects strength}`
- **Neutral fill for unseen pairs**: set to 50% [msa-practice-sixprizes-matchup-model]{112}; other sources do not describe a fill rule [msa-practice-limitless-matchups]{114}[msa-practice-hsreplay-game-theory]{104}.

## Open questions and evidence absences

- No source read reports an out-of-sample test of matchup-based advice. 
- Tool methodologies for Limitless, MTGGoldfish-style aggregators, HSReplay metrics, and Trainer Hill were not found on pages read (MTGGoldfish and Trainer Hill pages were not obtained).
- How tools treat patches/bans/new sets for matchup evidence is mostly undocumented [msa-practice-vs-drr-faq]{101}[msa-practice-limitless-matchups]{114}[msa-practice-kakuchopurei-fatalfury]{116}.
- Whether tier lists change player behavior (feedback) is asserted [msa-practice-blizzard-hsreplay-accuracy]{111}, not measured.
- Dota/other MOBA analytics pages (e.g., a Dota pro-tracker rating) returned 403 on fetch and were not attested; the hero-pick domain is represented only through Riot's developer framework [msa-practice-riot-balance-framework]{106}[msa-practice-riot-framework-update]{107} and TFT [msa-practice-seemeta-tft]{113}.
- Fetches of two PDFs (League patch-effect study; conference papers) returned undecodable content; not cited.

## Vocabulary (same concept, different communities)

- Unit: archetype (card games) / deck type (Hearthstone) / comp (TFT) / character, "tier" member (fighting games) / champion, hero (MOBAs).
- Field share: metagame share, meta %, usage (Smogon), presence (pick+ban, Riot), contest rate.
- Pair strength: matchup spread, matchup table, matrix, "matchup chart" (developer matrix [msa-practice-kakuchopurei-fatalfury]{116}).
- Composite: Power Ranking, Meta Score [msa-practice-vs-drr-faq]{101}, tier [msa-practice-seemeta-tft]{113}, "OP band" [msa-practice-riot-balance-framework]{106}.
- Ladder fairness: rating-weighted (Glicko) [msa-practice-smogon-weighted-stats]{103}; rank group [msa-practice-vs-drr-faq]{101}; "audience" [msa-practice-riot-balance-framework]{106}.
- Equilibrium mix: "ideal usage," "overused/underused" [msa-practice-hsreplay-game-theory]{104}; "support" [msa-practice-pokemon-nash-arxiv]{105}.
- Chance-of-event outcomes: ties, byes, mirrors, drops — each handled differently [msa-practice-karsten-pt-mom]{102}[msa-practice-sixprizes-matchup-model]{112}[msa-practice-limitless-matchups]{114}.

## Category not captured by the six jobs

- **Anticipating opponent adaptation** (counter-picks, "target on their back" [msa-practice-karsten-pt-mom]{102}[msa-practice-magicgg-big-data]{109}) — partly job 2 and job 5 but distinct: the field responds to published analysis.
- **Information-sharing and secrecy** (data edge erodes, "impossible to keep a breakout deck a secret" [msa-practice-magicgg-big-data]{109}).
- **Pilot–strategy fit** (comfort, skill with a deck [msa-practice-hsreplay-game-theory]{104}[msa-practice-magicgg-big-data]{109}[msa-practice-blizzard-winrate-critique]{110}) — a covariate for choice not carried by field/matchup estimates.
- **Developer-side balance** (F6) addresses a different decision-maker than the competitor.
- **Data-access/measurement integrity** (disconnects unrecorded [msa-practice-ewgf-about]{115}; telemetry coverage [msa-practice-vs-drr-faq]{101}[msa-practice-blizzard-hsreplay-accuracy]{111}).

## Revisit if

- A source with a documented backtest or later-results validation of a ranking/matchup tool is found.
- Methodology pages for Limitless, MTGGoldfish, HSReplay, Trainer Hill, or Dota/MOBA analytics sites become accessible.
- The 2026 preprint full text shows how sparse cells were estimated.
