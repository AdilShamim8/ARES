# Project 026 — Baseline comparison

**Status: executed and verified (2026-12-20).** Results in `results.json`; reproduction: `python3 scripts/run_p026.py` (seed 2626).

## The question

Is the model actually better than the trivial baseline — tested the way that question must be asked?

## The executed results (2026-12-20)

Synthetic imbalanced binary world (70/30), a fitted logistic model vs the majority-class baseline, **on the same test items** (paired, discordant-pair exact sign test):

| Cell | Model | Majority baseline | Gain | Discordant pairs | Exact sign p |
|---|---|---|---|---|---|
| **Weak signal (0.5 sd)** | 0.715 | 0.713 | **0.1pp** | 22–20 | **0.8776** |
| **Strong signal (1.5 sd)** | 0.791 | 0.687 | **10.4pp** | 256–100 | **< 10⁻⁶** |

Coin ceiling on a balanced world: **0.471** (a coin scores ~0.5 — accuracy means nothing without the class base rate).

## Interpretation

Two cells, two lessons. The **weak-signal** cell is the field's most common hidden reality: 0.715 vs 0.713 "looks like a win," and the paired test demolishes it — 22 vs 20 discordant pairs, p = 0.8776 — the model is statistically indistinguishable from "always predict the majority class." Publishing that model without the baseline row is how "our approach achieves 71.5%" becomes noise wearing decimal places. The **strong-signal** cell shows the same machinery confirming a real gain: 10.4pp with 256–100 discordant pairs, p < 10⁻⁶. The pairing is the point: both models answered the *same items*, so the comparison is exact; two accuracies from different test sets cannot make that claim.

## Limitations

One predictor, one world (ROC/AUC comparisons and cost-sensitive baselines are extensions); majority baseline only (the trivial set also includes predict-the-mean/prior); synthetic labels.

## Extension exercises

1. Add predict-the-prior with probability output and compare Brier scores instead of accuracy.
2. Plot the improvement-vs-signal curve: where does the paired p cross 0.05?
3. Add a cost-sensitive baseline (always majority, but the class costs are 1:9): which comparison changes?

## References

- P-021/P-022 (repository) — the probability-trust and shift companions.
- CM-06 (repository) — the paired-comparison machinery.
