---
source_handle: mac1-hyg-blum-ladder
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1502.04585
provenance: source-direct
substrate_confidence: source-direct
---

# mac1-hyg-blum-ladder

## Summary

Sections read: Abstract, Section 1 (introduction and contributions), start of Section 5 (boosting attack and experiments). Text extracted with pypdf (Blum and Hardt, February 2015). Sections 2-4 proofs and the full real-data experiment were not read line by line.

Introduces the Ladder, a leaderboard mechanism that releases a new score only when a submission improves on the previous best by a statistically significant margin. Reports a worst-case leaderboard error of order (log k / n)^(1/3) for k submissions and n evaluation points, against an error that grows with sqrt(k) for the standard Kaggle-style mechanism, a lower bound of order (log k / n)^(1/2), a practical boosting attack that biases the standard mechanism, and a test on real submission files from a Kaggle competition where little overfitting occurred.

## Key passages

- **Section 1, contributions.** 'the maximum error of our algorithm on any estimate is never worse than O((log(k)/n)^(1/3))'; 'the error of the Kaggle mechanism (and similar solutions) scales with the number of submissions as sqrt(k)'; lower bound Omega((log(k)/n)^(1/2)).
- **Section 1, real data.** On real submission files from a Kaggle competition, 'little overfitting occurred and the errors of the Kaggle leaderboard were generally within the expected statistical deviations'; differences between the Ladder leaderboard and Kaggle's 'are not statistically significant'.
- **Section 1, adversarial.** Under the boosting attack 'the accuracy of the Kaggle mechanism diminishes rapidly with the number of submissions, while our algorithm encounters only a small bias'.
