#!/usr/bin/env python3
"""P-043 — Label noise: the metric that hides it.

Test labels are never perfect. This experiment corrupts the labels of an
imbalanced classification task and asks which common metric reveals the
damage — and which one can *improve* as the labels get worse.

Pre-registered design (synthetic):
  5% positive prevalence; a fixed model with sensitivity 0.80 and
  specificity 0.90 (so its true accuracy is 0.895 and its balanced
  accuracy is 0.850). Test labels are then flipped:
    symmetric noise:   a fraction e of ALL labels flipped
    asymmetric noise:  positives labelled negative at rate e (the common
                       "missed case" pattern), negatives untouched.
  Metrics computed against the CORRUPTED labels (what a practitioner would
  see): accuracy, balanced accuracy, F1, Cohen's kappa. 10,000 items per
  cell, 200 repetitions, seed 4343.
Two models: competent (sensitivity 0.80) and conservative (0.40).
Expectations: under asymmetric noise accuracy hides the damage for the
competent model and RISES for the conservative one, while F1 and kappa
fall; symmetric noise drags every metric toward chance.

Usage: python3 scripts/run_p043.py
"""
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

OUT = os.path.join(ROOT, "projects", "project-043", "results.json")
SEED, N, R = 4343, 10000, 200
MODELS = {"competent": (0.80, 0.90), "conservative": (0.40, 0.97)}   # (sensitivity, specificity)
PREV = 0.05
EPS = [0.0, 0.05, 0.10, 0.20, 0.30]


def metrics(y, pred):
    tp = np.sum((y == 1) & (pred == 1)); tn = np.sum((y == 0) & (pred == 0))
    fp = np.sum((y == 0) & (pred == 1)); fn = np.sum((y == 1) & (pred == 0))
    acc = (tp + tn) / len(y)
    tpr = tp / max(tp + fn, 1); tnr = tn / max(tn + fp, 1)
    bal = (tpr + tnr) / 2
    f1 = 2 * tp / max(2 * tp + fp + fn, 1)
    p1 = (tp + fp) / len(y); pe = ((tp + fn) / len(y)) * p1 + ((tn + fp) / len(y)) * (1 - p1)
    kappa = (acc - pe) / (1 - pe) if pe < 1 else 0.0
    return {"accuracy": float(acc), "balanced_accuracy": float(bal), "f1": float(f1), "kappa": float(kappa)}


def cell(rng, e, kind, sens, spec):
    y = (rng.random(N) < PREV).astype(int)
    pred = np.where(y == 1, rng.random(N) < sens, rng.random(N) < (1 - spec)).astype(int)
    if kind == "symmetric":
        flip = rng.random(N) < e
    else:
        flip = (y == 1) & (rng.random(N) < e)
    y_obs = np.where(flip, 1 - y, y)
    return metrics(y_obs, pred)


def main():
    t0 = time.time()
    cfg = {"n": N, "repetitions": R, "prevalence": PREV, "models": MODELS,
           "noise_rates": EPS, "noise_kinds": ["symmetric", "asymmetric"],
           "truth": {m: {"accuracy": PREV * se + (1 - PREV) * sp, "balanced_accuracy": (se + sp) / 2} for m, (se, sp) in MODELS.items()}}
    out = {}
    for mname, (sens, spec) in MODELS.items():
        out[mname] = {}
        for kind in ("symmetric", "asymmetric"):
            rows = {}
            for e in EPS:
                rng = np.random.default_rng(SEED + int(e * 100) + (0 if kind == "symmetric" else 1000) + (0 if mname == "competent" else 5000))
                ms = [cell(rng, e, kind, sens, spec) for _ in range(R)]
                rows[str(e)] = {k: float(np.mean([mm[k] for mm in ms])) for k in ms[0]}
            out[mname][kind] = rows
    results = {"metrics_against_corrupted_labels": out, "true_metrics_against_clean_labels": cfg["truth"]}
    c0, c30 = out["competent"]["asymmetric"]["0.0"], out["competent"]["asymmetric"]["0.3"]
    v0, v30 = out["conservative"]["asymmetric"]["0.0"], out["conservative"]["asymmetric"]["0.3"]
    s30 = out["competent"]["symmetric"]["0.3"]
    rises = v30["accuracy"] > v0["accuracy"]
    interp = (f"With a competent model (sensitivity 0.80), hiding 30% of the positives in the test labels barely moves accuracy "
              f"({c0['accuracy']:.3f} → {c30['accuracy']:.3f}) while F1 falls from {c0['f1']:.3f} to {c30['f1']:.3f} and kappa from "
              f"{c0['kappa']:.3f} to {c30['kappa']:.3f} — accuracy hides most of the damage. With a conservative model (sensitivity 0.40) the "
              f"same corruption makes measured accuracy {'RISE' if rises else 'fall'} from {v0['accuracy']:.3f} to {v30['accuracy']:.3f} while "
              f"kappa falls from {v0['kappa']:.3f} to {v30['kappa']:.3f}: hiding positives rewards a model that finds few of them. Symmetric 30% "
              f"noise drags every metric toward chance (competent model: accuracy {s30['accuracy']:.3f}, kappa {s30['kappa']:.3f}). "
              f"Pre-registered expectation revised: accuracy rises only when sensitivity is below 0.5; the first draft assumed it always would.")
    write_manifest(
        "P-043", OUT, seeds=[SEED], data_kind="synthetic", config=cfg, results=results, declared_design=cfg,
        interpretation=interp,
        limitations=["A fixed synthetic model and classifier-free labels; real label noise is correlated with features and with difficulty.",
                     "Metrics are computed against corrupted labels by construction — that is what a practitioner sees, not the model's true performance.",
                     "One prevalence (5%); the direction of the accuracy artefact depends on it."],
        reproduction="python3 scripts/run_p043.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p043.py (NumPy only)")
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
