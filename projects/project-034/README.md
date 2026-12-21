# Project 034 — Citation verification

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p034.py` (seed 3434).

## The question

What does an automated citation verifier catch, and what does auditing *a fraction* of citations cost?

## The executed results (2026-12-21)

Synthetic registry of 120 papers with known truth; 120 claimed citations corrupted at known rates (20% wrong-year, 15% venue-swap, 10% author-swap, 10% fabrication, 45% clean). Field-by-field exact-match verifier with a 2% lookup-abstention rate:

| Measure | Value |
|---|---|
| Precision | **1.000** (61 true flags, 0 false flags) |
| Recall | **1.000** (0 missed corrupts) |
| Abstentions | 2 (lookup misses — first-class results, not errors) |

**The audit-cost trade:**

| Coverage | Corrupt claims | Caught | **Escape rate** |
|---|---|---|---|
| 25% | 63 | 18 | **71.4%** |
| 50% | 63 | 29 | **54.0%** |
| 100% | 63 | 62 | **1.6%** (the abstention residue) |

## Interpretation

Two honest readings. First, the perfect precision/recall is *the caricature's* property, and the experiment says so: exact-match verification against a complete registry catches every string-level corruption mechanically — so the real world's citation failures live in exactly the places this verifier cannot see (incomplete registries, fuzzy-title matches, plausible-but-wrong author assignments). Second, the audit-trade table is the operational lesson that survives any verifier: verifying 25% of citations lets **71.4% of corrupt claims escape unflagged**, 50% lets 54% escape, and even 100% verification leaves a residue (1.6% — the abstentions: lookups that could not answer). Citation verification is an **economic question** — what fraction to audit, at what escape rate, at what cost — not a checkbox; and a verifier's *abstention behavior* is a first-class result, not an error to hide.

## Limitations

An exact-match caricature (real verification adds fuzzy title matching and DOI resolution); the lookup-miss rate is a design parameter, not an empirical one; single corruption per claim (compound corruptions are the extension).

## Extension exercises

1. Add fuzzy title matching (edit distance ≤ 2): how do precision and the abstention rate move?
2. Compound corruptions (title AND year): does the verifier's per-field strategy still hold?
3. Sweep the corruption mix toward "plausible" errors only: where does recall break?

## References

- 09_SOURCE_VERIFICATION (repository) — the production citation-verification discipline whose economics this project quantifies.
- P-033 (repository) — the evaluator-agreement companion (verification IS adjudication).
