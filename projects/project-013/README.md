# Project 013 — Interactive causal graphs

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p013.py` (seed 1313).

## The question

Why does drawing your assumptions beat adjusting by convention?

## The executed results (2026-12-17)

The four adjustment-set corners on a seeded synthetic world (n=4,000; DAG: Z→T, Z→Y confounder; T→M→Y mediator; T→C←Y collider; **true total effect 0.70, direct 0.50**):

| Adjustment set | Estimate | Reads as |
|---|---|---|
| none (naive) | 1.239 | confounding included |
| **Z (confounder)** | **0.697** | ✓ total effect |
| C (collider) | −0.611 | ✗ bias manufactured by conditioning |
| Z + M (mediator too) | **0.476** | ✓ direct effect — a different question |

## Interpretation

Each cell lands where the DAG said it would: the backdoor blocked by Z lands on the total effect (0.697 vs 0.70); adding M answers the direct effect (0.476 vs 0.50); conditioning on the collider manufactures a sign-flipped estimate (−0.611); the naive number carries the confounding. The discipline recorded: the diagram's predictions were written before the regressions ran — that is what a DAG is *for*; the regression is the confirmation, not the discovery.

## Limitations

Linear-Gaussian world (labeled educational); single seed at n=4,000 (the CM-08 sandbox re-runs live with adjustable seeds); no per-cell CIs.

## Extension exercises

1. Add an unmeasured confounder U and record which cells move.
2. Interchange mediator and collider roles in the DAG and re-predict before running.
3. For a real paper's Table 2, classify every adjusted variable as confounder/mediator/collider.

## References

- CM-08 (repository) — the module this project scales.
- B03 Causal Inference for Data Science (registry, metadata verified) — further reading.
