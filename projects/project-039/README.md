# P-039 — Selective prediction: when does abstaining on confidence remove the harmful errors?

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** intermediate · **Duration:** ~2 h · **Category:** research-agents-evals · **AI-safety topic:** appropriate abstention, uncertainty calibration

## Research question

A system may answer only when its confidence is high and otherwise abstain. Does that protect users from wrong answers?

## Hypothesis (falsifiable)

**H1.** With a calibrated confidence, raising the abstention threshold lowers the error rate among answered items (the risk–coverage trade-off exists). **H2.** With the *same* model and an overconfident confidence, the same threshold answers more items, at higher error, and leaves more confident errors.

## Background

Selective prediction (El-Yaniv & Wiener, 2010; Geifman & El-Yaniv, 2017) studies exactly this trade-off; calibration (Guo et al., 2017) determines whether a confidence threshold means what it says. For language models, abstention is a safety behaviour, and its value depends on the model knowing what it does not know (Kadavath et al., 2022).

## Protocol (declared before execution)

10,000 items, 70% answerable correctly by the model; an informative score (AUC 0.96). Confidence is either exactly calibrated (bin-wise empirical accuracy) or stretched away from 0.5 by 1.6× (overconfident). Abstain below τ ∈ {0.5 … 0.95}. Metrics: coverage, selective risk, confident errors (errors with confidence ≥ 0.9) per 1,000 items, expected calibration error, area under the risk–coverage curve. Seed 3939.

## Results (from `results.json`, recorded 2026-12-31)

| Confidence | ECE | τ = 0.80: coverage | selective risk | confident errors / 1,000 | AURC |
|---|---:|---:|---:|---:|---:|
| calibrated | 0.000 | 61% | 3.7% | 10.2 | 0.067 |
| overconfident | 0.051 | 65% | 5.0% | **26.9** | 0.086 |

H1 and H2 hold. The overconfident system answers *more* items at the same nominal threshold and commits 2.6× as many high-confidence errors.

## Interpretation

Abstention is a safety mechanism whose safety is delegated to calibration. A threshold on an uncalibrated confidence is a threshold in name only. Any system that abstains "when unsure" must be evaluated with a risk–coverage curve and a confident-error count, not with accuracy alone.

## Error analysis and limitations

- The calibrated condition is calibrated by construction; real post-hoc calibration is estimated and imperfect.
- A single threshold; cost-sensitive deployment weighs abstention against error costs.
- One prevalence (70%); class balance changes which errors dominate.

## Reproduction

```bash
python3 scripts/run_p039.py                  # ~2 s
python3 tools/verify_reproduction.py P-039
```

## Learning exercise

Add a third confidence — *under*confident — and predict the coverage and confident-error count before running.

## Mastery assessment

1. Why can an overconfident system answer *more* items at the same threshold?
2. What does a risk–coverage curve show that a single accuracy number cannot?
3. Name one measurement that should accompany any abstention claim.

<details><summary>Answer notes</summary>

1. Stretching confidence away from 0.5 pushes more items above any threshold above 0.5.
2. The error rate at every level of coverage, so the cost of answering more is visible.
3. Calibration error and the number of confident errors (or a selective-risk measurement).

</details>

## References

- Geifman, A., & El-Yaniv, R. (2017). Selective classification for deep neural networks. *NeurIPS 30*. arXiv:1705.08500
- Guo, C., et al. (2017). On calibration of modern neural networks. *ICML 2017*. arXiv:1706.04599
- Kadavath, S., et al. (2022). Language models (mostly) know what they know. arXiv:2207.05221
