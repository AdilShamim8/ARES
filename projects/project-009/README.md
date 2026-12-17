# Project 009 — Synthetic EHR analysis

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p009.py` (seed 931).

## The question

What does an EHR-shaped dataset actually support — and what does its provenance limit?

## The executed results (2026-12-17)

Synthetic EHR-shaped world (N=8,000; exposure assignment confounded by age and prior admissions; outcome logistic in exposure/age/prior/sex):

| Quantity | Value |
|---|---|
| Crude RR | **1.33** |
| Age-standardized RR (5 bands) | **1.24** |
| **True marginal RR** (measured directly under randomized assignment) | **1.14** |
| Conditional OR parameter (exp(0.55)) | 1.73 — *not the marginal RR* |

## Interpretation

The confounded crude RR (1.33) reads above the marginal truth (1.14); age-standardization moves toward truth, and the residual is the measured-but-unmodeled confounder (prior admissions) — stated, not hidden. **The meta-lesson this project records:** the first draft compared estimates against exp(0.55) = 1.73 — the *wrong truth*: in a logistic world the conditional OR parameter does not equal the marginal RR (non-collapsibility). The truth was re-measured directly by randomizing assignment on the same covariates. Comparing an estimator to the wrong estimand is the quietest way to look wrong while doing correct arithmetic.

**Provenance paragraph** (the claims' gate): all data synthetic (seed 931, generated 2026-12-17); no real patients or records. In a real study this paragraph names source, version, extract date, and DUA — FDA lesson 50's discipline, demonstrated on a world where the answer is known.

## Limitations

Single-world synthetic with known logit structure; age-only standardization by design (the residual confounding IS the teaching point); no CIs (demonstration scale).

## Extension exercises

1. Add prior-admissions to the standardization: does the estimate close on 1.14?
2. Fit a logistic model and compute the marginal RR via standardization (g-computation) — compare to the direct truth.
3. Write the full provenance paragraph for a real registry study.

## References

- CM-03 (repository) — the cohort machinery.
- FDA lessons 42, 50 (repository) — the EHR/claims guidance and provenance.
