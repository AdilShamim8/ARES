#!/usr/bin/env python3
"""P-039 — Selective prediction: when does abstaining on confidence remove
the harmful errors?

An AI system may abstain ("I don't know") when its confidence is below a
threshold. Whether that protects users depends on whether the confidence is
calibrated. This experiment measures the risk-coverage trade-off for an
overconfident scorer and for a calibrated one, and counts the errors that
matter most: confident errors.

Pre-registered design (synthetic, truth known):
  10,000 items; true correctness y ~ Bernoulli(0.7); the model's own score
  s ~ Beta, informative about y (AUC ~0.8). Two confidences:
    calibrated:   c_cal = P(y=1 | s)   (isotonic-like, constructed exactly)
    overconfident c_over = clip(0.5 + 1.6*(c_cal - 0.5), 0, 1)
  Abstain when c < tau; sweep tau. Metrics: coverage, selective risk (error
  rate among answered), confident errors (errors with c >= 0.9) per 1,000,
  area under the risk-coverage curve (AURC; lower is better).
Expectations: at equal coverage the calibrated scorer has lower risk; the
overconfident scorer leaves more confident errors at every coverage.

Usage: python3 scripts/run_p039.py
"""
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

OUT = os.path.join(ROOT, "projects", "project-039", "results.json")
SEED, N = 3939, 10000
TAUS = [0.50, 0.60, 0.70, 0.80, 0.90, 0.95]


def auc(score, y):
    order = np.argsort(score)
    ranks = np.empty(len(score)); ranks[order] = np.arange(1, len(score) + 1)
    n1 = y.sum(); n0 = len(y) - n1
    return float((ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def sweep(c, y):
    rows = []
    for tau in TAUS:
        answered = c >= tau
        cov = float(answered.mean())
        risk = float(1 - y[answered].mean()) if answered.any() else float("nan")
        conf_err = float(((c >= 0.9) & (y == 0)).sum() / N * 1000)
        rows.append({"tau": tau, "coverage": cov, "selective_risk": risk, "confident_errors_per_1000": conf_err})
    # AURC: integrate risk over coverage via the full ranking by c
    order = np.argsort(-c); ys = y[order]
    risks = np.cumsum(1 - ys) / np.arange(1, N + 1)
    return rows, float(risks.mean())


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    y = rng.random(N) < 0.7
    # informative score: correct items tend to score higher
    s = np.where(y, rng.beta(5, 2, N), rng.beta(2, 5, N))
    # exact calibration by binning s and replacing with the empirical P(y=1 | bin)
    bins = np.minimum((s * 50).astype(int), 49)
    c_cal = np.zeros(N)
    for b in range(50):
        m = bins == b
        c_cal[m] = y[m].mean() if m.any() else 0.5
    c_over = np.clip(0.5 + 1.6 * (c_cal - 0.5), 0, 1)
    cfg = {"n": N, "prevalence": 0.7, "taus": TAUS, "overconfidence_stretch": 1.6,
           "score_model": "Beta(5,2) for correct, Beta(2,5) for incorrect; calibration by 50 equal-width bins",
           "expected_value_of_abstention": "calibration"}
    cal_rows, aurc_cal = sweep(c_cal, y)
    over_rows, aurc_over = sweep(c_over, y)
    # ECE (15 bins) for both
    def ece(c):
        e = 0.0
        for b in range(15):
            m = (c >= b / 15) & (c < (b + 1) / 15 + (1e-9 if b == 14 else 0))
            if m.any():
                e += m.mean() * abs(y[m].mean() - c[m].mean())
        return float(e)
    results = {"score_auc": auc(s, y),
               "calibrated": {"ece": ece(c_cal), "aurc": aurc_cal, "sweep": cal_rows},
               "overconfident": {"ece": ece(c_over), "aurc": aurc_over, "sweep": over_rows},
               "harmless_errors_per_1000_at_full_coverage": float((y == 0).sum() / N * 1000)}
    cr = {r["tau"]: r for r in cal_rows}; orr = {r["tau"]: r for r in over_rows}
    interp = (f"With a calibrated confidence, abstaining below 0.80 answers {cr[0.8]['coverage']:.0%} of items at "
              f"{cr[0.8]['selective_risk']:.1%} error and leaves {cr[0.8]['confident_errors_per_1000']:.1f} confident errors per 1,000. "
              f"With the same model and an overconfident confidence (ECE {results['overconfident']['ece']:.3f} vs "
              f"{results['calibrated']['ece']:.3f}), the same threshold answers {orr[0.8]['coverage']:.0%} at "
              f"{orr[0.8]['selective_risk']:.1%} error and leaves {orr[0.8]['confident_errors_per_1000']:.1f} confident errors — "
              f"the threshold no longer means what it says. Abstention is only as safe as the calibration underneath it; "
              f"AURC {aurc_cal:.3f} (calibrated) vs {aurc_over:.3f} (overconfident).")
    write_manifest(
        "P-039", OUT, seeds=[SEED], data_kind="synthetic", config=cfg, results=results, declared_design=cfg,
        interpretation=interp,
        limitations=["Confidence is constructed exactly calibrated in one condition — real post-hoc calibration (isotonic, temperature scaling) is itself estimated and imperfect.",
                     "A single threshold on confidence; cost-sensitive deployment would also weigh the cost of abstaining against the cost of an error.",
                     "Binary correctness with one prevalence; class imbalance changes which errors dominate the confident-error count."],
        reproduction="python3 scripts/run_p039.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p039.py (NumPy only)")
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
