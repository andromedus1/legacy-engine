---
source_handle: mac1-hyg-roelofs-meta
fetched: 2026-12-20
source_url: https://papers.nips.cc/paper_files/paper/2019/file/ee39e503b6bedf0c98c388b7e8589aca-Paper.pdf
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-roelofs-meta

## Summary

Sections read: Abstract, Section 1 (introduction and conclusions summary), Section 2 (setup, Kaggle public/private splits), start of Section 3 and the discussion of outlier competitions. Text extracted with pypdf (Roelofs, Fridovich-Keil, Miller, Shankar, Hardt, Recht, Schmidt, NeurIPS 2019). Later sections on other metrics not read line by line.

Meta-analysis of adaptive overfitting from repeated holdout use across about 120 Kaggle competitions, using the gap between the public leaderboard split (visible during the competition) and the private split (used once). Reports little to no sign of overfitting in most classification competitions, with outliers tied to non-i.i.d. splits or small test sets.

## Key passages

- **Abstract.** 'Our study shows, somewhat surprisingly, little evidence of substantial overfitting.'
- **Section 1.** 'Overall, we conclude that the classification competitions on Kaggle show little to no signs of overfitting. While there are some outlier competitions in the data, these competitions usually have pathologies such as non-i.i.d. data splits or (effectively) small test sets.' Effect sizes among top submissions 'are typically small (e.g., less than 1% classification accuracy)'.
- **Section 2.** Kaggle shows the public-split score during the competition and the private-split score only at the end; the analysis restricts to competitions with at least 1,000 submissions and metrics with at least 10 competitions.
- **Outliers.** Two outliers had very small test sets (competitions 3641 and 12681).
