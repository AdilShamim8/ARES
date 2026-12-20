# Project 023 — Shortcut learning

**Status: executed and verified (2026-12-20).** Results in `results.json`; reproduction: `python3 scripts/run_p023.py` (seeds 2323–2344).

## The question

What does a model learn when a spurious feature is *more reliable* than the real one?

## The executed results (2026-12-20)

Synthetic world (8 features): feature 0 = the real, noisy signal; feature 7 = a watermark correlated with the label 90% of the time in training, **absent at deployment**.

| Model | Watermark world (train-like) | **Deployment world (no watermark)** |
|---|---|---|
| Shortcut-available | 0.992 | **0.735** |
| Shortcut-removed (honest) | 0.950 | **0.941** |

Feature weights (the confession): the shortcut model's watermark weight is **10.77** vs its real-signal weight **4.73**; the honest model's real-signal weight is 3.29.

## Interpretation

The shortcut model scores 0.992 where the watermark exists and collapses 25.7pp where it does not — a deployment drop no in-distribution test predicts, because the test set contains the same watermark. Its weight vector confesses the mechanism: the learner took the reliable-but-wrong feature over the noisy-but-real one, because reliability beats signal when you let it. The honest model barely moves across worlds (0.950 vs 0.941). The practical corollary: shortcut detection requires *removing or varying the suspect feature* and re-measuring — an accuracy audit alone just returns 0.992 and congratulates the model.

## Limitations

Synthetic single-shortcut world (real shortcuts compound: background, watermark, font, site); a logistic learner (deep networks find subtler shortcuts — the lesson transfers, the demonstration is toy); no mitigation applied (group-balanced training and shortcut removal are the extensions).

## Extension exercises

1. Break the correlation to 70%: where does the equilibrium between shortcut and signal sit?
2. Apply group-balanced training (watermark balanced across labels): how much of the 25.7pp drop is recovered?
3. Design a two-shortcut world where the shortcuts disagree: which does the model take?

## References

- Academy Day 22 (repository) — validity: what the test set does and does not license.
- P-022 (repository) — the companion: the world moving under the model.
- P-004 (repository) — dataset audits that find such corruptions before training.
