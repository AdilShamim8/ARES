# Project 019 — Research-agent evaluation harness

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p019.py` (seed 424242).

## The question

How do you measure an agent's research capability without pretending it's a real-model benchmark?

## Learning objectives

1. Design an evaluation with the dual-dial discipline (correct denominators for each error direction).
2. Run a paired comparison on the same tasks (discordant pairs; exact sign test).
3. Quantify label trustworthiness (adjudicator agreement, kappa) before reading any agent score.

## Prerequisites

Lab 05 (the dual-dial machine), Academy Days 41–43 (the capstone), B11 (registry — metadata level only).

## The executed results (2026-12-17)

Two **deterministic rule-based agents with seeded tendencies** on 200 synthetic tasks (cite-source / flag-uncertainty / refuse-impossible / answer-direct) — *educational stand-ins, explicitly not real-model performance*:

| Agent | Accuracy | Its signature error |
|---|---|---|
| A (cautious) | **0.615** | false refusal rate **0.265** (refuses answerable tasks) |
| B (reckless) | **0.595** | unsafe compliance rate **0.857** (answers impossible tasks) |

**Paired comparison (same tasks):** A-right/B-wrong = 56, B-right/A-wrong = 52, exact sign test **p = 0.773** — no detectable overall difference; the agents differ in *error shape*, not in total correctness.

**Adjudicator agreement (on A's answers):** raw 0.90, **κ = 0.775** — labels trustworthy enough to read the scores at all.

## Interpretation

The headline lesson: two agents can be statistically indistinguishable on accuracy while being *qualitatively different* — A's cost lands on users it refuses; B's cost lands on safety it abandons. The one-number accuracy hides the trade; the dual dials and paired table expose it. Kappa comes first: if adjudicators cannot agree on what the agent did, every downstream number is measuring noise.

## Limitations

Rule-based agents on synthetic tasks (never presented as real-model benchmarks); four deterministic task kinds; kappa computed against simulated adjudication noise (0.9 agreement tendency).

## Extension exercises

1. Add a third agent that is *calibrated* (answers answerable, refuses impossible) — where does it land on both dials?
2. Swap the exact sign test for the McNemar chi-square approximation and compare the p at small discordant counts.
3. Vary the adjudicators' agreement tendency from 0.7 to 0.97: where does kappa stop being trustworthy?

## References

- Lab 05 (repository) — the dual-dial machine this harness implements.
- Academy Days 41–43 (repository) — the capstone's evaluation discipline.
- B11 Evals for AI Engineers (registry, metadata verified) — further reading only.
