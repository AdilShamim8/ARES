# Project 028 — Low-resource language modeling

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p028.py` (seeds 2828/2929/2930).

## The question

What happens to model-order choices when the corpus is small — and what is the right default in the low-resource regime?

## The executed results (2026-12-21)

Synthetic 2-symbol Markov "language" (400 training words — small **by design**; 200 dev, 200 test), character n-gram models order 0–3, add-1 smoothing:

| Order | Test log-prob/char | Distinct contexts (parameters) |
|---|---|---|
| 0 (uniform) | −1.3461 | 1 |
| 1 | −0.5160 | 4 |
| **2** | **−0.4628** | 9 |
| 3 | −0.4638 | 16 |

## Interpretation

The ladder shows the small-data double-cross: order-2 wins at −0.4628, and order-3 — with more context and more parameters — is *slightly worse* (−0.4638). In this corpus's regime the higher order's extra contexts cannot be estimated well enough to pay for themselves: the bias-variance trade has already crossed. That is the whole low-resource lesson in one table: in the small-data regime, model-order choice is a **bias-variance trade, not a scale ladder** — "use the bigger model" is the wrong default, and the crossover point is corpus-size-dependent (the extension makes it a sweep). The dev set — not the test set — is where that decision must be made; tuning the order on test scores would be the leakage the rest of this laboratory catalogs.

## Limitations

A 2-symbol synthetic language (real low-resource languages add morphology and orthographic variance); n-gram models only (a tiny neural LM extends this; P-018 holds the architecture); add-1 smoothing (better smoothing shifts the crossover).

## Extension exercises

1. Sweep corpus size from 50 to 5,000 words: plot each order's test log-prob — the crossover moves.
2. Add a held-out dev-based order selection and measure its regret vs oracle selection.
3. Train a tiny neural character model and find ITS crossover corpus size.

## References

- T-pretraining (frontier topic layer) — this experiment is its small-data anchor.
- P-018 (repository) — the from-matrices architecture companion.
- P-025 (repository) — the contamination companion: small corpora are the most contaminable.
