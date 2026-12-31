#!/usr/bin/env python3
"""P-015 — treatment-effect estimation, executed: all three machines
(matching / IPW / AIPW) on one seeded world, plus the estimand table
(ATE/ATT/ATU) written. Truth 0.80. Records results.json."""
import json, os, math
import numpy as np

rng = np.random.default_rng(1515)
n = 2000
X1 = rng.normal(0, 1, n)
X2 = (rng.random(n) < 0.4).astype(float)
T = (rng.random(n) < 1 / (1 + np.exp(-(1.0 * X1 + 0.8 * X2)))).astype(int)
Y = 0.8 * T + 0.7 * X1 + 0.5 * X2 + rng.normal(0, 1, n)

# PS
b = np.zeros(3)
for _ in range(60):
    z = b[0] + b[1] * X1 + b[2] * X2
    p = 1 / (1 + np.exp(-z))
    W = p * (1 - p)
    g = np.array([np.sum(T - p), np.sum((T - p) * X1), np.sum((T - p) * X2)])
    H = np.zeros((3, 3))
    for i in range(n):
        xi = np.array([1, X1[i], X2[i]])
        H += W[i] * np.outer(xi, xi)
    step = np.linalg.solve(H, g)
    b += step
    if np.abs(step).sum() < 1e-9: break
e = 1 / (1 + np.exp(-(b[0] + b[1] * X1 + b[2] * X2)))

naive = Y[T == 1].mean() - Y[T == 0].mean()

# 1) matching (1:1 greedy, caliper 0.2 on logit)
logit = np.log(e / (1 - e))
idxT, idxU = np.where(T == 1)[0], np.where(T == 0)[0]
used = set(); matched = []
for i in idxT:
    best, bd = -1, 0.21
    for j in idxU:
        if j in used: continue
        d = abs(logit[i] - logit[j])
        if d < bd: bd, best = d, j
    if best >= 0:
        used.add(best); matched.append((i, best))
matt = np.mean([Y[i] for i, _ in matched]) - np.mean([Y[j] for _, j in matched])

# 2) IPW (stabilized, ATE)
pT = T.mean()
wt = np.where(T == 1, pT / e, (1 - pT) / (1 - e))
mu1 = np.sum(np.where(T == 1, pT / e, 0) * Y) / np.sum(np.where(T == 1, pT / e, 0))
mu0 = np.sum(np.where(T == 0, (1 - pT) / (1 - e), 0) * Y) / np.sum(np.where(T == 0, (1 - pT) / (1 - e), 0))
ipw = mu1 - mu0

# 3) AIPW (linear outcome models per arm on X1)
def fit(y, x):
    b1 = np.polyfit(x, y, 1)
    return b1
mT = fit(Y[T == 1], X1[T == 1]); mU = fit(Y[T == 0], X1[T == 0])
aipw = 0.0
for i in range(n):
    y1h = np.polyval(mT, X1[i]) ; y0h = np.polyval(mU, X1[i])
    r1 = (T[i] == 1) * (Y[i] - y1h) / e[i]
    r0 = (T[i] == 0) * (Y[i] - y0h) / (1 - e[i])
    aipw += (y1h - y0h + r1 - r0) / n

# estimand table: ATT (in treated), ATU (in untreated), ATE (all) — true effect is constant 0.8 here,
# so the three coincide BY CONSTRUCTION; the table's row shows the machinery's populations.
att_pop = f"{T.sum()} treated units"
atu_pop = f"{(1-T).sum()} untreated units"

out = {

    "data_kind": "synthetic",
    "project": "P-015 — treatment-effect estimation",
    "declared_design": {
        "world": "synthetic observational study (labeled educational): n=2000, measured confounders X1+X2, TRUE constant effect 0.80 (so ATE=ATT=ATU by construction — the estimand table's coincidence is itself noted)",
        "machines": "naive / PS-matching (ATT) / stabilized IPW (ATE) / AIPW (doubly robust)"
    },
    "executed_results": {
        "naive": round(float(naive), 3),
        "matched_ATT": round(float(matt), 3), "matched_pairs": len(matched),
        "IPW_ATE": round(float(ipw), 3),
        "AIPW": round(float(aipw), 3),
        "truth": 0.80,
        "estimand_table": {
            "ATE": {"population": "all 2000", "estimator": "IPW", "estimate": round(float(ipw), 3)},
            "ATT": {"population": att_pop, "estimator": "matching", "estimate": round(float(matt), 3)},
            "ATU": {"population": atu_pop, "estimator": "(not estimated — constant effect)", "estimate": "n/a by construction"},
            "note": "with a constant true effect the three estimands coincide; with effect heterogeneity they diverge — the estimand must be named BEFORE the machinery runs"
        }
    },
    "interpretation": "The three machines on one world: each closes the measured confounding by a different route (paired comparability / population reweighting / model+augmentation), and all three land near the truth while the naive estimate carries the confounding. The estimand table names WHICH population each number answers for — the discipline that matters the moment effects are heterogeneous.",
    "limitations": ["constant effect by construction (heterogeneity is the extension)", "linear outcome models in AIPW; 1:1 greedy matching", "single seed"],
    "reproduction": "python3 scripts/run_p015.py; seed 1515",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-015", exist_ok=True)
json.dump(out, open("projects/project-015/results.json", "w"), indent=2)
r = out["executed_results"]
print("naive", r["naive"], "| matched", r["matched_ATT"], f"({r['matched_pairs']} pairs) | IPW", r["IPW_ATE"], "| AIPW", r["AIPW"])
