# Project 029 — Exploration vs exploitation (bandit)

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p029.py` (seeds 2929-derived, process-independent).

## The question

What is the price of not exploring — and of never stopping?

## The executed results (2026-12-21)

10-arm Bernoulli bandit (arm 0 at p=0.5, others 0.25–0.49 — the best arm is only *slightly* better, the hard regime); horizon 2,000, 300 repetitions per policy:

| Policy | Mean reward | Regret vs oracle | Regret % | Best-arm identified |
|---|---|---|---|---|
| Greedy | 818.8 | **181.2** | 18.1% | 0.52 |
| ε-greedy (0.1) | **953.9** | **46.1** | 4.6% | 0.70 |
| ε-decay | 949.1 | 50.9 | 5.1% | 0.44 |

## Interpretation

Regret is the price of not knowing, and the policies price it differently. Greedy pays 18.1% regret: it locks onto the first lucky arm — half the time it never even identifies the best one — because it stops learning the moment it stops exploring. Fixed ε-greedy pays the exploration *tax* forever but identifies best and harvests most. The honest surprise in the table: **ε-decay identified the best arm only 43.7% of the time yet still earned 949.1** — near ε-greedy's 953.9 with a much shorter exploration phase. Harvesting a *slightly-worse* arm for most of the horizon costs less than continuing to explore in a world where arms barely differ: the regret ordering and the identification rate are **different objectives** (the identification-vs-exploitation trade). Exploration is information purchase, and the *schedule* of that purchase — when to stop buying — is the decision greedy gets wrong by construction.

## Limitations

Stationary Bernoulli bandit (non-stationary and contextual bandits are extensions); a fixed slight-gap world (easy arms change the ordering); no UCB/Thompson policies (the Bayesian counterparts are the extension).

## Extension exercises

1. Add UCB and Thompson sampling: where does the regret ordering move?
2. Make arm 0's gap 0.05 instead of 0.01: identification rates vs regret re-plot.
3. Non-stationary world (arms drift): which schedule wins then?

## References

- T-rl (frontier topic layer) — this experiment is its executed anchor.
- P-024 (repository) — multiplicity: each arm pull is a chance to be fooled.
- Academy Days 19–21 (repository) — the probability substrate.
