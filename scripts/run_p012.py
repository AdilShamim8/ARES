#!/usr/bin/env python3
"""P-012 — confounding and Simpson's paradox, executed: constructs a
synthetic world where (a) confounding manufactures a ghost effect that
adjustment removes, and (b) a Simpson reversal where the aggregate sign
opposes every stratum's sign. Records results.json."""
import json, os
import numpy as np

rng = np.random.default_rng(2026)

# --- Part A: the ghost effect ---
N = 4000
Z = rng.normal(0, 1, N)                        # the confounder
T = (rng.random(N) < 1 / (1 + np.exp(-(Z))))     # treatment assigned when Z high
Y = 0.0 * T + 1.0 * Z + rng.normal(0, 0.5, N)   # TRUE effect = 0
naive = Y[T == 1].mean() - Y[T == 0].mean()
# adjusted via stratification on Z quintiles
q = np.quantile(Z, [0.2, 0.4, 0.6, 0.8])
strat = np.digitize(Z, q)
adj = 0.0
for s in range(5):
    m = strat == s
    if (T[m] == 1).sum() and (T[m] == 0).sum():
        adj += (Y[m & (T == 1)].mean() - Y[m & (T == 0)].mean()) * (m.sum() / N)
ghost = {"true_effect": 0.0, "naive_estimate": round(float(naive), 3),
          "adjusted_estimate": round(float(adj), 3),
          "ghost_size": round(float(abs(naive)), 3)}

# --- Part B: the Simpson reversal (canonical construction) ---
# Hospital A: severe mix (0.6-1.0), treats 85% (severity-BLIND, random within hospital);
# Hospital B: mild mix (0-0.25), treats 10%.
# Treatment truly benefits +0.25 within BOTH hospitals (the honest within-stratum effect).
# Pooled: treated pool dominated by A's severe; untreated pool mostly B's mild -> sign flips.
nA, nB = 1000, 1000
sevA = rng.random(nA) * 0.4 + 0.6
sevB = rng.random(nB) * 0.25
treatA = rng.random(nA) < 0.85
treatB = rng.random(nB) < 0.10
base = lambda s: 0.9 - 0.75 * s
survA_t = (rng.random(nA) < (base(sevA) + 0.25)).astype(float)
survA_u = (rng.random(nA) < (base(sevA))).astype(float)
survB_t = (rng.random(nB) < (base(sevB) + 0.25)).astype(float)
survB_u = (rng.random(nB) < (base(sevB))).astype(float)
sA = np.where(treatA, survA_t, survA_u)
sB = np.where(treatB, survB_t, survB_u)
aggT = np.concatenate([sA[treatA], sB[treatB]]).mean()
aggU = np.concatenate([sA[~treatA], sB[~treatB]]).mean()
strT = sA[treatA].mean() - sA[~treatA].mean()
strB_ = sB[treatB].mean() - sB[~treatB].mean()
simpson = {
    "aggregate_treated_minus_untreated": round(float(aggT - aggU), 3),
    "hospital_A_stratum_difference": round(float(strT), 3),
    "hospital_B_stratum_difference": round(float(strB_), 3),
    "reversal": bool((aggT - aggU) * strT < 0 or (aggT - aggU) * strB_ < 0),
}

out = {

    "data_kind": "synthetic",
    "project": "P-012 — confounding and Simpson's paradox",
    "declared_design": {
        "world": "synthetic (labeled educational): Part A — Z confounds T and Y with true effect 0; Part B — two hospitals with severity-confounded treatment and severity-driven survival",
        "preregistered_expectations": "Part A: naive shows a ghost effect, adjustment recovers ~0. Part B: aggregate difference opposes at least one stratum's sign"
    },
    "executed_results": {"ghost_effect": ghost, "simpson_reversal": simpson},
    "interpretation": "Part A: a null truth read as an effect (ghost " + str(ghost['ghost_size']) + ") until stratification closes the backdoor — the same lesson as Lab 04's ghost (0.509 -> 0.070). Part B: the aggregate difference flips against the strata — 'which hospital' is a confounder of the treatment-survival association, and pooling mixes the populations into a number neither hospital owns.",
    "limitations": ["linear/monotone synthetic worlds", "stratification by quintiles (finer strata converge further)", "educational — never real-patient data"],
    "reproduction": "python3 scripts/run_p012.py; seed 2026",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-012", exist_ok=True)
json.dump(out, open("projects/project-012/results.json", "w"), indent=2)
print("ghost:", ghost)
print("simpson:", simpson)
