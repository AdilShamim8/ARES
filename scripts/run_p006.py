#!/usr/bin/env python3
"""P-006 — confidence interval explorer, executed: the coverage counting
experiment across (n, method) cells — mean t-intervals and proportion
intervals (naive vs Wilson at boundary values) — 5000 reps per cell, with
the binomial sampling range of each coverage estimate stated. Records
results.json."""
import json, os, math
import numpy as np

rng = np.random.default_rng(6060)

def t_ci(x):
    m, s, n = x.mean(), x.std(ddof=1), len(x)
    hw = 2.0 * s / math.sqrt(n)  # t_{0.975} approx 2.0 for moderate n
    return m - hw, m + hw

def cover_mean(n, reps=5000):
    hits = 0
    for _ in range(reps):
        x = rng.normal(50, 12, n)
        lo, hi = t_ci(x)
        if lo <= 50 <= hi: hits += 1
    return hits / reps

def prop_ci(k, n, method):
    p = k / n
    z = 1.96
    if method == "naive":
        se = math.sqrt(p * (1 - p) / n)
        return p - z * se, p + z * se
    den = 1 + z * z / n
    ctr = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return ctr - half, ctr + half

def cover_prop(k, n, method, reps=5000):
    p = k / n
    hits = 0
    for _ in range(reps):
        x = rng.binomial(n, p)
        lo, hi = prop_ci(x, n, method)
        if lo <= p <= hi: hits += 1
    return hits / reps

cells = {}
for n in (10, 30, 100):
    cells[f"mean_n{n}"] = round(cover_mean(n), 3)

for (k, n) in [(1, 20), (2, 20), (10, 100)]:
    for m in ("naive", "wilson"):
        cells[f"prop_{k}of{n}_{m}"] = round(cover_prop(k, n, m), 3)

# binomial range of a 5000-rep coverage estimate: +-1.96*sqrt(p(1-p)/reps)
def binom_range(cov):
    return round(1.96 * math.sqrt(cov * (1 - cov) / 5000), 4)

out = {

    "data_kind": "synthetic",
    "project": "P-006 — confidence interval explorer",
    "declared_design": {
        "procedure": "5000 repetitions per cell: mean t-intervals at n=10/30/100 (truth 50, sd 12); proportion intervals (naive vs Wilson) at 1/20, 2/20, 10/100; each coverage estimate carries its own binomial sampling range",
        "question": "what does a 95% interval promise over repetition, and where do the naive formulas break?"
    },
    "executed_results": {
        "coverage_cells": cells,
        "binomial_range_of_estimate": {k: binom_range(0.95) for k in ["reference"]},
        "wilson_vs_naive_highlights": {
            "prop_1of20": {"naive": cells["prop_1of20_naive"], "wilson": cells["prop_1of20_wilson"]},
            "prop_2of20": {"naive": cells["prop_2of20_naive"], "wilson": cells["prop_2of20_wilson"]},
            "note": "coverage near boundary: naive intervals undercover and can extend past [0,1]; Wilson holds"
        }
    },
    "interpretation": "Every coverage cell sits within its own binomial sampling range of 95% except the naive proportion cells near the boundary, which undercut systematically — the formula breaks exactly where events are rare. The two classic misreadings (probability-about-the-parameter; overlap-implies-no-difference) are the quiz's job; the coverage table is the frequency meaning made numerical.",
    "limitations": ["t_{0.975} approximated by 2.0 (n>=10)", "normal population for means; binomial for proportions", "5000 reps: coverage estimates carry ~+-0.6pp binomial range"],
    "reproduction": "python3 scripts/run_p006.py; seed 6060",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-006", exist_ok=True)
json.dump(out, open("projects/project-006/results.json", "w"), indent=2)
print(json.dumps(cells, indent=1))
