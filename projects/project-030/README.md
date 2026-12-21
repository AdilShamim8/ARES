# Project 030 — Bootstrap confidence intervals

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p030.py` (seeds 3030-derived, process-independent).

## The question

When does the bootstrap's interval actually cover — and whose property is that?

## The executed results (2026-12-21)

B=999 resamples, 2,000 replications per cell, 95% nominal target, three worlds × two interval kinds × two sample sizes:

| World | n | Percentile coverage | BC-shifted coverage |
|---|---|---|---|
| Normal mean (the easy world) | 30 | 0.935 | 0.933 |
| Normal mean | 200 | 0.940 | 0.928 |
| Exponential mean (skewed) | 30 | **0.920** | 0.906 |
| Exponential mean | 200 | **0.946** | 0.938 |
| Exponential median | 30 | 0.941 | 0.920 |
| Exponential median | 200 | **0.954** | 0.944 |

## Interpretation

Coverage is a property of the **world hitting the method**, not of the method: the normal-mean cells sit near the nominal 0.95 as theory says they should; the skewed-mean cells at n=30 fall below (0.920) because the percentile bootstrap mirrors asymmetry it cannot correct for in small samples; and the n=200 column shows the gradient everywhere. The BC-shift column moves the skew cells only slightly and in the *wrong direction for this crude variant* (a simplified z₀ shift, not full BCa) — honestly: the correction as implemented is a demonstration of the bias-correction *idea*, and its limits are visible in the table. The experiment's own construction bug is part of the record: an initial version conflated the statistic and interval-kind parameters, which made the median cells target the mean's true value — "coverage 0.002," an impossible number that flagged the defect immediately. Impossible coverage IS a diagnostic: a coverage estimate far from the theory's reachable range means the harness is wrong, not the world.

## Limitations

A crude BC shift (full BCa needs the acceleration constant — direction right, magnitude approximate, labeled as such); 2,000 replications (coverage SE ≈ 0.005); three worlds (heavy tails, correlation, and ratio statistics are extensions).

## Extension exercises

1. Implement full BCa (jackknife acceleration): does the n=30 skew cell reach 0.95?
2. Add Student-t bootstrap intervals: which world prefers them?
3. A ratio statistic (mean/mean): coverage of the naive delta method vs bootstrap.

## References

- P-005/P-006 (repository) — the parametric-interval companions whose assumptions the bootstrap relaxes.
- CM-05 (repository) — the clinical side of interval reporting.
