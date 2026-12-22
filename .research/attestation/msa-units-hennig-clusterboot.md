---
source_handle: msa-units-hennig-clusterboot
fetched: 2026-12-19
source_url: https://search.r-project.org/CRAN/refmans/fpc/html/clusterboot.html
provenance: source-direct
substrate_confidence: search-summary
---

# Attestation: msa-units-hennig-clusterboot

## Summary
R fpc documentation for clusterboot, implementing Hennig (2007) cluster-wise stability assessment.

## Key passages (paraphrased; tool-processed extract or search result, not full text)
- Resamples (bootstrap, subset, noise, jitter, bojit), matches each original cluster to the most similar resampled cluster by Jaccard similarity, averages.
- Mean Jaccard >= 0.75 suggests a valid stable cluster; 0.6-0.75 pattern but doubtful membership; below 0.6 not trusted; >0.85 highly stable; <=0.5 'dissolved'.
- 'clusters obtained by very inflexible clustering methods may be stable but not valid.'
- Works with methods that estimate or fix the number of clusters; pamkCBI estimates it by average silhouette width.
