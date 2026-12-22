## Errors found

- **Interval fidelity.** `run_real.py` uses 2,000 posterior draws. Publication uses 10,000. All 92 parent rows reproduce exactly for point estimates, eligibility, worst opponent, cell counts, wins, priors and shares. All 92 performance intervals differ, by up to 0.00318 per endpoint. The embedded 10,000-draw production projection reproduces the published intervals exactly. This difference is too small to explain the substantial undercoverage.
- **Match population.** Production uses stored `decks.archetype` labels and rejects ambiguous player names. `worker.py` rewrites 84,534 matches, including all 84,523 accepted decisive nonmirror matches and 11 excluded matches. No accepted result is missed. `gradient.py` counts 84,688 joined observations because it lacks the ambiguity guard. Using production eligibility changes the fitted slope from 0.06557 to 0.06602. No material result leakage found.
- **Unbiasedness.** The claim is incorrect. Under the gradient, mean signed errors are +0.00582 ± 0.00156 below 100 matches and −0.00573 ± 0.00054 above 1,000. Pooled near-zero bias does not establish individual-deck unbiasedness.
- **Deciding-cell terminology.** `aggregate.py` removes insufficiently observed opponents before computing the minimum. This differs from requiring the existing worst opponent to have evidence. Its `decide_n0` diagnostic also incorrectly uses the unrestricted minimum for the combined rule. The reported current-rule percentages survive checking actual named opponents.

## Numbers reproduced

Independently rescored all 97 replicates, reran the gradient fit, rebuilt the event bootstrap and compared the real projection with the generated page.

| Quantity | No gradient | Gradient |
|---|---:|---:|
| Performance optimism | 0.05767 | 0.04975 |
| Performance regret | 0.03114 | 0.04029 |
| Performance regret, 200+ | 0.02188 | 0.01870 |
| Selected interval coverage | 12.5% | 34.4% |
| Current floor regret | 0.05319 | 0.07247 |
| Five-match floor regret | 0.07868 | 0.10471 |
| Current floor deciding cell empty | 84.4% | 75.0% |
| Named opponent actually worst | **0/32** | **0/32** |

The null median maximum is 0.58367. All reported gradient estimates and bootstrap intervals reproduce. Eligibility counts, performance tie-breaking, field-weighted truth including mirrors, and full nonmirror minimum truth check out.

Served minus pooled-row loss is +0.007323 development and −0.000863 confirmation. All eight reported event-bootstrap intervals reproduce. The pooled-row forecast is genuinely opponent-independent on the common scored grid.

## Overstatements and missing caveats

- **0.575 and a real edge — follows narrowly.** The maximum alone is unexceptional under the null, with 21/33 null maxima at least this high. It cannot establish whether Necro Storm has an edge. The whole observed dataset could contain distinguishing information.
- **Published intervals — supported conditionally.** Severe undercoverage occurs even under the null, including 71.7% coverage below 100 matches before selection. The estimator conditions on fitted priors and omits their estimation uncertainty. The generator also induces shared deck effects across cells. Holding truth's field fixed while retaining Dirichlet uncertainty generally adds interval width. This is a meaningful calibration failure under these generators, without establishing real-world coverage.
- **Performance selection — follows.** Both generators show substantial optimism and better-than-random performance. The 200-match threshold reduces regret by 0.00926 ± 0.00450 and 0.02159 ± 0.00626 respectively, using paired errors. The first is borderline. Neither optimality nor general applicability follows.
- **Floor versus random — follows.** Averaging over every eligible random choice gives paired advantages of 0.02958 ± 0.00545 and 0.02730 ± 0.00627. Advantages over the performance leader are 0.00509 ± 0.00685 and 0.00723 ± 0.00924. Similar observed results, with equivalence unresolved. Attribution of the first-pass reversal solely to approximation is unsupported because the generator and evaluation target also changed.
- **Cell thresholds — supported for the tested rule.** Five-match filtering increases paired regret by 0.02549 ± 0.00855 and 0.03224 ± 0.00822. Its winner has exactly one qualifying opponent in 28/32 and 29/32 runs. This supports the proposed mechanism. An exploratory restriction requiring the original named worst opponent to have five matches instead changes regret by only +0.00627 and +0.00175.
- **Resolving power — arithmetic correct, interpretation conditional.** The stated ranges reproduce from \(W(2.8\,SE/\delta)^2\). They assume independent additional events with similar size and dependence distributions. Accumulating matches within existing events offers no such guarantee. Confirmation has 7.21 effective events by weight concentration. These are approximate projections in scored-weight units.
- **Row baseline — follows narrowly.** Both pooled row-versus-constant intervals exclude zero, barely in confirmation. Equal-event confirmation crosses zero. Neither pooled served-versus-row interval establishes superiority or equivalence.
- **0.016 ceiling — rough scale only.** The quadratic approximation gives \(2(0.09)^2=0.0162\). Actual mean oracle gains over 50%, weighting opponents by field and candidates equally, are 0.0180 and 0.0197. The full generator includes deck-strength differences. Incremental gain over the row baseline is a different quantity.

## Replicate sufficiency

32 replicates support the large optimism, thin-deck undercoverage, floor-versus-random advantage and degradation from unrestricted opponent filtering within these generators. They provide weaker evidence for modest threshold differences, precise top-eight rates, tail quantiles, equivalence and mechanism attribution. A 50% proportion has roughly nine percentage points of Monte Carlo standard error. The two non-null scenarios reuse seeds.

## Finding statuses

| Finding | Status | Severity | Reason |
|---|---|---|---|
| METH-001 | Supported | **Major** | Thin-evidence preference persists. The chosen deck's estimated floor exceeds its true minimum by 0.203 and 0.166 on average, and the named opponent is never the actual worst in either scenario. Better-than-random deck selection does not resolve the reader's worst-pairing decision. Comparative harm remains unproved. |
| METH-002 | Supported in part | Major | Selection optimism and undercoverage are substantial across generators. The actual leader's bias remains unidentified. |
| METH-005 | Supported in part | Major | Expanded evaluation adds valid baselines. Confirmation remains inconclusive, and the standing protocol still lacks those comparisons. Development resolves some differences. |
| METH-006 | Supported | Major | Cell scoring cannot establish either call's decision quality. The simulation directly demonstrates divergence between deck selection and worst-opponent identification. |
| METH-008 | Supported | Major | The sealed population remains selected. Expanded retrospective scoring does not establish transportability. |

No repository changes remain. Verification completed without substantive blockers. A log generated by the older `peeragent inbox` executable was moved into the authorized scratch directory. Local operations status remains stale, with legality monitoring unavailable and nine pending release candidates.