---
source_handle: mac3-bound-ross-bernoulli-cpm
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1212.6020
provenance: source-direct
substrate_confidence: source-direct
title: Sequential Monitoring of a Bernoulli Sequence when the Pre-change Parameter is Unknown (Ross, Tasoulis, Adams; arXiv 1212.6020v1)
---

# Attestation: Ross, Tasoulis, Adams — change point model for a Bernoulli stream

## Summary

Read in full from PDF text (abstract through conclusions, Tables 1-4; appendix Tables 5-6 skimmed). A change detector for a Bernoulli(theta_t) sequence built on Fisher's Exact Test, with thresholds set by Monte Carlo to give a target average run length to a false alarm (ARL0); compared against a CUSUM that is told the true pre- and post-change values.

## Key passages

- Abstract: the method is "comparable to the optimal CUSUM scheme which assumes both pre- and post-change values of the parameter to be known".
- Sec 1: ARL0 = E(tau-hat | theta = theta_0) is the mean time to a false positive and ARL1 = E(tau-hat - tau | theta = theta_1) the mean detection delay; asymptotic test distributions "may diverge substantially from the exact small-sample distribution" when changes are frequent.
- Sec 3-4: thresholds h_t come from simulating Bernoulli sequences with theta_0 = 0.5, which gives the smallest per-step rejection probability, so the achieved ARL0 is at least the target for other theta_0; Table 1 (target ARL0 = 500): empirical ARL0 for theta_0 = 0.50 is 500 (standard deviation 493), 0.40 is 504, 0.30 is 509, 0.20 is 512, 0.10 is 589, 0.05 is 622, 0.01 is 971 (lambda = 0.1 column). The text says conservativeness is small "unless p0 takes on a very small value (<0.01)".
- Sec 5 design: ARL0 = 500 for both methods; theta_0 in {0.1, 0.2, 0.3, 0.4}, theta_1 from theta_0 + 0.1 up to 0.9; change at tau = 300 (Table 2) or tau = 50 (Table 3); 20,000 simulated sequences per cell; expected delay E[T | T > tau].
- Table 2 (tau = 300), expected delay in observations, CUSUM with known values / Fisher-test CPM (lambda = 0.1): theta_0 = 0.4 to theta_1 = 0.5: 70.8 / 98.1; to 0.6: 31.0 / 34.1; to 0.7: 17.6 / 19.4; theta_0 = 0.3 to 0.4: 66.7 (CUSUM, as printed in the row) / 90.0; theta_0 = 0.1 to 0.2: 43.9 / 55.6.
- Table 3 (tau = 50): CPM delay for theta_0 = 0.4 to 0.5 is 238.8 (lambda = 0.1) against 70.5 for the CUSUM; theta_0 = 0.1 to 0.2: 163.2 against 43.7. Text: when the change occurs after 50 observations the CPM "is markedly worse".
- Sec 5.3, Table 4: a CUSUM designed with both values shifted by +0.1 (e.g. true 0.3 to 0.6 designed as 0.4 to 0.7), change at tau = 50, has delays such as 482.4 for 0.4 to 0.5 and 497.0 for 0.1 to 0.2, "substantially worse than the CPM across every value".
- Sec 6: "when the change occurs early in the stream, the CPM method performs poorly compared to CUSUM".

## Notes

Delay is counted in observations of one Bernoulli stream. Results are for a single series with a single change; no multiple-series or multinomial case.
