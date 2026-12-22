---
provenance: agent-synthesis
updated: 2026-12-19
---

# Decomposition rationale

Three candidate cuts were drafted and presented to the operator on 2026-12-19 (Checkpoint A).

| Candidate | Facets | Strength | Weakness |
|---|---|---|---|
| A. By job | unit of analysis; field; pairwise strength; admissible history; decision rule; validation | Aligns with the six jobs | Every facet searches from one job framing; integrated systems fall between facets |
| B. By community | card-game practice; sports and esports rating; game theory; small-sample statistics; forecasting and drift; clustering | Most independent search routes and vocabulary | The same family is described several times; harder to merge |
| C. Hybrid | in-domain practice across all jobs; sparse pairwise and field estimation; choice under uncertainty and meta-game theory; temporal validity and validation; unit of analysis | Job-aligned, with one facet that sees whole systems natively | Field and pairwise estimation share a specialist |

**Chosen: C**, confirmed by the operator ("ok let's keep going") on 2026-12-19.

Self-flag: all specialists run on one model family, so their retrieval priors correlate; the
in-domain facet is the only route that describes whole systems rather than job slices; field
estimation may be under-served inside the estimation facet. The consuming review's blind
completeness challenge and held-out check are the independent test of these risks.

## Facets and bibliography blocks

| Facet slug | Scope | Attestation prefix | `{N}` block |
|---|---|---|---|
| `in-domain-practice` | How card-game and other competitive-game metagame analytics tools, sites and practitioner writing perform all six jobs, in their own terms | `msa-practice-` | 100-199 |
| `sparse-estimation` | Estimating pairwise strength and population composition from small, selectively observed samples: paired-comparison and rating models, shrinkage and hierarchical pooling, non-transitive models, share estimation and nowcasting | `msa-estimation-` | 200-299 |
| `choice-under-uncertainty` | Turning estimates into a choice: expected value, robust, minimax, regret and risk-measure rules; ranking and selection; empirical game-theoretic and meta-game solving; anticipating opponents' adaptation | `msa-choice-` | 300-399 |
| `temporal-validity-validation` | Which history remains valid after rule changes (windowing, decay, change-point and drift handling, regime models) and how advice is validated on later results (backtesting, proper scoring, calibration, preregistration, decision-value evaluation) | `msa-temporal-` | 400-499 |
| `unit-of-analysis` | Grouping player-built artifacts into units: expert rule taxonomies, supervised classifiers, unsupervised clustering, embeddings, hierarchical and multi-label schemes, taxonomy maintenance under drift | `msa-units-` | 500-599 |
