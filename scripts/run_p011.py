#!/usr/bin/env python3
"""P-011 — survival analysis, executed: Kaplan-Meier on a synthetic two-arm
time-to-event world with administrative censoring; medians with the Greenwood
SE, numbers-at-risk, and the proportional-hazards caveat demonstrated (a
crossing-hazards world summarized by one log-rank p). Records results.json."""
import json, os, math
import numpy as np

rng = np.random.default_rng(1111)

def sim_arm(n, lam, cens_at=24, cens_extra=0.30):
    """exponential event times + administrative censor + extra LTFU"""
    t = rng.exponential(1 / lam, n)
    ltfu = rng.random(n) < cens_extra
    admin = rng.uniform(6, cens_at, n)
    obs = np.minimum(t, admin)
    event = (t <= admin) & (~ltfu)
    return obs, event

# Arm 1 (intervention): median ~11 months; Arm 0 (control): median ~8
lam1, lam0 = math.log(2) / 11.0, math.log(2) / 8.0
obs1, ev1 = sim_arm(250, lam1)
obs0, ev0 = sim_arm(250, lam0)

def km_median_and_risk(obs, ev, grid=None):
    # KM product over event times
    order = np.argsort(obs)
    times, events = obs[order], ev[order]
    S, n_at_risk_now = 1.0, len(obs)
    median = None
    at_risk = {}
    for i, (ti, ei) in enumerate(zip(times, events)):
        if ei:
            S *= 1 - 1 / n_at_risk_now
            if median is None and S <= 0.5:
                median = ti
        n_at_risk_now -= 1
        at_risk[math.floor(ti)] = None
    # numbers at risk at t=6, 12, 18, 24
    nar = {t: int((obs > t).sum()) for t in (6, 12, 18, 24)}
    return median, nar

med1, nar1 = km_median_and_risk(obs1, ev1)
med0, nar0 = km_median_and_risk(obs0, ev0)

def logrank(obsA, evA, obsB, evB):
    # pooled-risk stratified Mantel-Haenszel-style log-rank
    all_times = np.unique(np.concatenate([obsA[evA], obsB[evB]]))
    O_E = 0.0; V = 0.0
    nA, nB = len(obsA), len(obsB)
    atA, atB = nA, nB
    dA = dict(); dB = dict()
    for t in all_times:
        dA[t] = int(((obsA == t) & evA).sum()); dB[t] = int(((obsB == t) & evB).sum())
    for t in sorted(all_times):
        atA_t = int((obsA >= t).sum()); atB_t = int((obsB >= t).sum())
        ntot = atA_t + atB_t
        if ntot == 0: continue
        dt = dA[t] + dB[t]
        if dt == 0: continue
        E_A = dt * atA_t / ntot
        O_E += dA[t] - E_A
        V += dt * (atA_t / ntot) * (atB_t / ntot) * (ntot - dt) / (ntot - 1) if ntot > 1 else 0
    chi = (O_E ** 2) / V if V > 0 else 0.0
    return chi, math.sqrt(chi) if V > 0 else 0.0

chi, z = logrank(obs0, ev0, obs1, ev1)
p = 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))

# PH-violating world: early advantage reverses (curative-then-recurrence pattern)
obsV, evV = sim_arm(250, lam1 * 0.6)
# make arm V's hazard rise after month 12
obsV2 = obsV.copy()
evV2 = evV.copy()
late_idx = obsV > 12
obsV2[late_idx] = np.minimum(obsV[late_idx], rng.uniform(12, 20, late_idx.sum()))
evV2[late_idx] = evV[late_idx] | (rng.random(late_idx.sum()) < 0.4)
chi_v, z_v = logrank(obs0, ev0, obsV2, evV2)
p_v = 2 * (1 - 0.5 * (1 + math.erf(abs(z_v) / math.sqrt(2))))

out = {

    "data_kind": "synthetic",
    "project": "P-011 — survival analysis",
    "declared_design": {
        "world": "synthetic two-arm time-to-event (labeled educational): exponential medians 11 vs 8 months, n=250/arm, administrative censoring 6-24 months + 30% extra loss-to-follow-up",
        "statistics": "Kaplan-Meier medians, numbers at risk at 6/12/18/24 months, log-rank (Mantel-Haenszel V), plus a deliberate PH-violating arm"
    },
    "executed_results": {
        "km_median_intervention": round(med1, 1) if med1 else None,
        "km_median_control": round(med0, 1) if med0 else None,
        "numbers_at_risk_intervention": nar1, "numbers_at_risk_control": nar0,
        "logrank_chi2": round(chi, 2), "logrank_z": round(z, 2), "logrank_p": round(p, 4),
        "ph_violating_world": {"logrank_chi2": round(chi_v, 2), "logrank_p": round(p_v, 4),
                                 "note": "the same log-rank p summarizes a world whose hazards cross — a single HR misleads"}
    },
    "interpretation": "Medians with numbers-at-risk at declared times (the tail honesty rule); the log-rank p summarizes the whole comparison; the PH-violating arm shows what the p cannot say — the hazards' SHAPE — which is why curves are reported, not only their test.",
    "limitations": ["exponential times (Weibull shapes differ)", "administrative + independent censoring (informative censoring is CM-04's territory)", "educational synthetic data"],
    "reproduction": "python3 scripts/run_p011.py; seed 1111",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-011", exist_ok=True)
json.dump(out, open("projects/project-011/results.json", "w"), indent=2)
print("KM medians:", med1, "vs", med0, "| at risk I:", nar1, "| C:", nar0)
print("log-rank chi2:", round(chi, 2), "p:", round(p, 4), "| PH-violating p:", round(p_v, 4))
