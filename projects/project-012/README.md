# Project 012 — Confounding and Simpson's paradox

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p012.py` (seed 2026).

## The question

How does a third variable manufacture an effect that adjustment removes — and how can aggregation reverse every stratum's sign?

## Learning objectives

1. Construct a ghost effect from scratch (confounder creates it; stratification removes it).
2. Construct a Simpson reversal from scratch (aggregation flips the within-stratum sign).
3. State the aggregation rule: pooling mixes populations into numbers neither population owns.

## Prerequisites

Academy Lab 04 (the ghost effect, browser-executed), CM-02/CM-08 (bias taxonomy, DAGs).

## The executed results (2026-12-17)

**Part A — the ghost effect** (synthetic world, true effect = 0.0):

| Estimate | Value |
|---|---|
| Naive (unadjusted) | **0.814** |
| Stratified on Z quintiles | **0.077** |
| True effect | **0.0** |

**Part B — the Simpson reversal** (two synthetic hospitals; treatment truly benefits +0.25 within each):

| Comparison | Value |
|---|---|
| Aggregate (pooled treated − untreated) | **−0.120** |
| Within hospital A (severe, 85% treated) | **+0.305** |
| Within hospital B (mild, 10% treated) | **+0.197** |

## Interpretation

Part A: a null truth reads as an 0.8-unit effect until the backdoor closes — the same lesson as Lab 04's ghost (0.509 → 0.070). Part B: in both hospitals treatment genuinely helps; pooled, the treated pool is dominated by the severe hospital and the comparison reverses — the aggregate number belongs to neither hospital's population. The design notes carry the honest construction: treatment is severity-blind WITHIN each hospital; severity differs BETWEEN them — that between-difference is the confounder the aggregate cannot see.

## Limitations

Synthetic worlds (linear/monotone); quintile stratification (finer strata converge further); educational — never real-patient data.

## Extension exercises

1. Add a measured-vs-unmeasured split of the confounder in Part A: stratify on the measured half — how much ghost survives?
2. Grow the severity gap between the hospitals: how does the aggregate's magnitude scale?
3. Find a published aggregate comparison and write the two sentences that would test it for reversal.

## References

- Academy Lab 04 (repository) — the ghost effect measured.
- CM-08 (repository) — the DAG discipline that prevents both errors by construction.
