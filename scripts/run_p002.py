#!/usr/bin/env python3
"""P-002 — scientific hypothesis testing, executed: the three-clause
hypothesis + pre-registered test on a seeded synthetic experiment, WITH the
multiplicity counter live (20 secondary null endpoints) — demonstrating what
pre-registration prevents. Records results.json."""
import json, os, math
import numpy as np

rng = np.random.default_rng(20261217)

# --- the three-clause hypothesis (pre-registered) ---
hypothesis = {
    "direction": "the intervention increases the endpoint by a beneficial shift (mechanism: practice-effect)",
    "falsifier": "observed difference at or below 0 — the pre-registered threshold",
    "analysis": "two-sample comparison at alpha=0.05 (primary endpoint ONLY), n=100/arm, primary declared before data"
}

# --- the primary experiment ---
n = 100
treatment = rng.normal(0.30, 1.0, n)   # true difference 0.30
control = rng.normal(0.0, 1.0, n)
diff = treatment.mean() - control.mean()
se = math.sqrt(2 / n)
t_stat = diff / se
p_primary = 2 * (1 - 0.5 * (1 + math.erf(abs(t_stat) / math.sqrt(2))))
ci = (diff - 1.96 * se, diff + 1.96 * se)

# --- the multiplicity trap: 20 secondary NULL endpoints, alpha uncorrected ---
secondary_sig = 0
secondary_results = []
for _ in range(20):
    a = rng.normal(0, 1, 100); b = rng.normal(0, 1, 100)
    d2 = a.mean() - b.mean()
    t2 = d2 / math.sqrt(2 / 100)
    p2 = 2 * (1 - 0.5 * (1 + math.erf(abs(t2) / math.sqrt(2))))
    secondary_results.append(p2 < 0.05)
    if p2 < 0.05: secondary_sig += 1

family_error_if_all_reported = 1 - 0.95 ** 20

out = {

    "data_kind": "synthetic",
    "project": "P-002 — scientific hypothesis testing",
    "declared_design": {
        "hypothesis": hypothesis,
        "world": "synthetic two-arm study (labeled educational): true difference 0.30, n=100/arm, sigma=1"
    },
    "executed_results": {
        "primary": {"difference": round(float(diff), 3), "t": round(float(t_stat), 2),
                    "p": round(float(p_primary), 4),
                    "ci95": [round(float(ci[0]), 3), round(float(ci[1]), 3)]},
        "secondary_multiplicity": {
            "null_endpoints_tested": 20,
            "significant_by_chance": secondary_sig,
            "family_error_rate_at_20": round(family_error_if_all_reported, 3),
            "observed": secondary_results
        }
    },
    "interpretation": "The primary endpoint answers the three-clause hypothesis with its CI carrying the honest report. The 20 null secondaries produced " + str(secondary_sig) + " 'significant' results by chance alone against the theory's expectation 1 — every one of them a false discovery if reported uncorrected. Pre-registration is what keeps the primary's p meaning what it says.",
    "limitations": ["synthetic world (educational)", "z-based intervals", "20 secondaries is small — real exploratory analyses run far more"],
    "reproduction": "python3 scripts/run_p002.py; seed 20261217",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-002", exist_ok=True)
json.dump(out, open("projects/project-002/results.json", "w"), indent=2)
r = out["executed_results"]
print("primary:", r["primary"])
print("secondary nulls 'significant':", r["secondary_multiplicity"]["significant_by_chance"], "of 20")
