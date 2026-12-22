---
source_handle: msa-gappilot-gunasekara-recurrent-drift
fetched: 2026-12-19
source_url: https://ijcai.org/proceedings/2024/0888.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Gunasekara et al. — Recurrent Concept Drifts on Data Streams (IJCAI-24 survey track)

Read in full (survey text extracted from PDF).

## Summary
Survey of stream-learning methods for recurrent concept drift, where a past data distribution reoccurs. Classifies recurrences by transition (abrupt, incremental, gradual, partial, evolving) and by timing (periodic, semi-periodic, random); covers methods, evaluation, benchmarks and software.

## Key passages
- Sec 1: "With recurrent concept drifts, a particular data distribution reoccurs in the stream after a certain period."
- Sec 2 (definitions): partial recurrent drift is when a recurrent concept is only seen partially at the next recurrence; evolving recurrent drift is a concept slowly evolving into another over recurrences; random recurrences are hard to determine in advance.
- Sec 3: "Managing a concept history ... which contains a classifier for each concept, is popular"; terminology varies: pool of classifiers, concept list, concept repository.
- Sec 3: RCD holds a pool of buffers and compares the current buffer against all to find similar concepts using a multivariate non-parametric statistical test; Nacre keeps a repository of learned concepts plus a drift-sequence predictor.
- Sec 4: evaluation results depend heavily on the base classifier chosen; evaluation approaches include prequential evaluation and methods specific to model selection and drift detection.
- Typical motivating examples are weather and time of day; no game or sport application appears in the survey text read.
