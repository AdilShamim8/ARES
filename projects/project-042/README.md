# P-042 — Temporal leakage: why a random split overstates a clinical prediction model

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** intermediate · **Duration:** ~2 h · **Category:** clinical-biostatistics

## Research question

A model predicts readmission from routine data. Practice changed mid-period (a lab is ordered far more often), and outcomes drift over calendar time. Does the usual random train/test split overstate the model?

## Hypothesis (falsifiable)

**H1.** With a feature that proxies calendar time ("labs ordered"), random-split AUC exceeds temporal-split AUC (train on the past, test on the future). **H2.** Dropping the proxy closes the gap. **H3.** A genuine predictor (age) keeps its temporal AUC.

## Background

Data leakage through time is a standard threat to clinical prediction models (CONSORT-AI / TRIPOD+AI recommend temporal or external validation). Any feature correlated with calendar date — test counts, device versions, coding practice — can carry a secular outcome trend that will not repeat in deployment.

## Protocol (declared before execution)

12,000 synthetic patients over three years; labs ~ Poisson(1) before year 1.5 and Poisson(3) after; age ~ N(60, 12); outcome logit = −1.5 + 0.03·(age − 60) + 0.8·(t − 1.5). Logistic regression (Newton–Raphson on standardized features). Splits: random 70/30, and temporal (train t < 2.1, test t ≥ 2.1). Ablation: drop the lab count. Seed 4242.

## Results (from `results.json`, recorded 2026-12-31)

| Feature set | Random-split AUC | Temporal-split AUC | Optimism gap | Temporal age coefficient (truth 0.03) |
|---|---:|---:|---:|---:|
| age + labs (time proxy) | 0.638 | 0.596 | **+0.042** | 0.029 |
| age only | 0.602 | 0.615 | −0.012 | 0.029 |

H1–H3 hold. The proxy buys 0.036 AUC under a random split and 0.019 under the honest one; the gap of 0.042 disappears without it.

## Interpretation

A random split lets the model turn "how many labs were ordered" into "what year is it" and inherit the year's outcome rate. In deployment the future never looks like a random split: every patient is from the same new period, and the proxy carries no information. The honest estimate is the temporal one.

## Error analysis and limitations

- One synthetic secular trend and one practice change; real drift is messier and usually unobserved.
- Logistic regression is the mildest case; flexible models exploit proxies more aggressively.
- A single temporal cut; rolling-origin evaluation would be more stable.
- The first fit of this experiment (gradient descent, unscaled features) did not converge — AUC below 0.5 with a wrong-signed coefficient — and was replaced by Newton–Raphson; recorded because "the model is broken" and "the model is honest but weak" look different only when the fit is checked.

## Reproduction

```bash
python3 scripts/run_p042.py                  # ~5 s
python3 tools/verify_reproduction.py P-042
```

## Learning exercise

Add a feature that encodes the *device version* used after the practice change and predict the sign of the change in the optimism gap before running.

## Mastery assessment

1. Why does the proxy's random-split advantage disappear in deployment?
2. What two validations do TRIPOD+AI and CONSORT-AI encourage for clinical prediction models?
3. How would you detect a time proxy in a real feature set?

<details><summary>Answer notes</summary>

1. Deployment patients all come from the latest period, so the proxy has no variance to exploit there.
2. Temporal (and ideally external) validation, with the model trained only on data available before the evaluation period.
3. Plot each feature against calendar date; any sharp change coinciding with an outcome trend is suspect.

</details>

## References

- Collins, G. S., et al. (2024). TRIPOD+AI statement. *BMJ* 385, e078378. DOI 10.1136/bmj-2023-078378
- Liu, X., et al. (2020). Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI extension. *Nature Medicine* 26, 1364–1374. DOI 10.1038/s41591-020-1034-x
