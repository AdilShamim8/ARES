# Project 021 — Model calibration

**Status: executed and verified (2026-12-20).** Results in `results.json`; reproduction: `python3 scripts/run_p021.py` (seeds 2121, 2156).

## The question

When can a model's probabilities be trusted as probabilities?

## The executed results (2026-12-20)

Two synthetic classifiers on the same outcomes (N=4,000; the "overconfident" one pushes probabilities toward extremes):

| Model | Threshold accuracy | **ECE** | Brier |
|---|---|---|---|
| Overconfident | **0.695** | **0.156** | 0.222 |
| Temperature-corrected | **0.693** | **0.022** | 0.198 |

The reliability-diagram rows (10 equal-width bins: mean confidence vs observed accuracy per bin) are in `results.json` — the overconfident model's high-confidence bins systematically overstate observed accuracy.

## Interpretation

The two models are nearly identical in accuracy (0.695 vs 0.693) and worlds apart in calibration (ECE 0.156 vs 0.022): the overconfident model's probabilities cannot be used as probabilities. That is the lesson: accuracy alone does not license downstream probability use — risk thresholds, expected-value decisions, and ensembling all consume *calibrated* probabilities, and a threshold-accuracy metric never checks that. Reliability diagrams make the gap visible bin by bin.

## Limitations

Synthetic binomial world (educational); equal-width bins (equal-mass is the robust extension); the corrected model is constructed honest rather than re-fit — fitting a temperature parameter is the stated extension.

## Extension exercises

1. Fit a temperature parameter on a held-out half and re-measure ECE.
2. Re-bin by equal mass (10 equal-count bins) — where do the two ECEs move?
3. Add a third model that is *under*confident: which decision errors does that direction cause?

## References

- Academy Day 44 (repository) — the ML map.
- B08 Practical Statistics for Data Scientists (registry, metadata verified) — further reading.
