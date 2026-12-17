# Project 006 — Confidence interval explorer

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p006.py` (seed 6060).

## The question

What does a 95% interval promise over repetition — and where do the naive formulas break?

## The executed results (2026-12-17)

5,000 repetitions per cell (each coverage estimate carries its own binomial sampling range, ~±0.6pp):

| Cell | Coverage |
|---|---|
| mean, n=10 | 0.925 |
| mean, n=30 | 0.948 |
| mean, n=100 | 0.950 |
| proportion 1/20 — naive | **0.643** |
| proportion 1/20 — Wilson | 0.927 |
| proportion 2/20 — naive | **0.881** |
| proportion 2/20 — Wilson | 0.956 |
| proportion 10/100 — naive | 0.930 |
| proportion 10/100 — Wilson | 0.934 |

## Interpretation

The mean-interval cells sit at target (the n=10 cell's 0.925 reflects the t≈2.0 approximation at small n). The proportion cells are the story: **the naive interval at 1/20 covers 64.3%** — catastrophically under target exactly where events are rare, and its bounds can extend past [0,1]; the Wilson interval holds (0.927) at the same cell. Rare events are where naive formulas embarrass themselves; Wilson is the fix that costs nothing.

## Limitations

t₀.₉₇₅ approximated by 2.0 (n ≥ 10); normal population for means, binomial for proportions; 5,000 reps → coverage estimates carry ~±0.6pp binomial range.

## Extension exercises

1. Compute the exact t critical value per n and rerun the n=10 cell: how much of the 0.925 is approximation vs binomial draw?
2. Add the Clopper–Pearson exact interval at 1/20: coverage vs conservatism.
3. Find a published rare-event proportion with a naive CI and rewrite it with Wilson.

## References

- CM-05 (repository) — the module this project extends.
- B05/B08 (registry, metadata verified) — further reading.
