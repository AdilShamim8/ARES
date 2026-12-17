# Project 008 — Clinical cohort construction

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p008.py` (seed 818).

## The question

How do definitional clauses (washout, initiators, phenotyping) move a cohort's estimate?

## The executed results (2026-12-17)

Four defensible protocol corners on identical synthetic records (N=5,000, **ground-truth RR = 1.30**):

| Corner | Outcome | Exposure | RR |
|---|---|---|---|
| `code_all` | code-alone | all users | **1.16** |
| `code_init` | code-alone | initiators + washout | **1.13** |
| `hard_all` | code+procedure | all users | **1.19** |
| `hard_init` | code+procedure | initiators + washout | **1.26** |

## Interpretation

Every corner under-reads the 1.30 truth, and each clause explains its share: loose phenotyping (code-alone) injects false-positive outcomes that dilute toward the null; the all-users exposure definition includes pre-exposure "immortal" time that dilutes further; the hardest phenotype with initiators+washout comes closest (1.26). The corner table is the sensitivity analysis that must be *pre-specified*: a finding that survives all four is robust to definitions; one that exists only at a corner is a definitional artifact wearing a p-value.

## Limitations

Synthetic single-world (real drift compounds); no per-corner CI (the deltas dwarf sampling noise); two axes — index-date alignment is the third, stated in CM-03.

## Extension exercises

1. Add the index-date axis (treatment-date vs cohort-entry alignment) as a fifth corner.
2. Vary the washout (90/180/365 days) and plot RR vs washout length.
3. Write the same corner table for the library's biomedical example.

## References

- CM-03 (repository) — the module whose sandbox this project scales.
- FDA lessons 39/41–42 (repository) — fitness-for-use and the EHR/claims guidance.
