# P-037 — Regression to the mean: the improvement that needs no intervention

**Status:** executed on synthetic data (maturity 4 of 7; reproduced internally) · **Level:** beginner · **Duration:** ~1.5 h · **Category:** statistics-probability

## Research question

A programme targets the worst-performing units; next measurement they have improved. Did the programme work, or did selection alone produce the improvement?

## Hypothesis (falsifiable)

**H1.** With no intervention at all, units selected for being in the bottom 20% on a noisy first measurement improve on their second by (1 − ρ)·|E[pre | selected]| standard deviations, where ρ is the correlation between repeated measurements. **H2.** Subtracting a *random* control group's change removes none of it. **H3.** Subtracting a control group *selected the same way* removes all of it.

## Background

Regression to the mean (Galton, 1886) follows from imperfect correlation: extreme values are extreme partly because of noise, and noise does not repeat. Campbell and Kenny's *Regression Artifacts* and the UK's "Teaching at the Right Level"-style evaluations discuss the practical consequence — before-after comparisons of selected units overstate effects. The remedy is a comparison group that shares the selection, which is what randomisation within the selected group provides.

## Protocol (declared before execution)

Synthetic units with a stable part *b* ~ N(0,1) and independent noise; pre = √ρ·b + √(1−ρ)·e₁, post = √ρ·b + √(1−ρ)·e₂, so repeated measurements correlate ρ ∈ {0.3, 0.6, 0.9} and nothing changes between them. The bottom 20% on *pre* is split at random into two identical groups ("selected" and "matched control"); a *random* control is drawn from everyone. 1,000 repetitions per ρ, *n* = 2,000, seed 3737.

## Results (from `results.json`, recorded 2026-12-31)

| Repeated-measure correlation ρ | Selected group's change (sd) | Theory (1 − ρ)·1.400 | DiD vs random control | DiD vs matched control |
|---|---:|---:|---:|---:|
| 0.3 | 0.98 | 0.98 | 0.97 | **0.000** |
| 0.6 | 0.56 | 0.56 | 0.56 | **0.001** |
| 0.9 | 0.14 | 0.14 | 0.14 | **0.000** |

H1–H3 hold. (The theoretical constant is the tail mean φ(z₀.₂₀)/0.20 = 1.400, not the −1.282 cutoff — a first draft of this experiment used the cutoff and under-predicted by 38%; the simulation caught it.)

## Interpretation

The worse the measure and the more extreme the selection, the larger the "improvement" with no cause. A comparison group drawn at random from everyone does not help — it never regressed. The group that helps is the one that shares the selection: randomise *within* the selected units.

## Error analysis and limitations

- Gaussian, homoskedastic, no floor or ceiling; bounded scales (e.g. a test with a minimum of zero) shrink the artifact.
- In a real before-after study the artifact and any real effect are confounded; the experiment isolates the artifact by making the effect zero.
- The matched control works because it shares the selection; a convenience comparison of "similar" units may not.

## Reproduction

```bash
python3 scripts/run_p037.py                  # ~5 s
python3 tools/verify_reproduction.py P-037
```

## Learning exercise

Change the selection to the *top* 20% and predict the sign of the change before running.

## Mastery assessment

1. Why does a random control group fail to remove regression to the mean?
2. A clinic's lowest-scorers improve after a training programme. Design the comparison that would tell you whether the training mattered.
3. What happens to the artifact as the measurement becomes perfectly reliable?

<details><summary>Answer notes</summary>

1. It was never selected on the noisy measurement, so it has no noise to regress from; subtracting its change leaves the artifact intact.
2. Randomise the selected units into training and no-training arms and compare their changes.
3. It vanishes: at ρ = 1 there is no noise, hence no regression.

</details>

## References

- Galton, F. (1886). Regression towards mediocrity in hereditary stature. *Journal of the Anthropological Institute* 15, 246–263.
- Campbell, D. T., & Kenny, D. A. (1999). *A Primer on Regression Artifacts.* Guilford Press.
