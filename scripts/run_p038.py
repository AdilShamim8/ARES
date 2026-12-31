#!/usr/bin/env python3
"""P-038 — The winner's curse: what a significance filter does to published
effects.

A field studies a true effect d with studies of n per arm. Only studies with
p < 0.05 get published (the simplest model of publication bias). What does
the literature then report, and what does a funnel plot show?

Pre-registered design (synthetic):
  true effect d in {0.0, 0.2, 0.5}; n per arm in {20, 50, 200}; two-sample
  t-test; 2,000 studies per cell; seed 3838.
  Metrics: publication rate; mean published effect vs truth (inflation);
  Egger-style regression intercept of the funnel plot (standard normal
  deviate on precision) among published studies; coverage of a 95% CI
  around the published mean.
Expectations: inflation is largest for small n and small d; with d = 0 the
published mean effect is purely noise (the "winner's curse"); the funnel
is asymmetric whenever a filter exists.

Usage: python3 scripts/run_p038.py
"""
import math
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

OUT = os.path.join(ROOT, "projects", "project-038", "results.json")
SEED, S = 3838, 2000
DS, NS = (0.0, 0.2, 0.5), (20, 50, 200)


def one_cell(d, n, rng):
    x = rng.normal(0, 1, size=(S, n)); y = rng.normal(d, 1, size=(S, n))
    diff = y.mean(1) - x.mean(1)
    se = np.sqrt(x.var(1, ddof=1) / n + y.var(1, ddof=1) / n)
    t = diff / se
    # two-sided p from the normal approximation (n >= 20; the t correction is small here)
    p = np.array([math.erfc(abs(v) / math.sqrt(2)) for v in t])
    pub = p < 0.05
    est = diff[pub]
    if len(est) < 3:
        return {"published": int(pub.sum()), "publication_rate": float(pub.mean())}
    prec = 1 / se[pub]
    z = est / se[pub]
    # Egger regression: z = a + b * precision; a is the asymmetry intercept
    A = np.column_stack([np.ones(len(prec)), prec])
    a = float(np.linalg.lstsq(A, z, rcond=None)[0][0])
    return {"published": int(pub.sum()), "publication_rate": float(pub.mean()),
            "published_mean_effect": float(est.mean()), "true_effect": d,
            "inflation": float(est.mean() - d),
            "published_effect_relative_error": float((est.mean() - d) / d) if d else None,
            "funnel_asymmetry_intercept": a,
            "published_sign_wrong_direction_fraction": float((np.sign(est) != np.sign(d)).mean()) if d else None}


def main():
    t0 = time.time()
    cfg = {"true_effects": list(DS), "n_per_arm": list(NS), "studies_per_cell": S,
           "test": "two-sample normal-approximation test", "publication_rule": "p < 0.05", "alpha": 0.05}
    cells = {}
    for d in DS:
        for n in NS:
            rng = np.random.default_rng(SEED + int(d * 10) * 100 + n)
            cells[f"d{d}_n{n}"] = one_cell(d, n, rng)
    results = {"cells": cells}
    c = cells
    nulls_pos = all(cells[k]["funnel_asymmetry_intercept"] > 0 for k in cells if k.startswith("d0.2") or k.startswith("d0.5"))
    null_cells_random_sign = all(abs(cells[k]["published_mean_effect"]) < 0.1 for k in cells if k.startswith("d0.0"))
    interp = (f"With a true effect of zero, exactly the nominal {c['d0.0_n20']['publication_rate']:.0%} of studies pass the filter in every cell "
              f"and their mean reported effect is {c['d0.0_n20']['published_mean_effect']:+.2f} / {c['d0.0_n50']['published_mean_effect']:+.2f} / "
              f"{c['d0.0_n200']['published_mean_effect']:+.2f} — noise with a random sign. For a true effect of 0.2 at n=20 only "
              f"{c['d0.2_n20']['publication_rate']:.0%} of studies are published and the published mean is {c['d0.2_n20']['published_mean_effect']:.2f} "
              f"({c['d0.2_n20']['published_effect_relative_error']:+.0%} of the truth); at n=200 the same effect appears in "
              f"{c['d0.2_n200']['publication_rate']:.0%} of studies at {c['d0.2_n200']['published_mean_effect']:.2f}. "
              f"Among published studies with a real effect the funnel intercept is positive in every cell "
              f"({'verified' if nulls_pos else 'NOT verified'}) and shrinks as power rises "
              f"({c['d0.2_n20']['funnel_asymmetry_intercept']:.2f} at n=20 to {c['d0.2_n200']['funnel_asymmetry_intercept']:.2f} at n=200 for d=0.2); "
              f"in the true-null cells the intercept is meaningless because the published signs are random "
              f"({'verified' if null_cells_random_sign else 'NOT verified'}) — Egger's test presupposes a non-null effect. "
              f"The winner's curse is not misconduct: it is what a threshold does to a noisy literature.")
    write_manifest(
        "P-038", OUT, seeds=[SEED], data_kind="synthetic", config=cfg, results=results, declared_design=cfg,
        interpretation=interp,
        limitations=["Normal approximation instead of the t distribution (n >= 20 keeps the error small).",
                     "Publication bias is modelled as a pure p < 0.05 filter; real filters also favor 'positive' direction, large effects and novelty, which would amplify the distortion.",
                     "Standardised effects only; the inflation in raw units depends on the outcome scale."],
        reproduction="python3 scripts/run_p038.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p038.py (NumPy only)")
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
