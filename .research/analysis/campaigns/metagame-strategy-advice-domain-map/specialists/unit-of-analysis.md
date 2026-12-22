---
provenance: agent-synthesis
updated: 2026-12-19
facet: unit-of-analysis
campaign: metagame-strategy-advice-domain-map
---

# Unit of analysis: grouping player-built artifacts into strategies (job 1)

Neutral landscape of approach families. No ranking, no recommendation. Evidence depth is limited: most sources are blog posts, abstracts or search-result descriptions; each claim carries the depth stated in its attestation (`substrate_confidence`), and a documentation gap is "unknown", not absence.

## Jobs and outcomes (in the field's terms)

- **Card-game / esports community:** "name the archetype of this decklist/team"; "list the archetypes in the metagame"; "find sub-variants of an archetype"; "tell me what role this hero plays".
- **Malware analysis:** "assign a family label to this sample" from many noisy vendor labels [msa-units-motif]{504} [msa-units-claravy]{505}.
- **Biology:** "delimit species" (decide which populations count as one unit) [msa-units-dequeiroz-species]{511}.
- **Statistics:** "partition a population so the aggregate statistic is not misleading" [msa-units-sep-simpson]{510}.
- **Outcome wanted downstream:** a unit definition such that statistics computed per unit (frequency, win rate against another unit) are stable, interpretable, and assignable for new artifacts.

## Decision dimensions with values (reusable across families)

| Dimension | Values seen |
|---|---|
| Source of group definitions | expert-authored / learned from labelled examples / discovered from data / none (no groups) |
| Label supervision | labelled examples required / unlabelled / labels aggregated from several noisy annotators |
| Membership | hard single label / probabilistic single label / mixed membership (artifact is a blend) / fuzzy |
| Granularity | flat / hierarchical (family → variant) / number fixed by analyst / number estimated by index |
| Outcome use | outcome-blind (composition only) / outcome-aware (roles or groups checked against win rates) |
| Identity basis | component identity (which cards) / component function (properties, roles) / co-occurrence context |
| Novel-artifact handling | needs relabelling or retraining / assigns via smoothing prior / generalises via property features |
| Validation | agreement with expert labels / cluster resampling stability / internal index (silhouette, coherence) / none documented |
| Maintenance trigger | new components released / balance or rule change / format shift / none documented |

## Approach families described natively

### F1. Expert signature taxonomy (hand-curated names and rules)
*Concepts:* archetype names defined by recognised signature or core components; labels live in community sites, expert annotation, or designer role lists. *Inputs:* expert judgment. *Maintenance:* re-curation as components change {inferred: implied by Dockhorn's premise that frequent balance changes force repeated metagame re-analysis [msa-units-dockhorn-fuzzy-multiset]{502}}. *Where used / evidence of use:* every statistical family below validates against expert labels or community sites (36 of 44 LDA topics matched a community site's archetypes [msa-units-pfr974-lda]{501}; clusters of "similar quality to expert labeling" [msa-units-dockhorn-fuzzy-multiset]{502}), so the expert taxonomy functions as the reference in the cited work. Direct documentation of a rule-based taxonomy's own workflow: unknown (not fetched).

### F2. Supervised classification from labelled examples
*Concepts:* labelled decks give per-class component frequencies; new artifact gets the most probable class. Example: a Multinomial-Dirichlet model where cards are "alleles" and archetypes "sub-populations"; Dirichlet pseudo-counts stop an unseen card from giving zero probability; about 80% correct on 300 test decks with alpha=1, and maximum likelihood (alpha=0) got 1 of 300 [msa-units-tierney-bayes]{500}. *Assumptions:* labels exist, names are standardised, classes are fixed. *Limits reported:* 95%+ posterior calls were right about 81% of the time; sibling archetypes and rare archetypes confused; retraining needed as formats change [msa-units-tierney-bayes]{500}. A search description also reports K-Means plus Random Forest at about 70% on Hearthstone decks (cited through the search result only) [msa-units-mora-hearthstone]{503}.

### F3. Unsupervised partitional / hierarchical clustering on composition
*Concepts:* distance between component multisets, then groups. Hearthstone studies cluster hundreds of thousands of decks via graphs, K-Means or agglomerative methods, with an expert reviewing the result [msa-units-mora-hearthstone]{503}. Fuzzy-multiset clustering models decks and frequent card subsets as multisets, represents a cluster by a centroid argued to match an archetype better than a "deck core", and tracks variants; compared with expert hand labels it gave similar quality [msa-units-dockhorn-fuzzy-multiset]{502}. *Configuration:* distance, linkage, number of clusters (fixed or chosen by silhouette/dendrogram; see F7).

### F4. Mixed-membership / topic models
*Concepts:* a deck is a mixture of latent archetypes; each archetype is a distribution over cards. Legacy LDA example: 3,718 decklists, 74 topics chosen by u_mass coherence, unnamed topics, 36 of 44 checked topics matched a community site, 8 looked like mixtures of existing archetypes; staple cards spread across topics and outliers misassign decks; copy counts ignored [msa-units-pfr974-lda]{501}. A game-company blog (search description only) adopted LDA because each card could fit several archetypes and hand-written rules were impractical; topic count raised from 5 while planners still found it interpretable [msa-units-dena-lda]{515}. *Native assumption:* number of topics fixed in advance.

### F5. Learned embeddings and similarity search
*Concepts:* component vectors from co-occurrence (word2vec on ~3.6 million decklists), groupable by k-means, labelled by a language model; labels may not make sense; reflects what players built, not what wins [msa-units-card2vec]{507}. Property-based representations (attributes, text, images, usage meta-data) let a model score cards never seen; on unseen cards generalised representations "greatly improved" performance (55% of human picks) while for known cards the representation barely mattered [msa-units-bertram-card-repr]{508}. Those papers address card/deck building tasks; use for strategy grouping specifically is `extends`.

### F6. Role / function-based grouping (functional rather than component-identity)
*Concepts:* group components or teams by what they do. Valorant agents clustered by teammate co-occurrence (JSD distance, average linkage, 5 clusters by silhouette 0.3246) largely recover community roles, with an outlier agent; author concedes similar teammate patterns need not mean substitutes [msa-units-valorant-clustering]{512}. A Dota 2 paper (search description) clusters hero roles without expert categories and argues one hero's win rate differs by role (e.g., 60% vs 40% inside a 50% aggregate), and a white paper reports experts sometimes disagree on a hero's role [msa-units-dota-roles]{513}.

### F7. No grouping: model the artifact from its components
*Concepts:* regress outcome on the component-count vector, optionally with aggregated properties (e.g., total minion health, number of spells); top AAIA'18 Hearthstone solutions were ensembles of linear/boosted/neural regressors (search description only) [msa-units-aaia18-hearthstone]{514}. Here the "unit" is the full artifact; whether it generalises across artifacts with few observations: unknown in fetched material.

### F8. Consensus labelling from many noisy annotators (analogue: malware families)
*Concepts:* normalise names, then plurality vote (AVclass: needs at least 2 engines agreeing on a non-generic name; labelled 81% of 8 million samples [msa-units-avclass]{506}) or a probabilistic annotator model with per-source confusion matrices (ClarAVy). Measured against ground truth: AVClass 46.78% and majority voting 62.10% on MOTIF [msa-units-motif]{504}; ClarAVy 64.16% vs AVClass 51.41-54.09% on MOTIF, with an accuracy ceiling because 18.6% of reports contain no detection of the true family [msa-units-claravy]{505}. Principle: grouping labels themselves come from disagreeing sources and the label set is open.

### F9. Concept-versus-criteria separation (analogue: species delimitation)
*Concepts:* de Queiroz (via search description) separates what a unit *is* (a separately evolving lineage) from the operational criteria used as evidence for delimiting it, treating species as fallible hypotheses [msa-units-dequeiroz-species]{511}. Principle {inferred: transfer by analogy}: define the unit conceptually first, treat composition similarity, results data and expert labels as separate lines of evidence.

## Cluster validation and stability
Cluster-wise bootstrap stability: resample, match each cluster by Jaccard; mean >= 0.75 "valid, stable", 0.6-0.75 membership doubtful, < 0.6 untrusted, <= 0.5 dissolved; and "clusters obtained by very inflexible clustering methods may be stable but not valid" [msa-units-hennig-clusterboot]{509}. Other checks in the cited work: expert agreement [msa-units-dockhorn-fuzzy-multiset]{502}, coherence plus manual inspection [msa-units-pfr974-lda]{501}, silhouette plus dendrogram [msa-units-valorant-clustering]{512}. Documented applications of cluster-wise bootstrap stability to game-deck groupings: unknown.

## Aggregation effects: how grouping choices change downstream statistics
- Association can emerge, disappear or reverse when the population is split; which split is correct depends on causal background assumptions, not on the data alone [msa-units-sep-simpson]{510}.
- A hero's 50% aggregate can hide 60%/40% by role [msa-units-dota-roles]{513} (search description only).
- Win and pick rate are aggregates that cannot say why a character is strong [msa-units-valorant-clustering]{512}.
- LDA topics that blend existing archetypes (8 of 44 checked) would mix dissimilar members into one unit [msa-units-pfr974-lda]{501}; classifier confusion between sibling archetypes does the same in the other direction [msa-units-tierney-bayes]{500}. {inferred: aggregate effect on matchup statistics is not measured in these sources}

## Scenarios including adverse and correction paths
1. **New component released:** classifier with Dirichlet smoothing assigns it a small nonzero probability, never impossible [msa-units-tierney-bayes]{500}; property-based representations score unseen items [msa-units-bertram-card-repr]{508}; identity-only co-occurrence embeddings need retraining {inferred: embeddings are learned from deck data, so unseen items have no vector}.
2. **Staple-heavy lists:** shared staples blur topic boundaries and pull outlier decks into the wrong topic [msa-units-pfr974-lda]{501}.
3. **Correction path:** expert reviews clusters, merges or renames them (Hearthstone clustering with expert review [msa-units-mora-hearthstone]{503}); topic labelling is manual [msa-units-pfr974-lda]{501}.
4. **Label noise path:** vendor labels with no true-family detection cap accuracy at the aggregation stage [msa-units-claravy]{505}.
5. **Over-confident assignments:** confident but wrong classifications (about 81% correct at >=95% posterior) [msa-units-tierney-bayes]{500}.

## Evidence by level per family
| Family | Designed/advocated | Documented | Demonstrated | Independently measured |
|---|---|---|---|---|
| F1 expert taxonomy | yes (as reference, many sources) | unknown | used as validation reference [msa-units-pfr974-lda]{501} | unknown |
| F2 supervised | yes [msa-units-tierney-bayes]{500} | yes [msa-units-tierney-bayes]{500} | ~80% on 300 decks [msa-units-tierney-bayes]{500} | unknown |
| F3 clustering | yes [msa-units-dockhorn-fuzzy-multiset]{502}[msa-units-mora-hearthstone]{503} | yes [msa-units-dockhorn-fuzzy-multiset]{502} | expert-comparable quality [msa-units-dockhorn-fuzzy-multiset]{502} | unknown |
| F4 topic model | yes [msa-units-pfr974-lda]{501}[msa-units-dena-lda]{515} | yes [msa-units-pfr974-lda]{501} | 36 of 44 matched [msa-units-pfr974-lda]{501} | unknown |
| F5 embeddings | yes [msa-units-card2vec]{507}[msa-units-bertram-card-repr]{508} | yes [msa-units-card2vec]{507} | unseen-card gain [msa-units-bertram-card-repr]{508} | unknown |
| F6 role grouping | yes [msa-units-valorant-clustering]{512}[msa-units-dota-roles]{513} | yes [msa-units-valorant-clustering]{512} | partial [msa-units-valorant-clustering]{512} | unknown |
| F7 no grouping | yes [msa-units-aaia18-hearthstone]{514} | thin | challenge entries [msa-units-aaia18-hearthstone]{514} | unknown |
| F8 consensus labels | yes [msa-units-avclass]{506} | yes [msa-units-claravy]{505} | yes [msa-units-claravy]{505} | MOTIF benchmark of AVclass [msa-units-motif]{504} |
| F9 concept/criteria | yes [msa-units-dequeiroz-species]{511} | thin | n/a | unknown |

## Contradictions
- **Hard vs mixed membership:** one source treats a deck as one archetype via a classifier [msa-units-tierney-bayes]{500}; another treats each deck as a mixture of archetypes [msa-units-pfr974-lda]{501}. {incommensurable: different unit definitions}
- **Does data-driven role grouping match expert roles?** Valorant clusters largely match community roles [msa-units-valorant-clustering]{512}; a Dota article (search description) claims experts disagree on hero roles and avoids expert categories [msa-units-dota-roles]{513}. {contested: whether expert categories are a valid reference}
- **Which partition is right:** causal analysis says it depends on causal structure; non-causal analyses attribute the paradox to reasoning error [msa-units-sep-simpson]{510}.

## Disconfirming analysis
Searched attested sources for evidence that data-driven groups fail or that grouping is unnecessary. Found: LDA topic mixing (8 of 44) [msa-units-pfr974-lda]{501}; classifier confusion and overconfidence [msa-units-tierney-bayes]{500}; embedding labels may make no sense [msa-units-card2vec]{507}; cluster stability can hold without validity [msa-units-hennig-clusterboot]{509}; aggregate hides role-level win rates [msa-units-dota-roles]{513}. For no-grouping (F7) I found no fetched source showing it fails or succeeds on small samples. No fetched source directly compares families on one dataset; every performance number is within-study.

## Open questions and evidence absences
- No fetched head-to-head comparison of families on the same decks: unknown.
- Hearthstone clustering papers (Mora García et al.; CEUR) were blocked or unreadable; only search descriptions used.
- Downstream effect of grouping choice on matchup estimates: not measured in fetched sources.
- Outcome-aware grouping (grouping chosen to make win-rates homogeneous): only suggested by role/aggregation sources [msa-units-dota-roles]{513}; no documented method fetched.
- Taxonomy drift handling over time: only the premise [msa-units-dockhorn-fuzzy-multiset]{502}; method unknown.
- Hierarchical family → variant choice: variant tracking claimed [msa-units-dockhorn-fuzzy-multiset]{502}; granularity rules unknown.

## Vocabulary
archetype (card games) ~ family (malware) ~ species/taxon (biology) ~ topic (LDA) ~ cluster (statistics) ~ role/class (esports) ~ strategy. deck core ~ signature components. sub-population (genetics) ~ class. coherence / silhouette / Jaccard stability ~ validity indices. annotator (crowd) ~ AV engine ~ expert labeller.

## Possible categories outside the six jobs
Unit identity across time (continuity of a unit as it drifts); unit definition by the *player's* intent versus observed list; the label provenance problem (who names and keeps the taxonomy) as an ongoing role.

## Revisit if
Full texts of the blocked Hearthstone clustering papers become available; a head-to-head comparison of families is found; sources on rule-based taxonomy maintenance or hierarchical granularity are acquired.
