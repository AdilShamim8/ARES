# Project 016 — Research-data privacy audit

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p016.py` (seed 4242).

## The question

Where does a dataset's identifiability actually live once names are removed — and how fast does it grow with the number of attributes?

## Learning objectives

1. Define and distinguish direct identifiers from quasi-identifiers.
2. Measure k-anonymity violations: records unique on a QI combination.
3. Route Safe Harbor vs Expert Determination from the measurement, not from habit.
4. State the rule numerically: removing names is not anonymization.

## Prerequisites

FDA lessons 51–52 (de-identification routes), CM-04 (missingness is adjacent but distinct), B04 (registry — metadata level only).

## The experiment

5,000 **synthetic** clinical-style records (age, 3-digit zip prefix, gender, admit month, length of stay, coarse diagnosis code — **educational; direct identifiers were never present**). For every QI subset of size 2–5: count records unique on that combination.

## The executed results (2026-12-17)

| QI set | Unique records | Rate |
|---|---|---|
| worst pair — `age + zip3` | 4,611 | **92.2%** |
| worst triple — `age + zip3 + dx_code` | 4,992 | **99.8%** |
| all six fields | 5,000 | 100% |

Age and 3-digit zip alone isolate 92% of this synthetic population. Three QIs push it past 99.8%. The direct-identifier field (name) was **never in the analysis** — and identifiability still exists through attribute combinations: the rule, made numerical.

## Interpretation

Safe Harbor works because it is a *checklist*: 16 identifier categories removed, ages grouped above 89, geographic granularity governed by population thresholds. Expert Determination exists because a release that needs finer grain must document its re-identification risk with exactly these kinds of measures — the small-cell problem this project quantifies. The pedagogical punchline: the "just remove the names" instinct measures the wrong variable entirely.

## Limitations

Synthetic records (real zip-population skew changes rates, not the mechanism); k-anonymity is one property (l-diversity and t-closeness are the stated extensions); no re-identification was attempted — the *measurement* is the pedagogy.

## Extension exercises

1. Enforce 3-anonymity by generalizing age to 10-year bands: how many QI-unique records survive?
2. Add l-diversity: does any equivalence class leak a sensitive diagnosis?
3. Re-run with a skewed zip distribution and explain the rate change.

## References

- FDA lessons 51 (Safe Harbor) and 52 (Expert Determination) — repository.
- dbGaP registry record (the canonical genomic case) — `research_library/sources/datasets/registry.json`.
- B04 Practical Data Privacy (registry, metadata verified) — further reading.
