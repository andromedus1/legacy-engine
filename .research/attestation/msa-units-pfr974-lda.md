---
source_handle: msa-units-pfr974-lda
fetched: 2026-12-19
source_url: https://pfr974.github.io/blog/2021/mtg-archetypes-part2
provenance: source-direct
substrate_confidence: search-summary
---

# Attestation: msa-units-pfr974-lda

## Summary
Blog applying gensim LDA to 3,718 Legacy decklists (2020, from mtgtop8), cards as words, decks as documents.

## Key passages (paraphrased; tool-processed extract or search result, not full text)
- Number of topics chosen as 74 using u_mass coherence; alpha and beta fixed at 1/k; 50 passes.
- Each archetype is an unnamed probability distribution over cards; naming is manual.
- Author checked 44 of 74 against mtgdecks.net: 36 matched; the other 8 appeared to mix existing archetypes.
- Staple cards (Force of Will, Brainstorm, Swords to Plowshares) appear across archetypes and blur boundaries; outlier cards can misassign decks.
- Bag-of-words representation records each card once per deck (copy counts ignored). Validation relied on the author's own Legacy knowledge; one format and year.
