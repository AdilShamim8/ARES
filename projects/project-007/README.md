# Project 007 — Statistical power analysis

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p007.py` (seed 707).

## The question

What n does a question need before anyone recruits a single unit?

## Learning objectives

1. Assemble the four-ingredient power plan (effect from the graded literature, alpha, target power, design).
2. Verify the planning formula against a Monte-Carlo simulation of the actual test.
3. Internalize the economics: an underpowered study is an expensive non-answer, not a cheap study.

## Prerequisites

Lab 03 (the measured power curve), CM-06, Academy Day 24.

## The executed results (2026-12-17)

Plan: d = 0.5 (the literature-graded consequential threshold), α = 0.05, power target 0.80, two-arm normal endpoint → **n = 63 per arm** (z-approx). Formula vs 2,000-rep Monte-Carlo:

| n/arm | Formula | Simulated | Gap |
|---|---|---|---|
| 16 | 0.293 | 0.281 | 0.012 |
| 32 | 0.516 | 0.519 | 0.003 |
| **63** | **0.801** | **0.808** | 0.007 |
| 100 | 0.942 | 0.940 | 0.002 |
| 200 | 0.999 | 0.998 | 0.001 |

The same true effect (d = 0.5) at n = 16 is detected **28.1%** of the time — the underpowered study returns "not significant" ~72% of the time *regardless of the truth*.

## Interpretation

The formula and the simulation agree within Monte-Carlo noise at every n, so the planner is verified. The methodological note this project records: the **first draft of the formula computed the wrong tail** (an inverted sign in the erf argument) — and the Monte-Carlo check caught it immediately (gaps of 0.4–1.0), which is exactly why a plan is verified against simulation before it is trusted. The n=16 vs n=63 contrast is the economics: units below the powered threshold buy noise-shaped conclusions.

## Limitations

Normal endpoint with known sigma (t vs z differences at small n); z-threshold 1.96 in both formula and simulation (slightly optimistic at n < 30); single effect size — the curve, not a point, is the planner.

## Extension exercises

1. Replace the z-threshold with the exact t critical value: where does the optimism shrink?
2. Plot the full curve (n from 10 to 200) and mark 63.
3. Compute the plan for d = 0.3: what happens to n, and why do small effects cost quadratically?

## References

- Lab 03 (repository) — the same curve, browser-measured.
- Academy Day 24 (repository) — the four-ingredient recipe.
