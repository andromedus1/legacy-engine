---
source_handle: msa-units-tierney-bayes
fetched: 2026-12-19
source_url: https://g-tierney.github.io/post/magic_classification
provenance: source-direct
substrate_confidence: search-summary
---

# Attestation: msa-units-tierney-bayes

## Summary
Blog post on supervised classification of 60-card decks to labelled archetypes with a Bayesian Multinomial-Dirichlet model; cards are treated like alleles and archetypes like sub-populations.

## Key passages (paraphrased; tool-processed extract or search result, not full text)
- Each archetype's card frequencies get a Dirichlet prior updated with counts from labeled training decks; new deck assigned to the most probable archetype.
- Plain maximum likelihood assigns zero probability to decks containing a card never seen in an archetype; the Dirichlet prior (pseudo-counts) fixes this.
- On a 300-deck test sample alpha=1 classified about 80% correctly; alpha=0.01 gave 78%; alpha=0 (ML) classified 1 of 300 correctly.
- Distinctive archetypes (Infect, Tron, Affinity) all correct; rare and closely related archetypes (Naya Burn vs Burn; WU vs UW Control) confused.
- Overconfidence: classifications with >=95% posterior were correct only about 81% of the time.
- Needs many labeled decks, label names must be standardized, and must be updated as formats change; tested only on Modern decks from one event source.
