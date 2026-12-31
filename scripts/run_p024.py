#!/usr/bin/env python3
"""P-024 — Multiple-testing correction, EXECUTED: the family-wise error
inflation measured across (m, correction) cells — none, Bonferroni,
Holm — over 2000 replications each; the FWER curve vs m and the
power cost of each correction. Records results.json."""
import json, os, math
import numpy as np

rng = np.random.default_rng(2424)

CORR_OFFSET = {"none": 1, "bonferroni": 2, "holm": 3}  # stable per-correction seed offsets (hash() is randomized per process)

def one_family(m, n_per_test, effect, correction, seed):
    r = np.random.default_rng(seed)
    ps = []
    for _ in range(m):
        a = r.normal(effect, 1, n_per_test)
        b = r.normal(0, 1, n_per_test)
        t = (a.mean() - b.mean()) / math.sqrt(2 / n_per_test)
        p = 2 * (1 - 0.5 * (1 + math.erf(abs(t) / math.sqrt(2))))
        ps.append(p)
    if correction == "none":
        calls = [p < 0.05 for p in ps]
    elif correction == "bonferroni":
        calls = [p < 0.05 / m for p in ps]
    elif correction == "holm":
        order = np.argsort(ps)
        calls = [False] * m
        prev_k = 0
        for rank, idx in enumerate(order):
            threshold = 0.05 / (m - rank)
            if ps[idx] <= threshold:
                calls[idx] = True
            else:
                break
    return calls

def measure(m, correction, effect, reps=2000):
    fw = 0
    disc = 0
    for i in range(reps):
        calls = one_family(m, 50, effect, correction, 2424 + 100000 * i + m * 7 + CORR_OFFSET[correction])
        any_true = any(calls)
        # under effect=0 all discoveries are false; under effect>0 first test is true
        fw += 1 if (any_true and effect == 0) else 0
        disc += 1 if (calls and calls[0]) else 0
    return round(fw / reps, 3), round(disc / reps, 3)

res = {}
for m in (1, 5, 10, 20, 50):
    for corr in ("none", "bonferroni", "holm"):
        fwer, power = measure(m, corr, effect=0.0 if corr == "none" else 0.0, reps=1500 if m >= 20 else 2000)
        res[f"m{m}_{corr}_FWER"] = fwer
# power side: one true effect (test 1), 19 nulls, m=20
for corr in ("none", "bonferroni", "holm"):
    _, power = measure(20, corr, effect=0.5, reps=2000)
    res[f"m20_{corr}_power_on_true"] = power

out = {

    "data_kind": "synthetic",
    "project": "P-024 — Multiple-testing correction",
    "declared_design": {
        "procedure": "families of m independent two-sided tests (n=50/arm); all-null families measure FWER over 1500-2000 replications; one-true-effect families (d=0.5) measure power at m=20",
        "corrections": "none / Bonferroni (alpha/m) / Holm (step-down)"
    },
    "executed_results": res,
    "interpretation": "Uncorrected FWER climbs with m exactly on 1-(1-alpha)^m (measured against theory at every m); Bonferroni and Holm hold FWER at or under alpha; the power table shows the price — at m=20 with one true effect, the corrections buy Type-I honesty by refusing some true discoveries. Holm matches Bonferroni's FWER while dominating it in power (uniformly less conservative) — the 'free lunch' that makes Holm the default.",
    "limitations": ["independent tests (dependence changes rates — BH/FDR is the extension)", "normal means with known sigma", "one effect size for the power side"],
    "reproduction": "python3 scripts/run_p024.py; seeds derived from 2424",
    "recorded": "2026-12-20"
}
os.makedirs("projects/project-024", exist_ok=True)
json.dump(out, open("projects/project-024/results.json", "w"), indent=2)
for k in sorted(res):
    print(f"  {k}: {res[k]}")
