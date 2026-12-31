# P-040 — How unreliable is a judgment? Position and verbosity bias in an evaluator, measured

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** intermediate · **Duration:** ~2 h · **Category:** research-agents-evals · **AI-safety topic:** evaluation reliability

## Research question

Research-agent and LLM-judge evaluations turn judgments into numbers. How much of a measured "improvement" can the two best-documented judgment biases manufacture on their own, and how many comparisons does it take before a verdict's sign is stable?

## Hypothesis (falsifiable)

**H1.** A position-biased judge's verdict on equal-quality candidates follows the listing order. **H2.** A verbosity-biased judge certifies a change that only lengthens the answer as an improvement. **H3.** For a small true gap, a faithful but noisy judge needs repeated comparisons before its verdict is reliable, and reliability rises with the number of repetitions.

## Background

Position bias and verbosity bias in LLM judges are documented in Zheng et al. (2023, MT-Bench/Chatbot Arena) and in the evals literature (e.g., "Evals for AI Engineers", O'Reilly 2026): swapping the order of two models changes the stated preference; longer answers are preferred. The remedies — order randomisation, length control, repetition — are often treated as optional.

## Protocol (declared before execution)

4,000 candidate pairs per condition; per-candidate quality ~ N(0, 0.3²) so candidates are typically similar; judge noise sd 0.2. Three judges: faithful; position-biased (+0.3 to the first-listed candidate); verbosity-biased (+0.3 per sd of length). The "length-only" change makes A one sd longer with identical quality. Sign agreement is the fraction of averaged comparisons whose sign matches the truth. Seed 4040.

## Results (from `results.json`, recorded 2026-12-31)

| Judge | Equal quality: A wins when listed first / second | True gap 0.3 in A's favour: A wins by order | Length-only change certified as improvement | Sign correct for a true gap of 0.1: 1 comparison → 10 |
|---|---|---|---:|---|
| faithful | 50% / 52% | 73% / 72% | 50% | 59% → 76% |
| position-biased | **72% / 29%** | **89% / 49%** | 72% | 79% → 99%* |
| verbosity-biased | 51% / 50% | 72% / 72% | **72%** | 58% → 70% |

\*The position-biased judge's figure is computed with A always listed first — its bias points the same way as the hypothesis, so it *looks* more reliable than the faithful judge. That is the trap, not a virtue.

H1–H3 hold. A position bias of 0.3 erases a real advantage of 0.3 when the better candidate is listed second (A wins 49%).

## Interpretation

A judgment becomes a measurement only when its known biases are controlled: randomise listing order, control or adjust for length, and repeat. A single A/B comparison by a single judge is not evidence of a 0.1-quality improvement — it is right about 60% of the time.

## Error analysis and limitations

- A linear additive judge model; real judges' biases interact with content.
- The noise sd and bias sizes are design choices; the repetition counts scale with them.
- Agreement is computed under one ordering; averaging over both orderings would remove position bias — the recommended practice, not the measured one.

## Reproduction

```bash
python3 scripts/run_p040.py                  # ~2 s
python3 tools/verify_reproduction.py P-040
```

## Learning exercise

Implement the recommended practice — average the two orderings — and measure the position-biased judge's order swing. Predict the result before running.

## Mastery assessment

1. Why can a position-biased judge appear *more* reliable than a faithful one in an evaluation?
2. Your A/B eval shows a 0.1-point gain from one judge, one ordering, one run each. What are the three cheapest changes that would make the number meaningful?
3. Why does averaging comparisons raise sign agreement even though each comparison is unbiased for the faithful judge?

<details><summary>Answer notes</summary>

1. When the bias and the hypothesis point the same way (the new method listed first), the judge agrees with the truth more often — by accident of order, not by discrimination.
2. Randomise/swap order, control for length, and repeat across several items or seeds.
3. The noise term averages out across comparisons while the true gap does not; the standard error of a mean falls with √R.

</details>

## References

- Zheng, L., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *NeurIPS 2023 Datasets and Benchmarks*. arXiv:2306.05685
- Huyen, C. (2026). *Evals for AI Engineers.* O'Reilly. (listed in the repository's book registry)
