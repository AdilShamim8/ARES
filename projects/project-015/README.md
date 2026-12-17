# Project 015 — Treatment-effect estimation

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p015.py` (seed 1515).

## The question

What do the three machines (matching / weighting / doubly-robust) recover on the same world — and when do they disagree honestly?

## The executed results (2026-12-17)

One seeded synthetic observational world (n=2,000; confounders X1+X2; **true constant effect 0.80**):

| Machine | Estimate |
|---|---|
| Naive difference | 1.426 (confounding carried) |
| **PS matching (ATT)** | **0.819** (609 pairs) |
| **IPW (ATE, stabilized)** | **0.707** |
| **AIPW (doubly robust)** | **0.748** |
| Truth | **0.80** |

**Estimand table** (written before the machinery is trusted): ATE — all 2,000 units, IPW, 0.707 · ATT — the 1,013 treated units, matching, 0.819 · ATU — n/a by construction (constant effect makes the three coincide; under heterogeneity they diverge — the estimand must be named BEFORE the machinery runs).

## Interpretation

All three machines close the measured confounding by different routes — paired comparability, population reweighting, model+augmentation — and all land near truth while the naive number carries the confounding. Their spread (0.707–0.819) is the honest disagreement of estimators with different variance structure and finite-sample behavior on the same world: reporting all three is the discipline; picking the flattering one is the sin.

## Limitations

Constant effect by construction (heterogeneity is the extension that separates the estimands); linear outcome models in AIPW; greedy 1:1 matching; single seed.

## Extension exercises

1. Make the effect heterogeneous (0.5 in one stratum, 1.1 in another): do ATE/ATT/ATU now diverge as predicted?
2. Bootstrap each machine for CIs: which is tightest?
3. Add an unmeasured confounder and record all three machines' drift.

## References

- CM-09 (repository) — the machines' home module.
- CM-07 (repository) — the estimand-first discipline.
