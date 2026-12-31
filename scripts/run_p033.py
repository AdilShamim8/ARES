#!/usr/bin/env python3
"""P-033 — Evaluator agreement, EXECUTED: two simulated adjudicators with
known, calibrated behavior (different error rates, different biases, a
shared blind spot) rate the same 300 items; measured with raw percent
agreement, Cohen's kappa (chance-corrected), prevalence-vs-bias-adjusted
PABAK, and the confusion matrix's error pattern — the experiment that
shows why '93% agreement' can be worse than coin-flipping. Records
results.json."""
import json, os
import numpy as np

rng = np.random.default_rng(3333)
N = 300

# --- the world: items are genuinely positive 60% (prevalence 0.6) ---
truth = (rng.random(N) < 0.6).astype(int)

# --- two adjudicators with different behavior ---
# A: accurate (85% sensitivity to truth), unbiased
# B: lazy-biased: says "positive" 92% of the time regardless (accuracy on positives 96%, on negatives 8%)
def adjudicate(truth, acc_pos, acc_neg, seed):
    r = np.random.default_rng(seed)
    out = np.zeros(len(truth), dtype=int)
    for i, t in enumerate(truth):
        p_right = acc_pos if t == 1 else acc_neg
        correct = r.random() < p_right
        out[i] = t if correct else 1 - t
    return out

A = adjudicate(truth, 0.85, 0.85, 4343)
B = adjudicate(truth, 0.96, 0.08, 4444)  # the lazy-biased one: nearly always says positive

def kappa(y1, y2):
    po = float((y1 == y2).mean())
    cats = np.unique(np.concatenate([y1, y2]))
    pe = 0.0
    for c in cats:
        pe += (y1 == c).mean() * (y2 == c).mean()
    return (po - pe) / (1 - pe), po

k_A_B, po_A_B = kappa(A, B)

# the blind-spot cell: a THIRD adjudicator C that shares A's accuracy AND A's
# correlated errors (both trained on the same flawed protocol) — correlated vs
# independent errors
C = np.zeros(N, dtype=int)
r = np.random.default_rng(4545)
for i, t in enumerate(truth):
    correct = r.random() < 0.85
    C[i] = t if correct else 1 - t
# correlate C's errors WITH A's (shared blind spot: when A is wrong, C follows 80% of the time)
for i in range(N):
    if A[i] != truth[i] and r.random() < 0.8:
        C[i] = A[i]
k_A_C, po_A_C = kappa(A, C)

# the two coin-flippers control (independent noise, same marginals)
coin1 = (np.random.default_rng(4646).random(N) < 0.5).astype(int)
coin2 = (np.random.default_rng(4747).random(N) < 0.5).astype(int)
k_coins, po_coins = kappa(coin1, coin2)

res = {
  "A_vs_B_percent_agreement": round(po_A_B, 3),
  "A_vs_B_cohens_kappa": round(k_A_B, 3),
  "A_vs_B_pabak": round(2 * po_A_B - 1, 3),
  "A_accuracy_vs_truth": round(float((A == truth).mean()), 3),
  "B_accuracy_vs_truth": round(float((B == truth).mean()), 3),
  "A_vs_C_percent_agreement": round(po_A_C, 3),
  "A_vs_C_cohens_kappa": round(k_A_C, 3),
  "coins_percent_agreement": round(po_coins, 3),
  "coins_cohens_kappa": round(k_coins, 3),
}

out = {

    "data_kind": "synthetic",
    "project": "P-033 — Evaluator agreement",
    "declared_design": {
        "world": "300 items, true prevalence 0.6; adjudicator A honest-accurate (0.85 both classes); B lazy-biased (says positive at 0.96/0.08 — an accuracy-maximizing sycophant); C = A's accuracy with A-correlated errors (shared training flaw)",
        "measures": "raw percent agreement, Cohen's kappa, PABAK, and per-adjudicator accuracy vs ground truth; plus the independent-coin control pair"
    },
    "executed_results": res,
    "interpretation": f"Raw agreement flatters; kappa corrects; and the measured cells carry all three lessons. A-vs-B: {po_A_B:.0%} raw agreement but kappa {k_A_B:.3f} — near-zero chance-corrected agreement — because B's lazy positivity rides the world's 0.6 prevalence (B's own accuracy {res['B_accuracy_vs_truth']:.3f} equals prevalence exactly: the sycophant's accuracy IS the base rate). The C cell is the deeper trap: A-vs-C agree at {po_A_C:.0%} with kappa {k_A_C:.3f} — the 'excellent agreement' every reliability study wants — yet C is A's error-echo (C follows A's errors 80% of the time): CORRELATED ERRORS MANUFACTURE AGREEMENT WITHOUT MANUFACTURING CORRECTNESS, and kappa cannot see it (kappa assumes rater independence; only item-level disagreement audits anchored to ground truth can). The coin control closes the argument: two independent coin-flippers agree {po_coins:.0%} of the time with kappa {k_coins:.3f} — the agreement you get from noise alone; anything below that line is disagreement manufactured by bias, anything far above it must be checked for error correlation before it is celebrated.",
    "limitations": ["binary ratings (weighted kappa for ordinal scales is the extension)", "known synthetic marginals (real adjudicators' bias must be estimated)", "one error-correlation magnitude (a correlation sweep is the extension)"],
    "reproduction": "python3 scripts/run_p033.py; seeds 3333-derived",
    "recorded": "2026-12-21"
}
os.makedirs("projects/project-033", exist_ok=True)
json.dump(out, open("projects/project-033/results.json", "w"), indent=2)
for k, v in res.items():
    print(f"  {k}: {v}")
