#!/usr/bin/env python3
"""P-014 — propensity score matching, executed: the full PS machinery on a
seeded synthetic observational world (truth 0.80): logistic PS by Newton,
1:1 nearest-neighbor matching with caliper, the balance table (SMD before/
after) BEFORE outcomes, then the matched ATT estimate. Records results.json."""
import json, os, math
import numpy as np

rng = np.random.default_rng(31415)
N = 2000
X1 = rng.normal(0, 1, N)
X2 = (rng.random(N) < 0.4).astype(float)
T = (rng.random(N) < 1 / (1 + np.exp(-(1.0 * X1 + 0.8 * X2)))).astype(int)
Y = 0.8 * T + 0.7 * X1 + 0.5 * X2 + rng.normal(0, 1, N)

# --- PS via Newton-Raphson ---
b = np.zeros(3)
for _ in range(40):
    z = b[0] + b[1] * X1 + b[2] * X2
    p = 1 / (1 + np.exp(-z))
    W = p * (1 - p)
    g = np.array([np.sum(T - p), np.sum((T - p) * X1), np.sum((T - p) * X2)])
    H = np.zeros((3, 3))
    for i in range(N):
        xi = np.array([1, X1[i], X2[i]])
        H += W[i] * np.outer(xi, xi)
    step = np.linalg.solve(H, g)
    b += step
    if np.abs(step).sum() < 1e-9:
        break
e = 1 / (1 + np.exp(-(b[0] + b[1] * X1 + b[2] * X2)))

# --- naive ---
naive = Y[T == 1].mean() - Y[T == 0].mean()

# --- SMD helper (before outcomes!) ---
def smd(x1v, x0v):
    return (x1v.mean() - x0v.mean()) / math.sqrt((x1v.var() + x0v.var()) / 2)

smd_before = {"X1": smd(X1[T == 1], X1[T == 0]), "X2": smd(X2[T == 1], X2[T == 0])}

# --- 1:1 nearest-neighbor on logit-e with caliper 0.2 ---
logit = np.log(e / (1 - e))
idxT = np.where(T == 1)[0]
idxU = np.where(T == 0)[0]
matched = []
used = set()
for i in idxT:
    best, bestd = -1, 0.21
    for j in idxU:
        if j in used: continue
        d = abs(logit[i] - logit[j])
        if d < bestd:
            bestd, best = d, j
            if d < 1e-9: break
    if best >= 0:
        used.add(best)
        matched.append((i, best))
mtY = np.array([Y[i] for i, _ in matched])
muY = np.array([Y[j] for _, j in matched])
att = float(mtY.mean() - muY.mean())

# --- balance after matching ---
mX1t = np.array([X1[i] for i, _ in matched]); mX1u = np.array([X1[j] for _, j in matched])
mX2t = np.array([X2[i] for i, _ in matched]); mX2u = np.array([X2[j] for _, j in matched])
smd_after = {"X1": smd(mX1t, mX1u), "X2": smd(mX2t, mX2u)}

out = {

    "data_kind": "synthetic",
    "project": "P-014 — propensity score matching",
    "declared_design": {
        "world": "synthetic observational study (labeled educational): N=2000, confounders X1 (continuous) + X2 (binary) driving both T and Y; TRUE ATT = 0.80 by construction",
        "machinery": "logistic PS via Newton-Raphson; 1:1 nearest-neighbor matching on the logit with caliper 0.2; SMD balance computed BEFORE outcomes; matched ATT"
    },
    "executed_results": {
        "naive_difference": round(float(naive), 3),
        "matched_pairs": len(matched),
        "balance_before": {k: round(v, 3) for k, v in smd_before.items()},
        "balance_after": {k: round(v, 3) for k, v in smd_after.items()},
        "matched_ATT": round(att, 3),
        "truth": 0.8
    },
    "interpretation": "Balance before outcomes: the SMD table shows the confounding (X1 especially) and its closure in the matched set — the ATT estimate is only readable after the balance rows, which is the pre-outcome discipline. The naive-vs-matched gap is the confounding removed; the remaining distance from truth is the matched set's sampling noise.",
    "limitations": ["1:1 greedy matching (optimal matching exists; caliper fixed at 0.2 on the logit)", "binary exposure, continuous outcome", "no unmeasured confounding by construction — the assumption the real world never grants"],
    "reproduction": "python3 scripts/run_p014.py; seed 31415",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-014", exist_ok=True)
json.dump(out, open("projects/project-014/results.json", "w"), indent=2)
r = out["executed_results"]
print("naive:", r["naive_difference"], "| matched pairs:", r["matched_pairs"])
print("SMD X1:", r["balance_before"]["X1"], "->", r["balance_after"]["X1"])
print("SMD X2:", r["balance_before"]["X2"], "->", r["balance_after"]["X2"])
print("ATT:", r["matched_ATT"], "vs truth 0.80")
