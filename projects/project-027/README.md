# Project 027 — Reasoning evaluation

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p027.py` (seeds 2727-derived, process-independent).

## The question

What does inference-time computation actually buy on a reasoning task — and what does an accuracy score hide?

## The executed results (2026-12-21)

Synthetic modular-arithmetic world ((a+b+maybe·a) mod 7, N=600; answers checkable **by construction** — no human grading, no benchmark leakage). Two rule-following solvers with per-step slip rates:

| Solver | Single chain | Self-consistency (9 votes) | Gain | Chain disagreement | Confident-wrong |
|---|---|---|---|---|---|
| Sloppy (slip 0.12) | **0.792** | **1.000** | +20.8pp | 0.870 | 0.000 |
| Careful (slip 0.04) | **0.898** | **1.000** | +10.2pp | 0.452 | 0.000 |

## Interpretation

Self-consistency voting took the sloppy solver from 0.792 to a perfect 1.000 with **no change to the solver** — inference-time compute bought accuracy on demand, because the solver's errors were *sampling-limited* (independent slips that majority voting averages away). The careful solver's smaller gain (+10.2pp) shows the ceiling: as errors become competence-limited, voting has less to average away — and at the far end, a systematically-wrong solver votes itself into confident error (that end is not reached here, and the honest table says so). The dual diagnostic is the harness's real lesson: chain agreement and answer correctness are **different axes**. A scorer that equates internal consistency with being right overgrades the confidently wrong — exactly the failure shape of "the model explained its answer fluently and consistently, so I accepted it." In this run confident-wrong cases measured 0.000 *by construction of the slip model* (independent slips rarely agree) — a real finding about why voting works here, and the number to watch when slips become correlated.

## Limitations

A rule-based stand-in for an LLM (no language, no real chain-of-thought; slips are independent per step); unweighted majority voting (weighted/verification voting are extensions); one task family.

## Extension exercises

1. Make slips correlated across chains (a shared misconception): where does the voting gain go?
2. Add a verification step that itself errs: does the two-stage pipeline beat plain voting?
3. Sweep vote count n from 1 to 21: the gain curve's knee is the budget answer.

## References

- T-reasoning / T-inference-compute (frontier topic layer) — this experiment is their executed anchor.
- P-024 (repository) — multiplicity: 9 votes is 9 chances to be fooled if errors correlate.
- P-026 (repository) — the paired-comparison discipline this harness inherits.
