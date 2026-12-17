# Project 005 — Sampling and uncertainty

**Status: executed and verified (2026-12-17).** Results in `results.json`; run the experiment with `python3 ../../scripts/run_p005.py`-equivalent (the script lives at `scripts/run_p005.py` for the CI path).

## The question

How does sampling noise scale with n, what does an estimate's interval actually promise, and what does it never promise?

## Learning objectives

1. Compute and interpret a standard error, empirically and theoretically.
2. Observe the √n law (quadruple n → halve the SE) rather than merely trust it.
3. Interpret coverage as a repeat-performance contract.
4. State what uncertainty the interval does not carry (bias — a different axis).

## Prerequisites

Academy Day 5 (the leakage/validity family), Lab 01, or CM-05. Basic Python.

## Method

A synthetic population (μ=100, σ=15, N=100,000, seed 20251205 — **labeled educational, not real data**) is sampled 200 times at each n ∈ {25, 50, 100, 400}. Per n: the empirical SE of the 200 means, the theoretical σ/√n, their ratio, and the fraction of the 200 95% intervals containing the true μ.

## The executed results (2026-12-17)

| n | empirical SE | theory σ/√n | ratio | 95% coverage |
|---|---|---|---|---|
| 25 | 2.933 | 2.992 | 0.98 | 0.97 |
| 50 | 2.091 | 2.116 | 0.988 | 0.96 |
| 100 | 1.525 | 1.496 | 1.019 | 0.935 |
| 400 | 0.787 | 0.748 | 1.052 | 0.94 |

The √n law measured: SE(25)/SE(100) = 1.923, SE(100)/SE(400) = 1.938 — against the theory's 2.000 (residual = the sampling noise in the ratios themselves, 200 draws). Coverage 0.935–0.970 is a binomial draw around 0.95 at 200 reps.

## Interpretation

The empirical SE sits on the theoretical curve at every n (ratios 0.98–1.05). The interval's "95%" is the long-run catch rate — the table counts it. And the axis the table does not show: bias. The tightest interval around a biased estimator is precisely wrong (Lab 04's ghost effect: 0.509 unadjusted vs 0.070 truth) — n shrinks noise and never bias.

## Limitations

Synthetic normal population (heavy tails change SE stability, not the law); with-replacement sampling; educational — never presented as real-data performance.

## Extension exercises

1. Repeat with a lognormal population: which cells of the table move, which do not, and why?
2. Draw the 200 intervals per n (a CI plot) — count the misses visually, then compare to the table.
3. Replace the mean with the median: derive the SE (asymptotic) and re-run.

## References

- Academy Lab 01 (the same machinery, browser-executed) — repository.
- CM-05 (the module this project extends) — repository.
- B08 Practical Statistics for Data Scientists (registry, metadata verified) — further reading.
