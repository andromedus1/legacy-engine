---
source_handle: mac3-bound-peabody-meta-shift
fetched: 2026-12-21
source_url: https://www.cs.uky.edu/~sgware/reading/papers/peabody2018detecting.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Detecting Metagame Shifts in League of Legends Using Unsupervised Learning (Peabody; MS thesis, University of New Orleans, 2018)
---

# Attestation: Peabody — detecting a metagame shift from ban sets by clustering

## Summary

Read in full from PDF text (thesis body of about 20 pages; references not read). Uses sets of banned champions per game, Jaccard distance and DBSCAN clustering, per patch and then pairwise across patches, to decide whether the "metagame" of two patches separates.

## Key passages

- Data: "approximately 60,000 games across 6 patches from season 5" (patches 5.12 to 5.17, about two weeks each, about 10,000 games per patch); sampled by seeding with high-level players and following co-players, one game per player per patch, North America only; the API "does not support any random sampling methods".
- Parameters: DBSCAN epsilon and minPts were chosen by exploring a grid; only epsilon between 0.3 and 0.5 with minPts between 50 and 200 produced "valid clusters"; settled on epsilon 0.3 and minPts 100 "to make the next step more consistent". Epsilon below 0.3 classified all points as noise; at or above 0.5 gave one cluster.
- Results: within each patch exactly one cluster; for pairs of patches, 5.12-5.13, 5.13-5.14, 5.14-5.15 and 5.16-5.17 "No Split", every pair across 5.15/5.16 "Split" (Table 1); the exception 5.12 versus 5.15 also split, which the author reads as effects "build on each other". The split at 5.16 matches a patch that changed "an entire class of character", the author's prior expectation ("based on our experiences"), and news reports; centroid Jaccard distances (Table 2) mirror the splits.
- No false-alarm rate, detection delay, or comparison against other detectors is reported; the declared patch boundaries are the units compared, so the method tests whether adjacent declared periods differ rather than searching for unknown change dates.

## Notes

A master's thesis; one validated event among six patches; the target quantity is ban-set similarity, not win rates.
