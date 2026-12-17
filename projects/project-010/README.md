# Project 010 — Missing clinical data

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p010.py` (seed 1010).

## The question

Why data are missing — the mechanism — decides what any treatment of it does to the estimate.

## The executed results (2026-12-17)

The 3×3 grid (synthetic study, n=2,000, **truth 0.50**, 30% missingness):

| Mechanism \ Treatment | complete-case | mean-imputation | regression-imputation |
|---|---|---|---|
| **MCAR** | 0.523 | 0.359 | 0.525 |
| **MAR** | 0.514 | 0.387 | 0.541 |
| **MNAR** | **0.369** | **0.250** | **0.385** |

## Interpretation

The grid is the missingness table the protocol must carry. Read the rows: MCAR — complete-case unbiased (the mechanism grants a random sample); MAR — regression imputation recovers (missingness is explainable by observed X); MNAR — **every** observed-data treatment stays biased (~0.25–0.39 vs truth 0.50): the missingness carries the unseeable. Mean-imputation is uniformly worst (it corrupts the imputed distribution toward the center). The assignment a real study owes: each key variable, its mechanism *justified* ("the lab is ordered for sicker patients" is MAR evidence), the treatment, the sensitivity analysis at the alternative mechanism.

## Limitations

Single covariate, linear world; 30% rate (the mechanism, not the rate, is the variable); educational synthetic data.

## Extension exercises

1. Add multiple imputation (5 draws, Rubin's rules): where does the MAR row's SE land?
2. Vary the MNAR strength: map bias vs mechanism strength.
3. Write the missingness table for a real published study with >10% missingness.

## References

- CM-04 (repository) — the module this project scales.
- FDA lesson 72 (repository) — reliability, where this table lives.
