# Independent assessment — pairing-layer ablation

**The numerical results reproduce exactly. Both finding statuses should remain unchanged.** The main corrections concern what was ablated, incomplete directional coverage, and how much of the two-row result follows mechanically from reciprocity.

## 1. Is the script correct?

**Yes for the implemented comparison, with qualifications about its interpretation.** I reran the calculation against the specified snapshot, capturing the output in memory. The complete JSON matched, including intervals and leader follow-ups.

### Prediction construction

| Prediction | Assessment |
|---|---|
| Served | Correct. Uses the frozen scale-1 probability. |
| Reconciled | Correct where both directions exist. Otherwise retains served. |
| Ablated | Correct removal of the selected cell's direct likelihood contribution, conditional on its frozen prior. It does not remove every historical result of that pairing. |
| Pooled-row | Correct selected-cell aggregate with 7.5 pseudo-wins and 15 pseudo-matches. |
| Two-row | Correct reciprocal log-odds difference. An absent opponent row implicitly receives 50%. |
| Constant | Correct at 50%. |

Source: `scripts/methodology_review/tranche2/ablation.py:89–125`.

### Ablation and evidence provenance

I checked every non-mirror scale-1 cell across the six origins.

| Source | Cells | What ablation retains |
|---|---:|---|
| Current-direct | 14,235 | Leave-cell-out marginal |
| Localized-clean-direct | 3,164 | Leave-cell-out marginal |
| Era, pre-disturbance | 10,809 | Historical pairing-sensitive prior |
| Era, marginal | 9,580 | Frozen marginal |
| Missing | 17,385 | Weak 50% prior |

All 17,399 positive-support cells were direct overrides. Their posterior means matched `(wins + K × prior_mean)/(n + K)`. All era and missing cells had zero support and were unchanged by ablation.

The direct priors explicitly exclude selected observation IDs (`analytics/eras/consume.py:875–902,950–978`). Positive-support overrides replace the original source (`scripts/refresh_best_call_ranking.py:1952–1977`). The ablation correctly uses the selected override's prior.

However, the era construction explicitly shrinks earlier results of the same pairing into the pre-disturbance prior (`analytics/matchup.py:994–1016`). I found **7,674 zero-support pre-disturbance cells with earlier records of that pairing** in the training snapshots.

Consequently, the proposed wording at review record lines 1638–1639 is too broad. This is a **direct-evidence ablation with frozen priors and evidence selection**. It does not rerun source selection after deleting matches or establish a pairing-free estimator.

### Pooling and leakage

I reconstructed the selected observations from each training snapshot using its recorded windows and physical match IDs.

- All 17,399 positive-support cells matched their stored observation digest, count and wins.
- Zero duplicate physical IDs occurred within a deck's pooled row.
- **504 of 519 nonempty rows combined different selected windows.**
- Only 1,541 of 17,399 direct priors equalled the pooled-row calculation with that cell subtracted.

The pooling therefore measures a selected, heterogeneous-window record. Calling it a deck's unrestricted overall record overstates its scope. The two-row model also uses the historical head-to-head observations through both decks' strength estimates. This is legitimate for a strength-only prediction, although those estimates are dependent.

Sources: `analytics/match_results.py:865–883,1008–1031`, `expanded_eval2.py:98–122`, `ablation.py:89–100`.

I found no later-match leakage into predictions. All six training snapshot hashes matched their forecast metadata, their latest tournament dates preceded cutoff, and training and held-out event IDs had zero overlap within each origin.

There is a separate taxonomy limitation. All six frozen rules hashes differ from the current rules hash. The color-split hashes matched. The script disables the rules-hash check, so current classification determines evaluation labels (`ablation.py:75–85`, `workflows/ranking_benchmark.py:814–830`). This is consistent with the earlier expanded evaluation's disclosed limitation.

### Scoring and bootstrap

The physical-match deduplication, exclusion of mirrors, complementary outcomes, log loss and paired event resampling are correctly implemented (`ablation.py:53–55,127–144,187–207`, `workflows/deck_ranking_evaluation.py:486–515`).

The directional coverage needs explicit reporting.

| Phase | Both directions | One direction | Neither | Scored weight |
|---|---:|---:|---:|---:|
| Development | 568 | 63 | 62 | 599.5 |
| Confirmation | 1,096 | 135 | 94 | 1,163.5 |

The script scores available directions at half weight. It does not score every physical match in both directions.

The bootstrap resamples whole events jointly across methods and recomputes weighted ratios. This is appropriate for the stated match-weighted comparison conditional on the frozen predictions. It does not capture training uncertainty, shared pilots across events or variation across future regimes. Confirmation is particularly concentrated. Its three largest events contribute 684.5 of 1,163.5 weight, or 58.8%.

No quarantine fallback occurred at any origin (`ablation.json:3–82`).

### Leader recomputation

The field-weighted recomputation is correct for the frozen eligible rows. Maximum absolute error was `5.55 × 10⁻¹⁶`. Mirrors retain 50%, and all methods inherit the same eligibility flags (`ablation.py:146–181`).

The host's statement that pooled-row and two-row have no minimum-evidence condition requires qualification. Production eligibility already requires positive direct support and presence (`advisory/deck_ranking.py:353–358,387–397`). The comparison imposes no **additional** minimum sample size.

## 2. Assessment of the host's reading

**Pairing adjustment — supported within the tested comparison.** Served minus ablated changes sign across phases. Both overall intervals and both eight-or-more-match intervals include zero. The evidence does not establish equivalence (`ablation.json:104–110,286–292,470–476`, and the confirmation `n>=8` block).

**Reconciliation — correct mathematical conclusion, inaccurate premise.** For a complete match, let \(x\) and \(y\) be the two forecasts' probabilities assigned to the outcome that occurred. The loss difference is

\[
L_{\rm served}-L_{\rm reconciled}
=\log\left(\frac{x+y}{2\sqrt{xy}}\right)\geq 0.
\]

Equality holds when the directions agree. For a one-sided match, the reconciliation fallback leaves the prediction unchanged. Its difference is exactly zero.

Thus non-negativity is guaranteed for the overall score and every whole-event resample here. Strict positivity and the size of the gap depend on observed disagreements. The host's assertion that each match is scored twice is false, but its conclusion survives the correction.

The reproduced differences are **0.0009203 and 0.0007822**. Among complete matches alone, they are approximately 0.0009713 and 0.0008303. This is the measurable penalty under symmetric scoring. It provides no independent evidence that reconciliation improves the directional headline decision.

**Two-row — numerically supported, inferentially fragile.** It has the lowest point loss in both phases. The reported intervals against both pooled-row and constant exclude zero. The exact upper endpoints against pooled-row are −0.00001395 and −0.00012484 (`ablation.json:139–145,505–511`).

Two qualifications matter.

- The script omits ablated versus constant and ablated versus pooled-row from its eleven comparisons (`ablation.py:44–48`). My additional 100,000-event-resample calculation found both differences crossed zero in both phases. The uniqueness claim survives that check.
- The two-row advantage over pooled-row partly arises from repairing directional disagreement. Section 5 quantifies this.

The host correctly identifies multiplicity, retrospective reuse and inconclusive comparisons against served. The results justify continued evaluation of two-row, with insufficient evidence to select it.

**Calls — mostly supported.** The named leader changes reproduce. The leader follow-ups range from zero to 137, and 18 of 24 method-origin entries have fewer than six matches.

The description understates one informative disagreement. On August 17, Aluren went 80/137 and Dimir Tempo 50/111. On August 24, Dimir Delver had no follow-up and Dimir Tempo went 29/55 (`ablation.json:1163–1191,1257–1285`). One substantial disagreement and one unobservable comparison cannot establish a better selection policy. The records also reflect different realized opponents and pilots.

## 3. Finding statuses

| Finding | Status | Severity | Change |
|---|---|---|---|
| MR-DRTE/METH-009 | Supported in part, unresolved | Not independently major | Unchanged |
| MR-DRTE/METH-013 | Supported | Major | Unchanged |

**METH-009.** The direct ablation and pooled comparison provide more relevant evidence than the earlier correlation. Neither demonstrates incremental benefit or establishes that the pairing layer is dispensable. Served minus pooled-row was +0.007323 in development and −0.000863 in confirmation, with both intervals crossing zero. The headline's field-standardized decision remains unevaluated.

**METH-013.** The inconsistency is a genuine probability-coherence defect under the shared decisive-match target. The existing published-page measurement found 625 of 3,570 eligible pairs disagreeing by over ten percentage points and changes to both published leaders (review record:1589–1595). The present analysis adds two performance-leader changes across six historical origins. Its mechanically favorable loss comparison reinforces the coherence concern without validating a particular remedy.

## 4. What remains unknown and the cheapest decision evidence

This comparison cannot establish superior future deck selection, field-standardized headline accuracy, floor quality, uncertainty calibration, or equivalent predictive performance. It also cannot separate the value of opponent strength from the value of pairing-specific deviations.

I recommend two bounded steps.

1. **Reuse the existing frozen cells.** Compare reconciled served, reconciled pooled-row, two-row, and a reciprocal strength model with a shrunk head-to-head residual. Hold coverage and eligibility fixed. Report complete-direction and one-sided cases separately, event concentration, leave-one-event-out sensitivity, and predictions for actual leader disagreements. This isolates the contribution of reciprocity, opponent strength and pairing-specific information.
2. **Freeze the decision rule before fresh outcomes.** Specify an acceptable loss difference, a headline decision criterion and minimum follow-up coverage. Evaluate untouched chronological origins with aligned taxonomy and event-level uncertainty. Compare candidate calls against a common target field where support permits. Report abstentions where that comparison is unsupported.

If reciprocal probabilities are a product requirement, the current served representation already fails it. That decision can be taken independently of a predictive superiority test. The choice between reconciliation and strength-only replacement requires the second step.

## 5. Additional findings

**Approximately half of two-row's advantage over pooled-row is obtainable mechanically.**

I added an in-memory comparator that averages pooled-row with the complement of its reverse wherever available, preserving pooled-row otherwise.

| Log loss | Development | Confirmation |
|---|---:|---:|
| Pooled-row | 0.689407 | 0.690513 |
| Reconciled pooled-row | 0.687675 | 0.689260 |
| Two-row | 0.686077 | 0.687989 |

Reconciliation alone accounts for **52% and 50%** of the observed improvement. With 100,000 paired event resamples, the remaining two-row minus reconciled-pooled differences were:

- Development −0.001598 [−0.005541, +0.001588]
- Confirmation −0.001271 [−0.003872, +0.001229]

This weakens the case for specifically choosing the log-odds combination.

**Two-row cannot express matchup-dependent ranking reversals.** Its probability is strictly increasing in the subject's pooled strength for every fixed opponent (`ablation.py:122–124`). Under a shared field, its performance ordering therefore follows pooled strength. Changes in the target field can change predicted performance but cannot reorder those strengths.

Pooled-row's structural mirror treatment can change the ordering. On August 17, Aluren's underlying pooled rate was 0.56878 versus 0.56818 for 4c (no Green) Reanimator. Their different mirror shares reversed the published-style weighted values to 0.5663 and 0.5676 respectively (`ablation.json:1134–1152`). The latter deck had only seven selected matches.

That distinction matters for METH-009. A strength-only replacement would remove a substantive capability of the headline, even if its average match loss proved competitive.

## Changes and verification

- **Project code, review record, benchmark artifacts and data:** unchanged. No commit.
- **Verification:** exact JSON reproduction, six snapshot checks, selected-match reconstruction, directional coverage audit and additional in-memory bootstrap comparisons completed.
- **Incidental files:** the initial PATH-resolved `peeragent inbox` command produced two ignored failure logs under `.peeragent/runs/` (`20261222T025851.365518000Z-31651-codex.log` and `20261222T025901.972943000Z-31671-codex.log`). Subsequent inbox checks used the installed 0.11.1 executable successfully. No analysis files were created.
- **Blockers:** none for this assessment. The local operations status independently reports a stale refresh, unavailable legality monitoring and pending release checks. No refresh or network call was performed.