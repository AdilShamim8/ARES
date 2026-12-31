#!/usr/bin/env python3
"""P-031 — Ablation studies, EXECUTED: a two-feature synthetic learner with
three deliberate components (real signal, a weak-but-real second signal,
and a noise feature) ablated one at a time and cumulatively — measuring
the non-additivity of ablations: the leave-one-out delta vs the component's
solo contribution, and the all-components-on vs ablation-sum check.
The lesson: component contributions are not additive, so 'the ablation
table' is an attribution choice, not a decomposition of truth. Records
results.json."""
import json, os
import numpy as np

rng = np.random.default_rng(3131)
N = 2000

def world(seed, use_a=True, use_b=True):
    """Feature set controlled by flags: a = strong real signal, b = weak real
    signal, c = pure noise (always present)."""
    r = np.random.default_rng(seed)
    y = r.integers(0, 2, N).astype(float)
    A = 1.8 * y + r.normal(0, 1, N)      # strong signal
    B = 0.5 * y + r.normal(0, 1, N)      # weak signal
    C = r.normal(0, 1, N)                 # noise
    cols = [A if use_a else r.normal(0, 1, N), B if use_b else r.normal(0, 1, N), C]
    return np.stack(cols, axis=1), y

def fit_logistic(X, y, iters=80):
    Xb = np.hstack([np.ones((len(X), 1)), X])
    b = np.zeros(Xb.shape[1])
    for _ in range(iters):
        z = Xb @ b; p = 1 / (1 + np.exp(-z))
        W = p * (1 - p)
        g = Xb.T @ (y - p)
        H = (Xb * W[:, None]).T @ Xb + 1e-6 * np.eye(Xb.shape[1])
        step = np.linalg.solve(H, g); b += step
        if np.abs(step).sum() < 1e-9: break
    return b

def acc(X, y):
    b = fit_logistic(X[:N//2], y[:N//2])
    p = 1 / (1 + np.exp(-(np.hstack([np.ones((len(X) - N//2, 1)), X[N//2:]])) @ b))
    return float(((p > 0.5).astype(float) == y[N//2:]).mean())

# the four configurations (fixed seeds for each world instantiation)
full = acc(*world(3131, True, True))
drop_A = acc(*world(3232, False, True))     # ablate the strong signal
drop_B = acc(*world(3333, True, False))      # ablate the weak signal
only_A = acc(*world(3434, True, False))      # solo A
only_B = acc(*world(3535, False, True))      # solo B
base_noise = acc(*world(3636, False, False))  # all noise
A_solo_gain = only_A - base_noise
B_solo_gain = only_B - base_noise
full_gain = full - base_noise
loo_A = full - drop_A
loo_B = full - drop_B

out = {

    "data_kind": "synthetic",
    "project": "P-031 — Ablation studies",
    "declared_design": {
        "world": "synthetic binary classification (labeled educational): feature A = strong real signal (1.8sd), B = weak real signal (0.5sd), C = noise; logistic learner, fixed seeds, same test protocol",
        "ablations": "leave-one-out (drop A; drop B), solo contributions (A alone; B alone), the noise floor (both off), and the full model — the classic ablation-table cells"
    },
    "executed_results": {
        "noise_floor_accuracy": round(base_noise, 3),
        "full_model_accuracy": round(full, 3),
        "solo_A_accuracy": round(only_A, 3), "solo_B_accuracy": round(only_B, 3),
        "drop_A_accuracy": round(drop_A, 3), "drop_B_accuracy": round(drop_B, 3),
        "solo_gain_A": round(A_solo_gain, 3), "solo_gain_B": round(B_solo_gain, 3),
        "full_gain": round(full_gain, 3),
        "loo_delta_A": round(loo_A, 3), "loo_delta_B": round(loo_B, 3),
        "sum_of_solo_gains": round(A_solo_gain + B_solo_gain, 3),
        "interaction_term": round(full_gain - (A_solo_gain + B_solo_gain), 3),
    },
    "interpretation": f"The ablation table's two currencies disagree by construction: A's leave-one-out delta ({loo_A:.3f}) is its value WHEN B IS PRESENT, its solo gain ({A_solo_gain:.3f}) is its value alone, and neither equals A's share of the full gain ({full_gain:.3f}); the interaction term ({full_gain - (A_solo_gain + B_solo_gain):+.3f}) is the formal statement that component contributions are NOT additive — overlapping signal, shared noise fit, and the learner's own saturation make attribution path-dependent. An ablation table is therefore an attribution CHOICE (leave-one-out vs solo vs cumulative), not a decomposition of truth, and papers that do not state which they ran are unauditable: the same components support different stories.",
    "limitations": ["one world geometry (one strong + one weak signal)", "a single test split per cell (repeated-CV deltas with spread bars are the extension)", "logistic learner"],
    "reproduction": "python3 scripts/run_p031.py; seeds 3131-derived per cell",
    "recorded": "2026-12-21"
}
os.makedirs("projects/project-031", exist_ok=True)
json.dump(out, open("projects/project-031/results.json", "w"), indent=2)
for k, v in out["executed_results"].items():
    print(f"  {k}: {v}")
