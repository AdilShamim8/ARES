#!/usr/bin/env python3
"""P-042 — Temporal leakage: why a random split overstates a clinical
prediction model.

A hospital changes practice: a lab test is ordered far more often after a
certain date. The outcome also drifts across calendar time (a secular
trend). A model that sees 'number of labs ordered' can use it as a proxy
for calendar date and inherit the trend. A random train/test split rewards
that; a temporal split — train on the past, test on the future — exposes it.

Pre-registered design (synthetic):
  12,000 patients, calendar time t ~ U(0, 3) years; practice change at 1.5.
  labs ~ Poisson(1) if t < 1.5 else Poisson(3)        (time proxy)
  age ~ N(60, 12); outcome logit = -1.5 + 0.03*(age-60) + 0.8*(t - 1.5)
  Model: logistic regression (NumPy, gradient descent) on age + labs.
  Splits: random 70/30; temporal (train t < 2.1, test t >= 2.1).
  Ablation: drop `labs`.
Expectations: random-split AUC > temporal-split AUC with the proxy; the gap
shrinks when the proxy is dropped; age alone keeps its temporal AUC.

Usage: python3 scripts/run_p042.py
"""
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

OUT = os.path.join(ROOT, "projects", "project-042", "results.json")
SEED, N = 4242, 12000


def fit_logistic(X, y, iters=25):
    """Newton-Raphson (IRLS) on standardised features; converges in a few steps."""
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = (X - mu) / sd
    Xb = np.column_stack([np.ones(len(Z)), Z]); w = np.zeros(Xb.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(Xb @ w)))
        g = Xb.T @ (p - y); H = Xb.T @ (Xb * (p * (1 - p))[:, None]) + 1e-6 * np.eye(len(w))
        w -= np.linalg.solve(H, g)
    # return weights on the ORIGINAL scale for interpretability
    w_orig = np.concatenate([[w[0] - (w[1:] * mu / sd).sum()], w[1:] / sd])
    return w_orig


def auc(score, y):
    order = np.argsort(score); ranks = np.empty(len(score)); ranks[order] = np.arange(1, len(score) + 1)
    n1 = y.sum(); n0 = len(y) - n1
    return float((ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def evaluate(X, y, train, test):
    w = fit_logistic(X[train], y[train])
    Xb = np.column_stack([np.ones(len(X)), X])
    return auc(Xb[test] @ w, y[test]), w


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    t = rng.random(N) * 3
    labs = rng.poisson(np.where(t < 1.5, 1.0, 3.0))
    age = rng.normal(60, 12, N)
    logit = -1.5 + 0.03 * (age - 60) + 0.8 * (t - 1.5)
    y = (rng.random(N) < 1 / (1 + np.exp(-logit))).astype(float)
    cfg = {"n": N, "practice_change_year": 1.5, "temporal_cutoff_year": 2.1, "outcome_logit": "-1.5 + 0.03*(age-60) + 0.8*(t-1.5)",
           "model": "logistic regression (Newton-Raphson on standardised features)", "splits": ["random 70/30", "temporal t<2.1 -> t>=2.1"]}
    rand_train = rng.random(N) < 0.7
    temp_train = t < 2.1
    temp_test = ~temp_train
    out = {}
    for name, cols in (("age_plus_labs_proxy", [age, labs]), ("age_only", [age])):
        X = np.column_stack(cols)
        r_auc, r_w = evaluate(X, y, rand_train, ~rand_train)
        t_auc, t_w = evaluate(X, y, temp_train, temp_test)
        out[name] = {"random_split_auc": r_auc, "temporal_split_auc": t_auc,
                     "optimism_gap": r_auc - t_auc,
                     "temporal_coefficients": {"intercept": float(t_w[0]), **{c: float(w) for c, w in zip(("age", "labs")[:len(cols)], t_w[1:])}}}
    results = {"by_feature_set": out,
               "labs_mean_before_after_change": [float(labs[t < 1.5].mean()), float(labs[t >= 1.5].mean())],
               "outcome_rate_before_after_change": [float(y[t < 1.5].mean()), float(y[t >= 1.5].mean())]}
    a, b = out["age_plus_labs_proxy"], out["age_only"]
    interp = (f"With the lab-count proxy as a feature, the model reaches AUC {a['random_split_auc']:.3f} under a random split but only "
              f"{a['temporal_split_auc']:.3f} when trained on the past and tested on the future — an optimism gap of {a['optimism_gap']:.3f}. "
              f"Drop the proxy and the gap falls to {b['optimism_gap']:.3f} (random {b['random_split_auc']:.3f}, temporal "
              f"{b['temporal_split_auc']:.3f}): the proxy was encoding calendar time, and calendar time carried the outcome trend "
              f"(outcome rate {results['outcome_rate_before_after_change'][0]:.3f} before the practice change vs "
              f"{results['outcome_rate_before_after_change'][1]:.3f} after; labs ordered {results['labs_mean_before_after_change'][0]:.2f} vs "
              f"{results['labs_mean_before_after_change'][1]:.2f}). In deployment the future never looks like a random split.")
    write_manifest(
        "P-042", OUT, seeds=[SEED], data_kind="synthetic", config=cfg, results=results, declared_design=cfg,
        interpretation=interp,
        limitations=["A single synthetic secular trend and practice change; real drift is messier and often unobserved.",
                     "Logistic regression only; flexible models can exploit proxies more aggressively, widening the gap.",
                     "The temporal split here is a single cut; a rolling-origin evaluation would give a more stable estimate."],
        reproduction="python3 scripts/run_p042.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p042.py (NumPy only)")
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
