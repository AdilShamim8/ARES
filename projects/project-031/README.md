# Project 031 — Ablation studies

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p031.py` (seeds 3131-derived per cell).

## The question

What does an ablation table actually measure — and why do two reasonable ablation styles disagree?

## The executed results (2026-12-21)

Synthetic world: feature A = strong real signal (1.8 sd), B = weak real signal (0.5 sd), C = noise. Logistic learner, fixed seeds, identical test protocol:

| Cell | Accuracy |
|---|---|
| Noise floor (both signals off) | 0.508 |
| Full model (A+B) | 0.824 |
| Solo A | **0.837** |
| Solo B | 0.589 |
| Drop A (B only) | 0.577 |
| Drop B (A only) | 0.833 |

**The two currencies disagree:** A's leave-one-out delta = 0.247 · A's solo gain = 0.329 · sum of solo gains = 0.410 vs full gain 0.316 · **interaction term = −0.094**.

## Interpretation

The table's two reasonable ablation styles tell different stories about the *same* components: A's leave-one-out delta (0.247) is its value *when B is present*; its solo gain (0.329) is its value *alone*; neither equals A's "share" of the full gain (0.316). The negative interaction (−0.094) is the formal statement that component contributions are **not additive** — overlapping signal, shared noise fit, and learner saturation make attribution path-dependent. Two further honest observations from the cells: solo A (0.837) actually beats the full model (0.824) — B *costs* accuracy in this world when added to A (a real, measured redundancy penalty); and A's leave-one-out delta *understates* its solo value by exactly the interaction. An ablation table is therefore an **attribution choice** (leave-one-out vs solo vs cumulative), not a decomposition of truth — and papers that do not state which style they ran are unauditable: the same components support different stories.

## Limitations

One world geometry (one strong + one weak signal); a single test split per cell (repeated-CV deltas with spread bars are the extension); a logistic learner.

## Extension exercises

1. Add cumulative (add-one-in) ablations: does the ordering change the deltas?
2. Repeat each cell over 30 seeds: which cells' deltas are within noise?
3. Correlate A and B mildly: how does the interaction term move?

## References

- P-023 (repository) — the companion: which feature the learner takes.
- P-026 (repository) — the paired-comparison discipline the deltas inherit.
- Academy Days 21–24 (repository) — experimental design.
