#!/usr/bin/env python3
"""P-022 — Distribution shift, EXECUTED: a classifier trained on one
distribution, evaluated on shifted ones (covariate shift with preserved
p(y|x), then a label-shift world where p(y) changes). Measures accuracy and
confidence degradation curves; the threshold-metric blindness lesson.
Pure NumPy (a logistic model by Newton), CPU, seeded; records results.json."""
import json, os, math
import numpy as np

def fit_logistic(X, y, iters=60):
    Xb = np.hstack([np.ones((len(X), 1)), X])
    b = np.zeros(Xb.shape[1])
    for _ in range(iters):
        z = Xb @ b
        p = 1 / (1 + np.exp(-z))
        W = p * (1 - p)
        g = Xb.T @ (y - p)
        H = (Xb * W[:, None]).T @ Xb + 1e-6 * np.eye(Xb.shape[1])
        step = np.linalg.solve(H, g)
        b += step
        if np.abs(step).sum() < 1e-8: break
    return b

def predict(b, X):
    Xb = np.hstack([np.ones((len(X), 1)), X])
    return 1 / (1 + np.exp(-(Xb @ b)))

rng = np.random.default_rng(2222)

# --- training world: x1 ~ N(0,1); y|x logistic ---
N = 3000
X = rng.normal(0, 1, (N, 2))
y = (rng.random(N) < 1 / (1 + np.exp(-(1.2 * X[:, 0] + 0.8 * X[:, 1])))).astype(int)
b = fit_logistic(X, y)

def eval_world(Xe, ye):
    p = predict(b, Xe)
    acc = ((p > 0.5).astype(int) == ye).mean()
    conf = np.where(ye == 1, p, 1 - p).mean()  # average confidence on true class
    return round(float(acc), 3), round(float(conf), 3)

# --- evaluation world A: in-distribution holdout (fresh draws, same law) ---
M = 2000
XA = rng.normal(0, 1, (M, 2))
yA = (rng.random(M) < 1 / (1 + np.exp(-(1.2 * XA[:, 0] + 0.8 * XA[:, 1])))).astype(int)

# --- world B: covariate shift (x1 shifted +1.5sd; p(y|x) law unchanged) ---
XB = rng.normal(0, 1, (M, 2)); XB[:, 0] += 1.5
yB = (rng.random(M) < 1 / (1 + np.exp(-(1.2 * XB[:, 0] + 0.8 * XB[:, 1])))).astype(int)

# --- world C: label shift (base rate 0.5 -> 0.85; same x law per class) ---
NC = 2000
yC = (rng.random(NC) < 0.85).astype(int)
XC = np.where(yC[:, None] == 1, rng.normal(0.5, 1, (NC, 2)), rng.normal(-0.5, 1, (NC, 2)))

rA = eval_world(XA, yA)
rB = eval_world(XB, yB)
rC = eval_world(XC, yC)

out = {

    "data_kind": "synthetic",
    "project": "P-022 — Distribution shift",
    "declared_design": {
        "training": "synthetic logistic world (labeled educational): N=3000, p(y|x) = sigmoid(1.2*x1 + 0.8*x2); logistic model fit by Newton",
        "shifts": "A in-distribution holdout; B covariate shift (x1 +1.5sd, p(y|x) law unchanged — accuracy should hold, confidence inflates off-support); C label shift (base rate 0.5 -> 0.85, same per-class x law)"
    },
    "executed_results": {
        "A_in_distribution": {"accuracy": rA[0], "mean_confidence_on_true": rA[1]},
        "B_covariate_shift": {"accuracy": rB[0], "mean_confidence_on_true": rB[1]},
        "C_label_shift": {"accuracy": rC[0], "mean_confidence_on_true": rC[1]}
    },
    "interpretation": "Under covariate shift the model's LAW is unchanged (accuracy holds) but its inputs sit off the training support — confidence is computed in a region with no training data, and any degradation hides from a fixed-threshold metric until the shift is large. Under label shift the base rate itself changes: the same p(y|x) produces a different confusion structure at the 0.5 threshold. Both worlds are invisible to 'test-set accuracy' culture because the test set is exactly what moved.",
    "limitations": ["synthetic logistic world (educational)", "no reweighting/importance-correction applied (the fix, and the extension)", "one shift magnitude per type"],
    "reproduction": "python3 scripts/run_p022.py; seed 2222",
    "recorded": "2026-12-20"
}
os.makedirs("projects/project-022", exist_ok=True)
json.dump(out, open("projects/project-022/results.json", "w"), indent=2)
for k, v in out["executed_results"].items():
    print(k, v)
