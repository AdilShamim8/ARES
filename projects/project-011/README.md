# Project 011 — Survival analysis

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p011.py` (seed 1111).

## The question

How do you compare time-to-event under censoring — and keep the tail honest?

## Learning objectives

1. Compute Kaplan–Meier medians and the numbers at risk at declared times.
2. Run the log-rank comparison and read its p correctly.
3. Demonstrate what the log-rank cannot say: the hazards' shape.

## Prerequisites

CM-06 (toolbox), FDA lesson 61 (SEER context — where such data actually lives).

## The executed results (2026-12-17)

Synthetic two-arm world: exponential times (target medians 11 vs 8 months), n=250/arm, administrative censoring 6–24 months plus 30% loss-to-follow-up.

| Quantity | Intervention | Control |
|---|---|---|
| KM median | **18.5 mo** | **9.9 mo** |
| At risk at 6 mo | 169 | 150 |
| At risk at 12 mo | 86 | 48 |
| At risk at 18 mo | 25 | 17 |
| At risk at 24 mo | 0 | 0 |

**Log-rank: χ² = 10.01, p = 0.0016.** The PH-violating arm (deliberately constructed crossing hazards): p = 0.0005 — a *smaller* p summarizing a world where a single hazard-ratio summary would mislead (the comparison's shape, not just its size, differs).

## Interpretation

The medians carry their numbers-at-risk because the tail beyond the last handful of observations is not evidence (25 and 17 at 18 months; 0 and 0 at 24 — the curve ends where knowing ends). The log-rank p summarizes the whole comparison into one surprise number; the PH-violating arm shows the p's blind spot — two worlds with different hazard *shapes* can share a p, which is why the curves are the report, not just the test.

## Limitations

Exponential times (Weibull shapes differ); administrative + independent censoring (informative censoring is CM-04's MNAR-in-time territory); educational synthetic data throughout.

## Extension exercises

1. Compute the Greenwood SE for the median and carry it through the report.
2. Fit a Cox-style hazard ratio on the main world and on the PH-violating world — where does the single number mislead?
3. Add a third arm with a cure-fracture pattern and describe what the log-rank cannot distinguish.

## References

- CM-06 (repository) — the toolbox this project exercises.
- FDA lesson 61 (repository) — SEER, the registry context for real survival data.
- B02 Biostatistics with Python (registry, ToC reviewed) — further reading.
