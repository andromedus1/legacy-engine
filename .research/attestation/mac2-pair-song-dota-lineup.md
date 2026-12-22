---
source_handle: mac2-pair-song-dota-lineup
fetched: 2026-12-20
source_url: https://cs229.stanford.edu/proj2015/249_report.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Song, Zhang, Ma — Predicting the winning side of DotA2 (Stanford CS229 course project report, 2015)

Read abstract, related work, data collection, and methodology through Table 2 (first part). A course report, not peer reviewed; small-scale.

## Summary
Logistic regression on hero-lineup indicator features for winner prediction; adds hand-selected two-hero combination features.

## Key passages
- Related work: an earlier 2014 student project "predicted winning side by looking at how both sides pick their heros including interactions between heros. However, they found out that after incorporating hero interaction, the prediction rate is lower than the model with out hero interaction" (second-hand report of another project).
- Sec 4.1.2: 3,000 matches, 10 folds: training error about 28%, test error about 45%; the authors conclude lineup alone "is not good enough".
- Sec 4.2: "we added fifty powerful two-hero combos" chosen by the authors' game knowledge because there are too many possible combinations; abstract says stepwise feature selection did better than using all heroes and combos.
