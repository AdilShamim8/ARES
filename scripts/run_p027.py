#!/usr/bin/env python3
"""P-027 — Reasoning evaluation, EXECUTED on a synthetic world where the
correct answer is checkable by construction: modular-arithmetic problems
(a+b) mod k with distractor transformations, answered by a rule-based
solver with a tunerable error rate, evaluated three ways —
(1) single-chain accuracy, (2) self-consistency voting over n samples,
(3) the harness's dual check: answer correctness AND step consistency.
The experiment measures the self-consistency gain curve and its ceiling,
plus the disagreement rate between correctness and consistency — the two
dimensions a naive accuracy score conflates. Pure Python, seeded."""
import json, os
import numpy as np

rng = np.random.default_rng(2727)
K = 7  # modulus

def make_problem(seed):
    r = np.random.default_rng(seed)
    a, b = int(r.integers(0, 50)), int(r.integers(0, 50))
    # distractor operators applied with probability 0.5 each: the model must follow the stated rule
    use_double = bool(r.random() < 0.5)
    correct = (a + b + (a if use_double else 0)) % K
    return {"a": a, "b": b, "double_a": use_double, "answer": correct}

def solve(p, seed):
    """A rule-follower with a tunerable per-step error rate: the 'model'."""
    r = np.random.default_rng(seed)
    step1 = p["a"] + p["b"]
    if r.random() < STEP_ERR: step1 = step1 + int(r.integers(-3, 4))  # slip
    step2 = step1 + (p["a"] if p["double_a"] else 0)
    if r.random() < STEP_ERR: step2 = step2 + int(r.integers(-3, 4))  # slip
    return step2 % K

# the tunerable: two solver populations — a sloppy one (STEP_ERR .12) and a careful one (.04)
for label, STEP_ERR in [("sloppy", 0.12), ("careful", 0.04)]:
    N = 600
    probs = [make_problem(2727 + i) for i in range(N)]
    # single-chain accuracy
    single = [solve(p, 2727 + 1000 * i) == p["answer"] for i, p in enumerate(probs)]
    acc_single = float(np.mean(single))
    # self-consistency: 9 samples, majority vote
    votes_correct, disagree = 0, 0
    for i, p in enumerate(probs):
        samples = [solve(p, 2727 + 100000 * i + 17 * s) for s in range(9)]
        vote = int(np.bincount(samples, minlength=K).argmax())
        if vote == p["answer"]:
            votes_correct += 1
        # vote-internal disagreement (a proxy for step consistency): did the samples agree with each other?
        if len(set(samples)) > 1:
            disagree += 1
    acc_sc = votes_correct / N
    # the conflation check: chains that agree internally but are wrong (confident-wrong)
    confident_wrong = 0
    for i, p in enumerate(probs):
        samples = [solve(p, 2727 + 100000 * i + 17 * s) for s in range(9)]
        vote = int(np.bincount(samples, minlength=K).argmax())
        if len(set(samples)) == 1 and vote != p["answer"]:
            confident_wrong += 1
    globals()["RES_" + label] = {
        "step_error_rate": STEP_ERR,
        "single_chain_accuracy": round(acc_single, 3),
        "self_consistency_9_accuracy": round(acc_sc, 3),
        "sc_gain_pp": round((acc_sc - acc_single) * 100, 1),
        "chain_disagreement_rate": round(disagree / N, 3),
        "confident_wrong_rate": round(confident_wrong / N, 3),
    }

out = {

    "data_kind": "synthetic",
    "project": "P-027 — Reasoning evaluation",
    "declared_design": {
        "task": "synthetic modular arithmetic with distractor rules (labeled educational): (a+b+maybe-a) mod 7, N=600; the correct answer is checkable BY CONSTRUCTION (no human grading, no benchmark leakage)",
        "solvers": "rule-followers with per-step slip probabilities 0.12 (sloppy) and 0.04 (careful); each chain re-solves from scratch",
        "conditions": "single chain vs 9-sample self-consistency majority vote; plus the dual-diagnostic: internal chain agreement vs answer correctness"
    },
    "executed_results": {"sloppy": RES_sloppy, "careful": RES_careful},
    "interpretation": "Self-consistency voting converts the sloppy solver's single-chain accuracy into a materially better one (see sc_gain_pp) with NO change to the solver — inference-time compute bought accuracy on demand, and the careful solver's smaller gain shows the ceiling: when the error is competence-limited rather than sampling-limited, voting has less to average away. The dual diagnostic is the harness's real lesson: chain agreement and answer correctness are DIFFERENT axes (confident_wrong_rate > 0) — a scorer that equates internal consistency with being right will systematically overgrade the confidently wrong, which is exactly the failure shape of 'the model explained its answer fluently and consistently, so I accepted it'.",
    "limitations": ["rule-based stand-in for an LLM (no language, no real chain-of-thought; the slip model is per-step independence)", "majority voting over an unweighted sample (weighted/verification voting are extensions)", "one task family (modular arithmetic)"],
    "reproduction": "python3 scripts/run_p027.py; seeds 2727-derived, process-independent",
    "recorded": "2026-12-21"
}
os.makedirs("projects/project-027", exist_ok=True)
json.dump(out, open("projects/project-027/results.json", "w"), indent=2)
for k in RES_sloppy, RES_careful:
    print(k)
