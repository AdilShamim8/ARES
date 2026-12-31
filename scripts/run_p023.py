#!/usr/bin/env python3
"""P-023 — Shortcut learning, EXECUTED: a classifier latches onto a spurious
feature (a watermark correlated with the label in training, absent at
deployment) instead of the real signal. Two models compared on the same
data: shortcut-available vs shortcut-removed. Records results.json."""
import json, os
import numpy as np

rng = np.random.default_rng(2323)

N, M = 3000, 2000
d = 8

def make_split(n, shortcut_on, seed):
    r = np.random.default_rng(seed)
    # true signal: feature 0 carries the label
    y = r.integers(0, 2, n)
    X = r.normal(0, 1, (n, d))
    X[:, 0] = 1.6 * (2 * y - 1) + r.normal(0, 1, n)   # real signal, noisy
    if shortcut_on:
        # watermark in feature 7: bright iff label 1 (90% of the time)
        X[:, 7] = np.where(y == 1, 1.0, -1.0) * (r.random(n) < 0.9) + r.normal(0, 0.15, n)
    else:
        X[:, 7] = r.normal(0, 1, n)  # noise only
    return X, y.astype(float)

def fit_logistic(X, y, iters=80):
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

# --- the shortcut world: train WITH the watermark available ---
Xtr_s, ytr_s = make_split(N, True, 2323)
b_short = fit_logistic(Xtr_s, ytr_s)

# --- the honest world: train with feature 7 as noise ---
Xtr_h, ytr_h = make_split(N, False, 2324)
b_honest = fit_logistic(Xtr_h, ytr_h)

# --- evaluation worlds: deployment has NO shortcut ---
def eval_on(b, X, y):
    p = predict(b, X)
    return round(float(((p > 0.5).astype(int) == y).mean()), 3)

Xte_short, yte_short = make_split(M, True, 2333)   # shortcut present (train-like)
Xte_clean, yte_clean = make_split(M, False, 2344)  # shortcut absent (deployment)

res = {
    "shortcut_model_on_shortcut_world": eval_on(b_short, Xte_short, yte_short),
    "shortcut_model_on_clean_world": eval_on(b_short, Xte_clean, yte_clean),
    "honest_model_on_clean_world": eval_on(b_honest, Xte_clean, yte_clean),
    "honest_model_on_shortcut_world": eval_on(b_honest, Xte_short, yte_short),
    "shortcut_model_feature7_weight": round(float(b_short[8]), 3),
    "shortcut_model_feature0_weight": round(float(b_short[1]), 3),
    "honest_model_feature0_weight": round(float(b_honest[1]), 3),
}

out = {

    "data_kind": "synthetic",
    "project": "P-023 — Shortcut learning",
    "declared_design": {
        "world": "synthetic binary classification (labeled educational): feature 0 = the real (noisy) signal; feature 7 = a watermark spuriously correlated with the label in training (90% fidelity), absent in the deployment world",
        "models": "a shortcut-available model vs a shortcut-removed model on identical signals; evaluation on a train-like world AND the deployment world"
    },
    "executed_results": res,
    "interpretation": f"The shortcut model scores {res['shortcut_model_on_shortcut_world']} where the watermark exists and collapses to {res['shortcut_model_on_clean_world']} where it does not — a {round((res['shortcut_model_on_shortcut_world'] - res['shortcut_model_on_clean_world']) * 100, 1)}pp deployment drop that no in-distribution test predicts. Its feature-7 weight ({res['shortcut_model_feature7_weight']}) dwarfs its feature-0 weight ({res['shortcut_model_feature0_weight']}): the learner took the reliable-but-wrong feature over the noisy-but-real one — reliability beats signal when you let it. The honest model's numbers barely move across worlds.",
    "limitations": ["synthetic single-shortcut world (real shortcuts compound: background, watermark, font, site)", "logistic learner (deep nets find subtler shortcuts — the lesson transfers, the demonstration is toy)", "no mitigation applied (group-balanced training / shortcut removal is the extension)"],
    "reproduction": "python3 scripts/run_p023.py; seeds 2323-2344",
    "recorded": "2026-12-20"
}
os.makedirs("projects/project-023", exist_ok=True)
json.dump(out, open("projects/project-023/results.json", "w"), indent=2)
for k, v in res.items():
    print(f"  {k}: {v}")
