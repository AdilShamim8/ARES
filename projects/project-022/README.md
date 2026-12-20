# Project 022 — Distribution shift

**Status: executed and verified (2026-12-20).** Results in `results.json`; reproduction: `python3 scripts/run_p022.py` (seed 2222).

## The question

What happens to a classifier when the world it scores changes under it — and why doesn't the test set tell you?

## The executed results (2026-12-20)

One logistic model, trained on one synthetic world (N=3,000; p(y|x) = sigmoid(1.2x₁ + 0.8x₂)), evaluated on three:

| Evaluation world | Accuracy | Mean confidence on true class |
|---|---|---|
| A — in-distribution holdout | **0.747** | 0.641 |
| B — covariate shift (x₁ +1.5 sd) | **0.815** | 0.737 |
| C — label shift (base rate 0.5 → 0.85) | **0.740** | 0.658 |

## Interpretation

The counterintuitive row is B: accuracy *rose* under covariate shift (the inputs moved to a region where the classes separate more), which is exactly why shift cannot be diagnosed by a threshold metric — the model is now answering in a region with **no training support**, so its confidence numbers (0.737) are extrapolations, not measurements. Under label shift (C), the base rate changed and the same p(y|x) produces a different operating point: accuracy barely moved while the confusion structure silently changed. Both worlds are invisible to "test-set accuracy" culture because the test set is the thing that moved. Monitoring inputs (not just outputs) is the operational lesson.

## Limitations

Synthetic logistic world (educational); no importance-reweighting applied (the standard fix, and the extension); one shift magnitude per type.

## Extension exercises

1. Apply importance weighting for covariate shift (density-ratio via the x₁ distributions): where do B's numbers move?
2. Sweep the shift magnitude from 0 to 3 sd and plot accuracy AND confidence.
3. For label shift, re-estimate the base rate (the confusion-matrix approach) and re-threshold.

## References

- Academy Day 22 (repository) — validity's scope conditions.
- P-021 (repository) — calibration, the probability-trust companion.
- B08 Practical Statistics for Data Scientists (registry, metadata verified) — further reading.
