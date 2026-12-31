# P-036 — Missing data mechanisms: when is complete-case analysis honest?

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** intermediate · **Duration:** ~2 h · **Category:** rwd-evidence

## Research question

Thirty percent of an outcome is missing. Is analysing the cases that remain (complete-case analysis) honest? The answer depends on *what the missingness depends on* — a fact about the world that the data cannot reveal.

## Hypothesis (falsifiable)

**H1.** Under MCAR both complete-case (CC) and regression imputation (RI) means are unbiased. **H2.** Under MAR (missingness depends on an observed covariate) CC is biased and RI is not. **H3.** Under MNAR (missingness depends on the missing value itself) both are biased. **H4.** RI's naive 95% interval under-covers even when RI is unbiased, because imputed values are treated as data.

## Background

Rubin's taxonomy — missing completely at random, at random, not at random — is the standard vocabulary (see also the FDA/ICH E9(R1) estimand framework for how missing data enter a clinical estimand). Complete-case analysis is unbiased only under MCAR. Imputation that uses observed predictors is unbiased under MAR *for the point estimate*, but its uncertainty must reflect that the values were imputed — which is what multiple imputation adds.

## Protocol (declared before execution; see `declared_design` in `results.json`)

Synthetic world: `X ~ N(0,1)`, `Y = 1 + 0.8·X + N(0,1)`, *n* = 2,000, true mean of Y = 1.0. In each of three worlds exactly 30% of Y is dropped: MCAR at random; MAR with probability increasing in X; MNAR with probability increasing in Y itself. Estimators: the complete-case mean, and the mean after regressing Y on X and imputing the missing Y from X. 1,000 repetitions per world; seed 3636 (+0/1/2 per mechanism). Intervals are the textbook *x̄ ± 1.96·SE*.

## Results (from `results.json`, recorded 2026-12-31)

| Mechanism | CC bias | CC 95% interval coverage | RI bias | RI 95% interval coverage |
|---|---:|---:|---:|---:|
| MCAR | −0.002 | 94.7% | −0.002 | **82.2%** |
| MAR | **−0.397** | 0.0% | −0.000 | 75.1% |
| MNAR | **−0.635** | 0.0% | **−0.483** | 0.0% |

H1–H4 all hold. The complete-case mean is off by 0.4 under MAR — a bias of 40% of the true mean — and by 0.64 under MNAR, with the nominal 95% interval never containing the truth in 1,000 repetitions. The imputation estimate is honest under MAR but its naive interval is too narrow in every world.

## Interpretation

"Use complete cases unless data are missing not at random" is backwards: complete-case analysis is unbiased only under the *most* restrictive mechanism, MCAR, and real missingness (a lab test ordered because a clinician already suspects something) is rarely MCAR. The second lesson is quieter: an imputation method can give the right point estimate with the wrong interval.

## Error analysis and limitations

- The MNAR penalty's size depends on the chosen logistic slope (1.2) — a design choice, not an estimate.
- Regression imputation is the simplest MAR-valid estimator; proper multiple imputation restores interval width by adding between-imputation variance, which this experiment deliberately omits to expose the failure.
- Linear, normal, synthetic. The mechanism is untestable from observed data alone, so no diagnostic is presented as a test.

## Reproduction

```bash
python3 scripts/run_p036.py                  # ~15 s, NumPy only
python3 tools/verify_reproduction.py P-036   # rerun matched on 2026-12-31
```

## Learning exercise

Change the MAR drop rule to depend on an *unobserved* variable correlated with Y. Predict the sign of the CC bias before running, then check.

## Mastery assessment

1. Give a clinical example each of MCAR, MAR and MNAR missingness and say which assumption complete-case analysis needs.
2. Why does the RI interval under-cover under MCAR even though the RI mean is unbiased?
3. Can you test MNAR from the observed data? Explain.

<details><summary>Answer notes</summary>

1. e.g. MCAR: a freezer failure destroyed a random subset of samples; MAR: older patients were less likely to attend a visit (age observed); MNAR: sicker patients skipped a visit *because* they felt sick (the outcome itself). Complete-case analysis needs MCAR.
2. Imputed values are inserted as if observed, so the residual variance understates the uncertainty; multiple imputation adds the between-imputation variance.
3. No — the missing values are, by definition, unobserved; one can only conduct sensitivity analyses over assumed MNAR models.

</details>

## References

- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63(3), 581–592. DOI 10.1093/biomet/63.3.581
- ICH E9(R1) (2019). *Addendum on Estimands and Sensitivity Analysis in Clinical Trials.*
