---
source_handle: msa-gappilot-liu-regional-drift
fetched: 2026-12-19
source_url: https://ijcai.org/proceedings/2017/0317.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Liu, Song, Zhang, Lu — Regional Concept Drift Detection and Density Synchronized Drift Adaptation (IJCAI-17)

Read in full (7-page PDF, text extracted).

## Summary
Argues that most drift detectors assume a drift happens at one time point everywhere in feature space and discard earlier data, so a drift confined to a small region wastes valid data from non-drifted regions. Proposes a local drift degree (LDD) measuring regional density changes so that only data in drifted regions is dropped. Evaluated on three benchmark datasets including an electricity-price set.

## Key passages
- Abstract: "if a drift only occurs in a small region of the entire feature space, the other non-drifted regions may also be suspended, thereby reducing the learning efficiency"; LDD "continuously monitor[s] regional density changes"; "Instead of suspending all historical data after a drift" it synchronizes regional density discrepancies.
- Figure 1 caption: when the distribution difference is only in a small region, discarding all historical data is wasteful; only drifted instances should be discarded.
- Evaluation: benchmark streams compared against other drift-adaptation algorithms on accuracy; no game or sport data.
- The region is defined in feature space (density of instances), not by dependency on named components.
