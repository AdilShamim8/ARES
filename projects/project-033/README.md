# Project 033 — Evaluator agreement

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p033.py` (seeds 3333-derived).

## The question

When two adjudicators agree, what is being measured — judgment, prevalence, or shared blind spots?

## The executed results (2026-12-21)

300 items, true prevalence 0.6; A = honest-accurate (0.85 both classes); B = lazy-biased (positive at 0.96/0.08); C = A's accuracy with **A-correlated errors** (follows A's errors 80% of the time); plus two independent coin-flippers as the noise control:

| Pair | Raw agreement | Cohen's κ | PABAK | Note |
|---|---|---|---|---|
| A vs B | **0.58** | **0.052** | 0.160 | B's accuracy = 0.600, exactly the base rate |
| A vs C | **0.863** | **0.722** | — | C is A's error-echo — "excellent agreement" |
| Coins | 0.490 | −0.018 | — | the agreement noise alone produces |

## Interpretation

Three cells, three lessons. **A vs B:** 58% raw agreement but κ = 0.052 — near-zero chance-corrected agreement — because B's lazy positivity rides the world's prevalence (B's accuracy, 0.600, *is* the base rate: the sycophant's accuracy is exactly the world's base rate, never more). **A vs C:** 0.863 raw, κ = 0.722 — the "excellent agreement" every reliability study wants — yet C is A's error-echo. **Correlated errors manufacture agreement without manufacturing correctness**, and κ cannot see it, because κ assumes rater independence; only item-level disagreement audits anchored to ground truth can. The coin control closes the argument: independent noise agrees 49% of the time at κ ≈ 0 — that is the line below which disagreement is manufactured by bias, and above which agreement must be checked for error correlation before being celebrated. Reported inter-annotator agreement without prevalence, error correlation, and ground-truth anchoring is not evidence of validity.

## Limitations

Binary ratings (weighted κ for ordinal scales is the extension); known synthetic marginals (real adjudicators' biases must be estimated); one error-correlation magnitude (a sweep is the extension).

## Extension exercises

1. Sweep the error-correlation from 0 to 1: at what correlation does κ stop being informative?
2. Add a third adjudicator and measure Fleiss' κ vs pairwise κ spread.
3. Ordinal ratings (1–5) with weighted κ: how do the lessons translate?

## References

- Lab 05 (repository) — the dual-dial harness whose adjudication this formalizes.
- P-019 (repository) — the agent-evaluation harness that consumes agreement numbers.
- CM-06 (repository) — the clinical toolbox's agreement trap.
