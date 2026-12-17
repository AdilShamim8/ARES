# Project 002 — Scientific hypothesis testing

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p002.py` (seed 20261217).

## The question

How does a hypothesis survive honest testing — and how often does noise look like discovery?

## The executed results (2026-12-17)

Synthetic two-arm study (true difference 0.30, n=100/arm), hypothesis pre-registered in three clauses before data.

**Primary endpoint (the pre-registered analysis):** difference **0.356**, t = 2.52, p = **0.0118**, 95% CI **[0.079, 0.633]** — the CI carries the honest report; the p is a summary of surprise.

**The multiplicity counter (20 secondary NULL endpoints, tested uncorrected):** **1 of 20 "significant"** — exactly the theory's expectation of ~1 (family-wise error 64.2% at 20 tests). Every one of those would be a false discovery if reported as a finding.

## Interpretation

The three-clause discipline (direction + falsifier + pre-declared analysis) makes the primary's p mean what it says. The 20 null secondaries demonstrate what the discipline prevents: with uncorrected multiplicity, "significant" results appear at the manufactured rate, and only pre-registration separates the primary's meaning from the noise's mimicry. Lab 02's optional-stopping lesson (4.6× inflation) is the same mathematics wearing a calendar.

## Limitations

Synthetic world (educational); z-based intervals; 20 secondaries is small — real exploratory analyses run far more, which is exactly why the primary endpoint is declared.

## Extension exercises

1. Rerun with 100 secondaries: how closely does the observed count track the 1-per-20 rate?
2. Apply Bonferroni to the secondaries: what happens to the "discoveries"?
3. Add optional stopping (peek after 25/arm, continue if not significant): measure the inflation.

## References

- Academy Day 18 (repository) — the three-clause discipline.
- Lab 02 (repository) — the optional-stopping inflation, measured.
- CM-06 (repository) — multiplicity as the toolbox's trap.
