# Project 004 — Dataset quality audit

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p004.py` (seed 40).

## The question

Does a dataset meet fitness-for-use — relevance, reliability, provenance — before anyone analyzes it?

## The executed results (2026-12-17)

A **synthetic claims-like dataset (N=3,000, seed 40) with four injected, documented defects** — the audit's job is to measure them:

| Defect (injected) | Audit measurement |
|---|---|
| lab missingness (MNAR by design: sicker patients lack it) | rate **0.529**; outcome rate lab-present 0.138 vs lab-absent 0.072 — missingness tracks outcome: MNAR, not MCAR |
| coding drift (5% off-by-one diagnoses) | **171** mismatches detected (~5.7%) |
| duplication (2% rows) | **60** duplicate rows |
| provenance gap (8% missing source) | **203** rows without source |

**Fitness verdict:** CONDITIONAL — relevant to the demo question (fields present), reliability degraded (MNAR lab unusable without mechanism modeling; phenotype PPV ceiling ~0.95 before any real noise; duplicates inflate n). Usable for method teaching with the defect table stated; not usable as a real submission's primary endpoint without repair and sensitivity analyses.

**Provenance line:** synthetic claims-like dataset, seed 40, generated 2026-12-17, defects injected and documented — educational; no real data source involved.

## Interpretation

The MNAR cell is the audit's centerpiece: the missingness mechanism is *measured* (outcome rate differs by missingness status — 0.138 vs 0.072), not assumed. An audit that only counts missingness (52.9%!) without asking *why* would miss that the mechanism is the disqualifier, not the volume. This is CM-04's lesson operating at dataset scale, and FDA lesson 72's relevance/reliability axes made operational.

## Limitations

Defects are single and detectable by design (real defects compound and hide); an audit checklist measures what it looks for — it is not exhaustive discovery.

## Extension exercises

1. Add a repair pass: dedupe, re-code the drifted diagnoses, and re-audit.
2. Inject an interaction (defects correlated with each other) — does the single-defect checklist still find them?
3. Write the same audit for a real public-use file (NHANES or MEPS): which defects shrink, which remain?

## References

- FDA lessons 50, 70, 72 (repository) — provenance, fitness, relevance/reliability.
- CM-03/CM-04 (repository) — the cohort and missingness machinery this audit feeds.
- DS-NHANES registry record (`research_library/sources/datasets/registry.json`).
