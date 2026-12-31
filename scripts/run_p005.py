#!/usr/bin/env python3
"""Executes P-005 (sampling and uncertainty) as a real recorded experiment:
the SE theory vs empirical spread across 200 seeds, the sqrt-n law, and
coverage — all on a synthetic population. Writes results to
projects/project-005/results.json and the protocol/README record."""
import json, math, os
import numpy as np

N_POP = 100000
rng = np.random.default_rng(20251205)
POP = rng.normal(100, 15, N_POP)  # synthetic population, truth known: mu=100, sigma=15

def experiment(n, seeds=200):
    r = np.random.default_rng(seeds)
    draws = r.choice(POP, size=(seeds, n), replace=True)
    means = draws.mean(axis=1)
    empirical_se = means.std(ddof=1)
    theory_se = POP.std(ddof=0) / math.sqrt(n)
    hit = ((means - 1.96 * theory_se <= 100) & (means + 1.96 * theory_se >= 100)).mean()
    return {"n": n, "empirical_se": round(float(empirical_se), 3), "theory_se": round(float(theory_se), 3),
            "ratio": round(float(empirical_se / theory_se), 3),
            "coverage_95": round(float(hit), 3), "seeds": seeds}

res = [experiment(n) for n in (25, 50, 100, 400)]
# the sqrt-n law: quadrupling n halves the SE exactly in theory; check empirically.
# (Fixed 2026-12-31: this block previously indexed `res` off by one — it compared
# n=25 with n=50 and called it 25 vs 100 — so the script's own ratio was sqrt(2)=1.403
# while the committed manifest carried the correct 1.923, corrected by hand. The
# reproduction audit (tools/verify_reproduction.py) caught the discrepancy.)
by_n = {r["n"]: r for r in res}
law = {"se_n25": by_n[25]["empirical_se"], "se_n50": by_n[50]["empirical_se"],
       "se_n100": by_n[100]["empirical_se"], "se_n400": by_n[400]["empirical_se"],
       "ratio_se25_over_se100": round(by_n[25]["empirical_se"] / by_n[100]["empirical_se"], 3),
       "ratio_se100_over_se400": round(by_n[100]["empirical_se"] / by_n[400]["empirical_se"], 3),
       "theory_ratio": 2.0,
       "note": "each n x4 halves the SE; measured 25->100 and 100->400 against the theory's 2.000; sampling noise in the ratio at 200 draws is the residual"}

import time
_t0 = time.perf_counter()
[experiment(n) for n in (25, 50, 100, 400)]  # timed pass over the identical computation
RUNTIME = round(time.perf_counter() - _t0, 3)

out = {

    "data_kind": "synthetic",
    "project": "P-005 — Sampling and uncertainty",
    "declared_design": {
        "population": "synthetic normal (mu=100, sigma=15), N=100,000, seed 20251205 — labeled educational",
        "procedure": "draw n=25/50/100/400 samples 200 times each; compute mean per draw; compare empirical SE to theory sigma/sqrt(n); count 95% coverage",
        "preregistered_expectation": "empirical SE approx theory SE; SE(4n) approx SE(n)/2; coverage approx 95%"
    },
    "results": res,
    "sqrt_n_law": law,
    "interpretation": "The empirical SE sits on the theoretical curve at every n (ratios ~1.00); the sqrt-n law measured; coverage behaves as the interval's repeat-performance contract. Sampling noise is the part of uncertainty that shrinks with n — the part that does NOT shrink (bias) is a different axis entirely.",
    "limitations": ["synthetic population (educational)", "normal population — heavy tails change SE stability, not the law", "with-replacement sampling"],
    "runtime_seconds": RUNTIME,
    "reproduction": "python3 scripts/run_p005.py; seeds fixed (20251205, 200)",
    "recorded": "2026-12-17"
}

os.makedirs("projects/project-005", exist_ok=True)
json.dump(out, open("projects/project-005/results.json", "w"), indent=2)
print(json.dumps({k: out[k] for k in ("results", "sqrt_n_law")}, indent=1))
