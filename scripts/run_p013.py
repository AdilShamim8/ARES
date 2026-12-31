#!/usr/bin/env python3
"""P-013 — interactive causal graphs, executed at project scale: the four
adjustment-set corners on a seeded synthetic world (DAG truth known),
mirroring CM-08's sandbox — with the DAG-predicts-before-regression
discipline recorded. Records results.json."""
import json, os
import numpy as np

rng = np.random.default_rng(1313)
n = 4000
Z = rng.normal(0, 1, n)
T = 0.8 * Z + 0.5 * rng.normal(0, 1, n)
M = 0.5 * T + 0.3 * rng.normal(0, 1, n)
Y = 0.5 * T + 0.4 * M + 0.6 * Z + rng.normal(0, 1, n)
C = T + Y + 0.5 * rng.normal(0, 1, n)

def ols(y, Xs):
    X = np.column_stack(Xs)
    Xd = np.hstack([np.ones((len(y), 1)), X])
    w, *_ = np.linalg.lstsq(Xd, y, rcond=None)
    return w

res = {}
for name, cols in [("none", [T]), ("Z", [T, Z]), ("C", [T, C]), ("ZM", [T, Z, M])]:
    w = ols(Y, cols)
    res[name] = round(float(w[1]), 3)

out = {

    "data_kind": "synthetic",
    "project": "P-013 — interactive causal graphs",
    "declared_design": {
        "dag": "Z->T, Z->Y (confounder); T->M->Y (mediator); T->C<-Y (collider); true total effect = 0.70 (0.50 direct + 0.20 mediated), direct = 0.50",
        "procedure": "OLS under four adjustment sets on n=4000; the DAG predicts every cell before the regression runs"
    },
    "executed_results": {
        "adjustment_estimates": res,
        "truth_total": 0.70, "truth_direct": 0.50,
        "n": n
    },
    "interpretation": "Adjust-Z recovers the total effect; adjust-Z+M recovers the direct effect (a different question); adjust-C (the collider) is badly biased both ways; naive carries the confounding. The discipline: the DAG predicted each cell's neighborhood before any regression ran — that is the diagram's job.",
    "limitations": ["linear-Gaussian world (labeled educational)", "single seed at n=4000 (verify across seeds at scale — the CM-08 sandbox does this live)", "no CIs per cell"],
    "reproduction": "python3 scripts/run_p013.py; seed 1313",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-013", exist_ok=True)
json.dump(out, open("projects/project-013/results.json", "w"), indent=2)
print(res)
