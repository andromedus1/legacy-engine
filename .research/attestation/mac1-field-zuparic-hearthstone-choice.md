---
source_handle: mac1-field-zuparic-hearthstone-choice
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2008.07663
provenance: source-direct
substrate_confidence: source-direct
---
# Zuparic, Khuu, Zach — Information theory and player archetype choice in Hearthstone (arXiv:2008.07663v2)

Read: abstract, introduction, section 2 data description start, section 3.1-3.3 (conditional-choice construction, weighting functions Eq.16-22, Figures 6-7), section 3.4 discussion of Figure 10, start of 3.5 (PDF pp.1-3, 11-19). Sections on entropy characterisation (2.x) read only in part.

## Summary
Computes Shannon entropy of weekly Hearthstone archetype frequencies from crowd-sourced Data Reaper reports (reports ~30-149), then constructs a conditional-choice rule in which the probability of choosing archetype i this period is the current-period marginal frequency of i times a weight that increases with i's previous-period frequency and/or its previous-period win rate against the archetype j the player used before, with a bonus for staying in the same character class. It reports how much of the current entropy this "active information storage" (AIS) accounts for.

## Key passages
- Eq.(16)-(18), Sec 3.2: P(X_Ti | X_(T-1)j) = eps(i) P(X_Ti) K_(T-1)(i|j); eps(i) is a normaliser enforcing consistency with the marginal P(X_Ti). The conditional probabilities are built around the current marginal frequency, then re-weighted by last period's frequency or win rate; the quantity reported is information shared between consecutive periods, not an out-of-sample forecast of next period's shares.
- Sec 3.2: "This work is guided by the assumption that player decision-making is solely influenced by comparing past archetype frequencies and/or win-rates to adjust choices accordingly."
- Sec 3.2: a character-class factor "simulates the resource hurdle and/or unwillingness involved in changing character classes", set to 2 for the same class.
- Sec 3.4 (Figure 10 discussion): "For most time periods, Figure 10 shows that this simple principle explains approximately 20% of the Hearthstone meta." Figure 10 y-axis spans about 0.05-0.25 (ratio of AIS to entropy).
- Same section: "the fact that AIS values drop so dramatically immediately after large changes validates our assumptions ... during these periods it would be incorrect to assume that relying on past results to inform current decisions would lead to good outcomes."
- Sec 3.3: AIS values "experience a significant decrease whenever they cross time periods where a major change is introduced into the system. Thus players base significantly less of their decision-making on past outcomes immediately after such change."
- Sec 3.5: after the Journey to Un'goro expansion and card rotation (around T=43), a number of previously active archetypes received no AIS values; archetypes that survived the change gained AIS.
- Data (sec 2.1): contributors install a plugin that records game play; "During any week between 2000 to 5000 players contributed game data" - a self-selected sample.
- The functional forms of the weightings (linear, exponential-square and root variants) were compared by AIS magnitude; the form with the sharpest rise just above zero frequency difference gave the highest AIS (Sec 3.3).
- No held-out forecast comparison against persistence or against a trend model is reported in the sections read.
