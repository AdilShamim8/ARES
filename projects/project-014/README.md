# Project 014 — Propensity score matching

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p014.py` (seed 31415).

## The question

How does one score per person buy balance — and what does it never see?

## Learning objectives

1. Fit a propensity score (logistic via Newton–Raphson) and match 1:1 on the logit with a caliper.
2. Report the balance table (SMD before → after) BEFORE reading any effect estimate.
3. Read the matched ATT against a known truth, and state what the machinery never sees (unmeasured confounding).

## Prerequisites

CM-08 (the DAG logic), CM-09 (the PS machinery's home module), FDA lesson 73 (the bias checklist).

## The executed results (2026-12-17)

Synthetic observational world (N=2,000; confounders X1 continuous + X2 binary; **true ATT = 0.80 by construction**; no unmeasured confounding — built in):

| Quantity | Value |
|---|---|
| Naive difference | **1.510** (confounding: truth 0.80) |
| Matched pairs (1:1, caliper 0.2 on logit) | **599** |
| SMD X1 — before → after | **0.925 → 0.026** |
| SMD X2 — before → after | **0.371 → −0.021** |
| **Matched ATT** | **0.856** vs truth 0.80 |

## Interpretation

The balance rows come first — that is the discipline: an effect estimate is only readable after the covariate distributions are shown to overlap (both |SMD| < 0.10 after matching here). The naive gap of 1.51 → matched 0.856 is the confounding the machinery removed; the residual distance from 0.80 is the matched set's sampling noise (599 pairs). What the score never sees: any unmeasured confounder — absent here *by construction*, which is precisely the assumption a real study must argue rather than inherit.

## Limitations

Greedy 1:1 matching (optimal matching exists; caliper fixed at 0.2 on the logit); binary exposure, continuous outcome; unmeasured-confounding sensitivity is the stated extension.

## Extension exercises

1. Rerun with 5:1 matching and a tighter caliper — how do the balance rows, pair count, and ATT move?
2. Add an unmeasured confounder (Z→T, Z→Y with stated strengths): how far does the matched ATT drift from 0.80?
3. Compute the matched SE (bootstrap the pairs) and carry it into the report.

## References

- CM-09 (repository) — the module this project extends.
- FDA lesson 73 (repository) — the bias checklist this machinery operationalizes.
- B03 Causal Inference for Data Science (registry, metadata verified) — further reading.
