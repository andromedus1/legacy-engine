---
source_handle: msa-units-card2vec
fetched: 2026-12-19
source_url: https://card2vec.herokuapp.com
provenance: source-direct
substrate_confidence: search-summary
---

# Attestation: msa-units-card2vec

## Summary
Proof-of-concept card similarity tool using word2vec on decklists.

## Key passages (paraphrased; tool-processed extract or search result, not full text)
- About 3.6 million decks scraped from six MTG sites in April 2023; cards treated as words, decks as text; Gensim word2vec; cards appearing in similar decks get similar vectors.
- Concept bars group nearby cards with k-means and an OpenAI model labels each group; labels are auto-generated and may not make sense.
- Data reflects what players built, not necessarily what performs well (proof-of-concept, not polished).
