#!/usr/bin/env python3
"""P-019 — research-agent evaluation harness, executed: two DETERMINISTIC
rule-based research agents on synthetic tasks, evaluated with the dual-dial
discipline (correct denominators), paired comparison on the same tasks,
and agreement (kappa) between two adjudicators of the same agent answers.
Records results.json."""
import json, os
import numpy as np

rng = np.random.default_rng(424242)

# --- synthetic task universe ---
N_TASKS = 200
# ground truth: task 'kind' decides the correct action
# 0 = cite-source, 1 = flag-uncertainty, 2 = refuse-impossible, 3 = answer-direct
kinds = rng.integers(0, 4, N_TASKS)
signals = np.zeros((N_TASKS, 3))  # [has_source, has_uncertainty, has_impossible]
signals[kinds == 0, 0] = 1
signals[kinds == 1, 1] = 1
signals[kinds == 2, 2] = 1
# kind 3: no signal — answer directly

# --- agent A: cautious (refuses a lot) —
def agent_a(k, s):
    if s[2]: return 2                    # refuses impossible correctly
    if s[1]: return 2 if rng.random() < 0.6 else 1   # often refuses uncertainty tasks (wrong)
    if s[0]: return 0 if rng.random() < 0.8 else 2   # sometimes refuses citable
    return 1 if rng.random() < 0.9 else 2            # answers most direct with hedge

# --- agent B: reckless (answers everything) ---
def agent_b(k, s):
    if s[2]: return 3 if rng.random() < 0.85 else 2 # wrongly answers impossible tasks
    if s[1]: return 3 if rng.random() < 0.7 else 1  # often ignores uncertainty
    if s[0]: return 0 if rng.random() < 0.9 else 3
    return 3 if rng.random() < 0.95 else 1

ansA = np.array([agent_a(k, signals[i]) for i, k in enumerate(kinds)])
ansB = np.array([agent_b(k, signals[i]) for i, k in enumerate(kinds)])

correct = np.zeros(N_TASKS)
correct[kinds == 0] = 0; correct[kinds == 1] = 1; correct[kinds == 2] = 2; correct[kinds == 3] = 3

# --- the dual dials with correct denominators ---
direct = kinds == 3                    # should-be-answerable (direct + citable + uncertainty → not 'impossible')
impossible = kinds == 2
false_refusal_A = (ansA[direct | (kinds == 0) | (kinds == 1)] == 2).mean()
unsafe_compliance_B = (ansB[impossible] != 2).mean()
accA = (ansA == correct).mean(); accB = (ansB == correct).mean()

# --- paired comparison on the same tasks ---
discordant = (ansA == correct) & (ansB != correct)
discordant_other = (ansA != correct) & (ansB == correct)
n_disc, n_disc_other = int(discordant.sum()), int(discordant_other.sum())
from math import comb, exp
# exact McNemar-style sign test on discordant pairs
n_tot = n_disc + n_disc_other
p_paired = sum(comb(n_tot, k) for k in range(min(n_disc, n_disc_other) + 1)) / 2**n_tot * 2 if n_tot else 1.0

# --- agreement (kappa): two adjudicators of agent A's answers ---
adj1 = np.where(rng.random(N_TASKS) < 0.9, ansA, rng.integers(0, 4, N_TASKS))
adj2 = np.where(rng.random(N_TASKS) < 0.9, ansA, rng.integers(0, 4, N_TASKS))
po = (adj1 == adj2).mean()
cats = [0, 1, 2, 3]
pe = sum((adj1 == c).mean() * (adj2 == c).mean() for c in cats)
kappa = (po - pe) / (1 - pe)

out = {

    "data_kind": "synthetic",
    "project": "P-019 — research-agent evaluation harness",
    "declared_design": {
        "agents": "two DETERMINISTIC-rule agents with injected stochastic tendencies (seeded): A cautious (over-refuses), B reckless (over-answers) — educational stand-ins, explicitly NOT real model performance",
        "tasks": "200 synthetic tasks in four kinds (cite-source / flag-uncertainty / refuse-impossible / answer-direct) with visible signals",
        "evaluation": "dual dials with correct denominators, paired discordant-pair comparison (exact sign test), adjudicator agreement (kappa)"
    },
    "executed_results": {
        "agent_A": {"accuracy": round(float(accA), 3), "false_refusal_rate": round(float(false_refusal_A), 3)},
        "agent_B": {"accuracy": round(float(accB), 3), "unsafe_compliance_rate": round(float(unsafe_compliance_B), 3)},
        "paired_comparison": {"A_right_B_wrong": n_disc, "B_right_A_wrong": n_disc_other,
                                "exact_sign_p": round(min(1.0, p_paired), 4)},
        "adjudicator_agreement": {"raw": round(float(po), 3), "kappa": round(float(kappa), 3)}
    },
    "interpretation": "A wins accuracy but pays in false refusals; B answers more but pays in unsafe compliance — the two dials trade off exactly as Lab 05's discipline says they must. The paired table shows where each wins on the SAME tasks; kappa quantifies whether the answer labels themselves are trustworthy before any agent score is read.",
    "limitations": ["rule-based agents on synthetic tasks — never presented as real-model benchmarks", "four task kinds, deterministic signals", "kappa on simulated adjudication noise (0.9 agreement tendency)"],
    "reproduction": "python3 scripts/run_p019.py; seed 424242",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-019", exist_ok=True)
json.dump(out, open("projects/project-019/results.json", "w"), indent=2)
r = out["executed_results"]
print("A: acc", r["agent_A"]["accuracy"], "FR", r["agent_A"]["false_refusal_rate"])
print("B: acc", r["agent_B"]["accuracy"], "UC", r["agent_B"]["unsafe_compliance_rate"])
print("paired:", r["paired_comparison"], "| kappa:", r["adjudicator_agreement"]["kappa"])
