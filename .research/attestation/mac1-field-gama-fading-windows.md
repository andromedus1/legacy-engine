---
source_handle: mac1-field-gama-fading-windows
fetched: 2026-12-20
source_url: https://repositorio.inesctec.pt/server/api/core/bitstreams/435f0677-8283-40ed-9e42-503c8f38a1d6/content
provenance: source-direct
substrate_confidence: source-direct
---
# Gama, Sebastiao, Rodrigues (2013) — On evaluating stream learning algorithms (Machine Learning 90:317-346)

Read: abstract and introduction, contributions list, section 3 definitions of sliding-window and fading-factor estimators with their limit theorems (journal pp.324-325), the drift-detection experiment description and results (pp.338-340), and the concluding lessons. Proofs in the appendix not read. The subject is estimation of a classifier's error on a data stream, not estimation of category shares; it is included for what it states about forgetting windows and fading factors.

## Summary
Proposes estimating a streaming learner's error by prequential error computed over a sliding window or with exponential fading factors, proves both converge to the Bayes error for stationary data and consistent learners, and tests how window size and fading factor affect the delay of drift detection on synthetic streams.

## Key passages
- Sliding window: "Sliding windows are one of the most used forgetting strategies. They are used to compute statistics over the most recent past"; the window mean is P_w(i) = (1/w) sum of the last w losses; footnote: "It is necessary to consider a window with large enough size in order to achieve an unbiased estimator of the average."
- Fading factor: S_alpha(i) = x_i + alpha S_alpha(i-1), N_alpha(i) = 1 + alpha N_alpha(i-1), fading average M_alpha = S_alpha / N_alpha, with alpha "close to 1 (for example 0.999)"; "lim N_alpha(i) = 1/(1 - alpha). This way, at each observation i, N_alpha(i) gives an approximated value for the weight given to recent observations used in the fading sum." Window of infinite size or alpha equal to 1 reduces to the unweighted average.
- Abstract: "In comparison to sliding windows, fading factors are faster and memoryless, both important requirements for streaming applications."
- Drift experiment (Sec 5): sliding windows of size 1k-5k and fading factors 0.9970-0.9994 on four synthetic stream types with two learners; "the delay in detection increases by increasing the window size or by increasing the fading factor"; a detector on the all-history error missed the change in most cases; "The PH test computed over prequential error estimates using sliding windows or fading factors always detects the drift without any false alarm" except for a few runs.
- Paper's own statement of the trade: "Learning in time-evolving streams requires a tradeoff between memory and forgetting"; short windows are "more reactive", large windows "more conservative"; the abstract notes faster detection came "at the risk of increasing false alarms".
- No rule is given for choosing the window or fading factor from data for a particular application; values in the experiments are fixed grids.
- Scope: classification error on synthetic streams; no tournament, game or share-estimation data.
