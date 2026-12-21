# Project 032 — Retrieval evaluation

**Status: executed and verified (2026-12-21).** Results in `results.json`; reproduction: `python3 scripts/run_p032.py` (seeds 3232-derived).

## The question

What does each retrieval metric see — and what does a single-number retrieval benchmark hide?

## The executed results (2026-12-21)

Synthetic term-bag world (60 docs, 3 terms from a 30-term vocabulary; 40 queries each requiring a term pair; relevance known **by construction**):

| Method | Precision@5 | Recall@5 | MRR | nDCG@5 |
|---|---|---|---|---|
| Vector-style overlap | 0.213 | **1.000** | **1.000** | **1.000** |
| Keyword (first-term-only) | 0.160 | 0.733 | 0.428 | 0.567 |
| Random | 0.027 | 0.133 | 0.126 | 0.286 |

**The vocabulary-mismatch trap** (the only relevant doc carries the *synonym* of the query's first term — meaning-equivalent, surface-invisible): vector retriever's recall@5 falls **1.000 → 0.714**, MRR → 0.762 (7 clean queries).

## Interpretation

Two lessons in one run. First, the metric columns rank the methods identically but **disagree on magnitude**: the base world's precision@5 is 0.213 while recall and MRR are both 1.000 — one relevant hit at the top of the list with a small relevant set — so "which metric" *is* the evaluation question; a single-number benchmark is unauditable by construction. Second, the trap cell: when the only relevant doc's query-term is synonym-swapped, the vector retriever loses a third of its recall, and the residual (0.714) is *partial credit through the co-occurring raw term* — not synonym understanding. Retrieval evaluation must be adversarial **by design** (trap queries engineered into the test set), because the base world hands the same retriever a perfect score it did not earn against meaning-level relevance.

## Limitations

A term-bag caricature (real retrieval adds term-frequency, doc-length, and embedding structure); one relevance definition (pair-containment); no FAISS/embedding layer (the mechanical point survives).

## Extension exercises

1. Add a semantic retriever (an embedding that maps s5 near t5): what does the trap cost it?
2. Sweep k from 1 to 20: at which k do the methods' recall curves cross?
3. Add distractor docs that share q[1] only: precision@5 collapse with recall intact.

## References

- P-003 (repository) — the literature-search project this machinery serves.
- P-025 (repository) — the contamination companion for corpora.
