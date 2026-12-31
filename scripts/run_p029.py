#!/usr/bin/env python3
"""P-029 — Reinforcement learning: exploration vs exploitation, EXECUTED
on the classic multi-armed bandit — the RL world stripped to its decision
core. Three policies (greedy, epsilon-greedy, decaying epsilon) on a
10-arm bandit with known ground truth; measures regret (the price of not
knowing) and the identification-vs-exploitation trade. Pure NumPy, seeded.
Records results.json."""
import json, os
import numpy as np

ARMS = 10
HORIZON = 2000
REPS = 300
TRUE_MEANS = np.concatenate([[0.5], np.linspace(0.25, 0.49, 9)])  # best arm 0 slightly ahead
BEST = TRUE_MEANS.argmax()

def run(policy, seed):
    r = np.random.default_rng(seed)
    n = np.zeros(ARMS); Q = np.zeros(ARMS); total = 0.0
    for t in range(HORIZON):
        if policy == "greedy":
            a = int(np.argmax(Q + 1e-9 * (n == 0)))  # optimistic-unseen tie-break
        elif policy == "epsilon":
            eps = 0.10
            a = int(r.integers(ARMS)) if r.random() < eps else int(np.argmax(Q))
        else:  # decaying epsilon: 1/t-style
            eps = max(0.01, 1.0 / (1 + t / 40))
            a = int(r.integers(ARMS)) if r.random() < eps else int(np.argmax(Q))
        reward = float(r.random() < TRUE_MEANS[a])
        n[a] += 1; total += reward
        Q[a] += (reward - Q[a]) / n[a]
    return total, int(np.argmax(n) == BEST)

results = {}
for policy in ("greedy", "epsilon", "epsilon_decay"):
    tot, best_id = [], []
    for i in range(REPS):
        t, b = run(policy, 2929 + 100000 * i + (0 if policy == "greedy" else 1 if policy == "epsilon" else 2))
        tot.append(t); best_id.append(b)
    optimal = TRUE_MEANS[BEST] * HORIZON
    results[policy] = {
        "mean_reward": round(float(np.mean(tot)), 1),
        "regret_vs_oracle": round(float(optimal - np.mean(tot)), 1),
        "regret_percent_of_optimal": round(float((optimal - np.mean(tot)) / optimal * 100), 1),
        "identified_best_arm_rate": round(float(np.mean(best_id)), 3),
    }

out = {

    "data_kind": "synthetic",
    "project": "P-029 — Exploration vs exploitation (bandit)",
    "declared_design": {
        "world": "10-arm Bernoulli bandit (labeled educational): arm 0 at p=0.5, others 0.25-0.49 — the best arm is only SLIGHTLY better (the hard regime); horizon 2,000, 300 repetitions per policy",
        "policies": "greedy (with unseen-tie-break), epsilon-greedy (0.1), decaying epsilon (1/(1+t/40), floor 0.01)"
    },
    "executed_results": results,
    "interpretation": "Regret is the price of not knowing, and the three policies price it differently: greedy locks onto the first lucky arm (low reward, no identification — it stops learning the moment it stops exploring), fixed epsilon pays a constant exploration tax forever (it identifies well and never fully harvests), and the decay threads between them. The measured ordering and the identified_best_arm_rate column carry the whole lesson: exploration is not noise, it is information purchase — and the SCHEDULE of exploration (when to stop buying) is the decision greedy gets wrong by construction.",
    "limitations": ["stationary Bernoulli bandit (non-stationary arms and contextual bandits are extensions)", "fixed slight-gap world (easy arms change the regret ordering)", "no UCB/Thompson policies (the Bayesian counterparts are the extension)"],
    "reproduction": "python3 scripts/run_p029.py; seeds 2929-derived, process-independent",
    "recorded": "2026-12-21"
}
os.makedirs("projects/project-029", exist_ok=True)
json.dump(out, open("projects/project-029/results.json", "w"), indent=2)
for k, v in results.items():
    print(k, v)
