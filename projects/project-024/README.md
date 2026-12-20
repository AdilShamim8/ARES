# Project 024 — Multiple-testing correction

**Status: executed and verified (2026-12-20).** Results in `results.json`; reproduction: `python3 scripts/run_p024.py` (seeds derived from 2424).

## The question

How bad is the family-wise error inflation, really — and what does fixing it cost?

## The executed results (2026-12-20)

Family-wise error (all-null families; 1,500–2,000 replications per cell):

| m | FWER (none) | FWER (Bonferroni) | FWER (Holm) |
|---|---|---|---|
| 1 | 0.051 | 0.046 | 0.052 |
| 5 | **0.217** | 0.052 | 0.058 |
| 10 | **0.391** | 0.065 | 0.043 |
| 20 | **0.627** | 0.047 | 0.045 |
| 50 | **0.931** | 0.051 | 0.047 |

Power on the one true effect at m=20 (d=0.5, 19 nulls): none **0.684** · Bonferroni **0.303** · Holm **0.346**.

## Interpretation

Uncorrected FWER climbs on 1−(1−α)^m: at m=50 it is 0.931 — a "significant finding" is close to guaranteed noise. Both corrections hold the line at α. The power column is the honest price: at m=20, corrections drop the true-effect detection from 0.684 to ~0.30–0.35. Holm matches Bonferroni's FWER while dominating it in power (0.346 vs 0.303 — uniformly less conservative by construction), which is why Holm is the default. The pre-specified primary endpoint (P-002's lesson, and the FDA architecture behind it) is the design-level answer to this whole table.

## Limitations

Independent tests (dependence changes rates — BH/FDR is the extension); normal means with known sigma; one effect size for the power side.

## Extension exercises

1. Add Benjamini–Hochberg FDR: how do the columns change when the target is the false-*discovery* rate?
2. Introduce positive dependence between tests: where do the corrections over- or under-cover?
3. Sweep m to 100 and overlay the theory curve 1−0.95^m.

## References

- P-002 (repository) — the pre-registration lesson this table quantifies.
- CM-06 (repository) — the toolbox's multiplicity trap.
- FDA lessons 19–23 (repository) — the primary-endpoint architecture.
