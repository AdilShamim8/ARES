# P-043 — Label noise and the metric that hides it

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** intermediate · **Duration:** ~1.5 h · **Category:** research-agents-evals

## Research question

Test labels are imperfect. Which common classification metric reveals the damage — and which one can reward a model for finding *fewer* positives as the labels get worse?

## Hypothesis (falsifiable)

**H1.** For a competent model, hiding positives in the test labels barely changes accuracy while F1 and kappa fall markedly. **H2.** For a model with sensitivity below 0.5, the same corruption makes measured accuracy *rise* while kappa falls. **H3.** Symmetric noise drags every metric toward chance.

## Background

Label noise in evaluation sets is the norm rather than the exception (Northcutt, Athalye & Mueller, 2021, found test-set errors in popular ML benchmarks). Metric choice decides whether noise is visible: accuracy on an imbalanced task is dominated by the majority class.

## Protocol (declared before execution)

5% prevalence; two fixed models — competent (sensitivity 0.80, specificity 0.90) and conservative (0.40, 0.97); 10,000 items per cell, 200 repetitions. Labels are corrupted either symmetrically (a fraction of all labels flipped) or asymmetrically (positives relabelled negative). Metrics are computed against the corrupted labels — what a practitioner would see. Seed 4343.

## Results (from `results.json`, recorded 2026-12-31)

Asymmetric noise, 30% of positives hidden:

| Model | Accuracy | Balanced accuracy | F1 | Kappa |
|---|---|---|---|---|
| competent (0 → 30%) | 0.895 → **0.886** | 0.849 → 0.845 | 0.432 → **0.330** | 0.388 → **0.290** |
| conservative (0 → 30%) | 0.941 → **0.944 (rises)** | — | — | 0.374 → **0.307** |

Symmetric 30% noise (competent): accuracy 0.658, kappa 0.073 — near chance.

H1–H3 hold. The pre-registered expectation that accuracy *always* rises under asymmetric noise was wrong: it rises only when sensitivity is below 0.5. For a good model accuracy merely hides most of the damage.

## Interpretation

Accuracy on an imbalanced task with imperfect labels can be flat or even improved by a corruption that a chance-corrected metric registers immediately. Report kappa or balanced accuracy alongside accuracy whenever positives are rare or labels are noisy.

## Error analysis and limitations

- Synthetic, classifier-free labels; real noise correlates with features and difficulty.
- One prevalence (5%); the direction of the accuracy artefact depends on it.
- Metrics are computed against corrupted labels by design; the model's true performance is unchanged by relabelling.

## Reproduction

```bash
python3 scripts/run_p043.py                  # ~15 s
python3 tools/verify_reproduction.py P-043
```

## Learning exercise

Set prevalence to 50% and predict whether the conservative model's accuracy still rises under hidden positives before running.

## Mastery assessment

1. Why does hiding positives raise a conservative model's accuracy but lower a competent one's?
2. What does kappa correct for that accuracy does not?
3. Name one benchmark-hygiene practice this experiment motivates.

<details><summary>Answer notes</summary>

1. Hidden positives that the model missed become true negatives (helping accuracy); for a conservative model most positives were missed, so the help dominates.
2. Agreement expected by chance given the marginals.
3. Auditing test labels for a sample of items, especially the positives, before reporting accuracy.

</details>

## References

- Northcutt, C., Athalye, A., & Mueller, J. (2021). Pervasive label errors in test sets destabilize machine learning benchmarks. *NeurIPS Datasets and Benchmarks*. arXiv:2103.14749
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement* 20(1), 37–46.
