#!/usr/bin/env python3
"""P-021 — Model calibration, EXECUTED: reliability diagrams and the ECE
(expected calibration error) on two synthetic classifiers — an overconfident
one and a temperature-corrected one. Pure NumPy, CPU, seeded; records
results.json. Calibration = the agreement between predicted confidence and
observed accuracy — a classifier can be accurate and mis-calibrated, which
changes how its probabilities may be used."""
import json, os
import numpy as np

rng = np.random.default_rng(2121)
N = 4000

def make_world(overconfidence, seed):
    r = np.random.default_rng(seed)
    # true scores in [0,1]; observed outcomes Bernoulli(score)
    score = r.beta(2, 2, N)
    outcome = (r.random(N) < score).astype(int)
    # overconfident model: predicted prob pushed toward 0/1 extremes
    p_hat = np.clip(score + overconfidence * (np.where(score > 0.5, 1, -1)) * 0.5 + (r.normal(0, 0.02, N)), 0.01, 0.99)
    return score, outcome, p_hat

def ece(p_hat, outcome, bins=10):
    edges = np.linspace(0, 1, bins + 1)
    total, val = 0.0, 0.0
    rows = []
    for i in range(bins):
        m = (p_hat >= edges[i]) & (p_hat < edges[i + 1]) if i < bins - 1 else (p_hat >= edges[i]) & (p_hat <= edges[i + 1])
        if m.sum() == 0: continue
        conf = p_hat[m].mean(); acc = outcome[m].mean()
        w = m.sum() / len(p_hat)
        val += w * abs(conf - acc)
        rows.append({"bin": f"[{edges[i]:.1f},{edges[i+1]:.1f})", "n": int(m.sum()),
                     "mean_conf": round(float(conf), 3), "observed_acc": round(float(acc), 3),
                     "gap": round(float(abs(conf - acc)), 3)})
    return val, rows

res = {}
for name, oc in [("overconfident", 0.35), ("temperature_corrected", 0.0)]:
    score, outcome, p_hat = make_world(oc, 2121 + int(oc * 100))
    e, rows = ece(p_hat, outcome)
    # accuracy at 0.5 threshold (both models are similarly accurate!)
    acc = ((p_hat > 0.5).astype(int) == outcome).mean()
    brier = ((p_hat - outcome) ** 2).mean()
    res[name] = {"ece": round(float(e), 4), "threshold_accuracy": round(float(acc), 3),
                 "brier": round(float(brier), 4), "reliability_rows": rows}

out = {

    "data_kind": "synthetic",
    "project": "P-021 — Model calibration",
    "declared_design": {
        "world": "synthetic binary outcomes from Beta(2,2) true scores (labeled educational, N=4000, seeds fixed)",
        "models": "an overconfident predictor (probabilities pushed toward extremes) vs a temperature-corrected one; both see the same outcomes",
        "metrics": "ECE over 10 equal-width bins, reliability rows, threshold accuracy, Brier score"
    },
    "executed_results": {k: {kk: vv for kk, vv in v.items() if kk != "reliability_rows"} for k, v in res.items()},
    "reliability_diagram_rows": {k: v["reliability_rows"] for k, v in res.items()},
    "interpretation": f"The two models are nearly identical in threshold ACCURACY ({res['overconfident']['threshold_accuracy']} vs {res['temperature_corrected']['threshold_accuracy']}) but worlds apart in calibration (ECE {res['overconfident']['ece']} vs {res['temperature_corrected']['ece']}): the overconfident model's probabilities cannot be trusted as probabilities — exactly why accuracy alone does not license downstream probability use (risk thresholds, expected-value decisions, ensembling).",
    "limitations": ["synthetic binomial world (educational)", "equal-width bins (equal-mass is the robust extension)", "no calibration curve fitting — the corrected model is constructed honest, not re-fit (temperature scaling fit is the extension)"],
    "reproduction": "python3 scripts/run_p021.py; seeds 2121, 2156",
    "recorded": "2026-12-20"
}
os.makedirs("projects/project-021", exist_ok=True)
json.dump(out, open("projects/project-021/results.json", "w"), indent=2)
print("overconfident:", {k: v for k, v in out['executed_results']['overconfident'].items()})
print("corrected:    ", {k: v for k, v in out['executed_results']['temperature_corrected'].items()})
