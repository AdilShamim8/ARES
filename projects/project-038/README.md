# P-038 — The winner's curse: what a significance filter does to published effects

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** intermediate · **Duration:** ~2 h · **Category:** statistics-probability

## Research question

Only studies with *p* < 0.05 get published. What does the published literature then claim about an effect, compared with the truth?

## Hypothesis (falsifiable)

**H1.** The mean published effect exceeds the true effect, and the inflation is largest when power is lowest. **H2.** With a true null, the published effects are noise with random signs and a mean near zero. **H3.** Among published studies with a real effect, the funnel plot is asymmetric (positive Egger intercept), and the asymmetry shrinks as power rises.

## Background

The winner's curse (Button et al., 2013; Ioannidis, 2008) is the inflation of estimates that win a significance contest. Egger's regression intercept quantifies funnel-plot asymmetry, but presupposes a non-null underlying effect — a condition this experiment shows matters.

## Protocol (declared before execution)

True standardised effect *d* ∈ {0, 0.2, 0.5}; *n* per arm ∈ {20, 50, 200}; 2,000 studies per cell; two-sample test (normal approximation); publication = *p* < 0.05. Metrics: publication rate, mean published effect, inflation, funnel asymmetry intercept (regression of the standard normal deviate on precision among published studies). Seed 3838.

## Results (from `results.json`, recorded 2026-12-31)

| True *d* | *n*/arm | Published | Mean published effect | Inflation | Funnel intercept |
|---|---:|---:|---:|---:|---:|
| 0.0 | 20 | 5% | +0.03 | — | meaningless (random signs) |
| 0.2 | 20 | **9%** | **0.64** | **+218%** | 2.32 |
| 0.2 | 50 | 17% | 0.49 | +147% | 2.35 |
| 0.2 | 200 | 52% | 0.28 | +41% | 0.85 |
| 0.5 | 20 | 37% | 0.81 | +62% | 1.59 |
| 0.5 | 200 | 100% | 0.50 | +0% | 0.41 |

H1–H3 hold. A small true effect studied with 20 per arm is reported as three times its size, and 91% of such studies never appear.

## Interpretation

The distortion is produced by the threshold, not by dishonesty: low power means only the lucky draws cross *p* < 0.05, and lucky draws are large. The two remedies follow directly — power studies adequately (Skill 03), and do not filter the record by significance (registered reports, reporting null results).

## Error analysis and limitations

- Normal approximation to the *t* distribution (*n* ≥ 20).
- Publication is modelled as a pure *p*-value filter; real filters also favour certain directions, large effects and novelty, which would amplify the distortion.
- Standardised effects only.

## Reproduction

```bash
python3 scripts/run_p038.py                  # ~10 s
python3 tools/verify_reproduction.py P-038
```

## Learning exercise

Add a second filter ("only positive directions publish") and predict what happens to the true-null cells' mean published effect before running.

## Mastery assessment

1. Why does inflation fall as *n* rises even though the threshold is unchanged?
2. Why is Egger's intercept uninterpretable when the true effect is zero?
3. Name two design or reporting changes that reduce the winner's curse.

<details><summary>Answer notes</summary>

1. With higher power the estimate's sampling distribution is narrow, so the lucky draws that cross the threshold are close to the truth.
2. Published studies then have random signs, and the regression of signed deviates on precision has no systematic direction.
3. Adequate power from a pre-study calculation; registered reports and publishing regardless of result; reporting all effect estimates rather than only significant ones.

</details>

## References

- Button, K. S., et al. (2013). Power failure: why small sample size undermines the reliability of neuroscience. *Nature Reviews Neuroscience* 14, 365–376. DOI 10.1038/nrn3475
- Ioannidis, J. P. A. (2008). Why most discovered true associations are inflated. *Epidemiology* 19(5), 640–648. DOI 10.1097/EDE.0b013e31818131e7
- Egger, M., et al. (1997). Bias in meta-analysis detected by a simple, graphical test. *BMJ* 315, 629–634. DOI 10.1136/bmj.315.7109.629
