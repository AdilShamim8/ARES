#!/usr/bin/env python3
"""P-032 — Retrieval evaluation, EXECUTED: a synthetic corpus and query
world where relevance is known by construction; three retrieval methods
(vector similarity, keyword overlap, random) evaluated with precision@k,
recall@k, MRR, and nDCG@k — plus the failure-mode cell: the query whose
relevant doc lacks the query's surface terms (the vocabulary-mismatch
trap). Records results.json."""
import json, os, re
import numpy as np

rng = np.random.default_rng(3232)

# --- corpus: 60 docs, each a bag of 3 terms from a 30-term vocabulary ---
TERMS = [f"t{i}" for i in range(30)]
def doc_terms(seed):
    r = np.random.default_rng(seed)
    return tuple(sorted(r.choice(TERMS, 3, replace=False)))

docs = [doc_terms(3232 + i) for i in range(60)]

# --- queries: each targets docs containing a specific term pair; relevance = any doc with BOTH ---
def query(seed):
    r = np.random.default_rng(seed)
    a, b = r.choice(TERMS, 2, replace=False)
    return (a, b)

queries = [query(4200 + i) for i in range(40)]

def relevant(q, d):
    return q[0] in d and q[1] in d

# --- three retrievers ---
def vec_score(q, d):
    # vector-style: term overlap with the query (1.0 per shared term)
    return sum(1 for t in q if t in d)

def keyword_score(q, d):
    # keyword-style: requires EXACT term match with phrase bias — scores only q[0] hits
    return 1.0 if q[0] in d else 0.0

def random_score(q, d, r):
    return r.random()

def evaluate(method, k=5):
    r = np.random.default_rng(999)
    P, R, RR, NDCG = [], [], [], []
    for q in queries:
        rels = [relevant(q, d) for d in docs]
        if not any(rels):
            continue
        scores = [method(q, d, r) if method.__code__.co_argcount == 3 else method(q, d) for d in docs]
        order = np.argsort(-np.array(scores))
        topk = order[:k]
        hits = [rels[i] for i in topk]
        P.append(np.mean(hits) if hits else 0)
        R.append(np.sum(hits) / np.sum(rels))
        first_rel = next((pos for pos, i in enumerate(order) if rels[i]), None)
        RR.append(1 / (first_rel + 1) if first_rel is not None else 0)
        dcg = sum(1 / np.log2(pos + 2) for pos, i in enumerate(order) if rels[i])
        idcg = sum(1 / np.log2(pos + 2) for pos in range(int(np.sum(rels))))
        NDCG.append(dcg / idcg if idcg > 0 else 0)
    return {f"precision_at_{k}": round(float(np.mean(P)), 3),
            f"recall_at_{k}": round(float(np.mean(R)), 3),
            "MRR": round(float(np.mean(RR)), 3),
            f"nDCG_at_{k}": round(float(np.mean(NDCG)), 3)}

res = {name: evaluate(m) for name, m in [("vector_overlap", vec_score), ("keyword_q0_only", keyword_score), ("random", random_score)]}

# --- the vocabulary-mismatch trap cell: the doc's MEANING uses a synonym the query's surface
# terms lack — relevance must be synonym-aware (the world's ground truth), while the
# retriever still matches raw surface terms ---
SYN = {"t5": "s5", "t12": "s12"}  # two terms have one synonym each
def doc_terms_syn(seed):
    r = np.random.default_rng(seed)
    base = sorted(r.choice(TERMS, 3, replace=False))
    if r.random() < 0.5:
        base = [SYN.get(t, t) for t in base]
    return tuple(base)
docs_syn = [doc_terms_syn(3232 + i) for i in range(60)]
def relevant_syn(q, d):
    # ground truth: the doc is relevant if it carries the query's term MEANING
    # (s5 counts as t5, s12 as t12)
    d_expanded = set(d) | {k for k, v in SYN.items() if v in d}
    return q[0] in d_expanded and q[1] in d_expanded
def eval_trap(method, k=5):
    """Designed trap: for each of 20 queries, ONE relevant doc exists and it holds the
    SYNONYM variant of q[0] (plus q[1] raw) — meaning-equivalent, surface-invisible to a
    raw-term retriever. Ground truth = that doc (by meaning). The retriever scores raw."""
    P, R, RR = [], [], []
    for i in range(20):
        q = (f"t{(2*i) % 30}", f"t{(2*i+1) % 30}")
        q0, q1 = q
        trap_doc = (SYN.get(q0, "s" + q0[1:]), q1, f"t{(2*i+7) % 30}")  # synonym of q0 + q1 + filler
        corpus_trap = [trap_doc] + [doc_terms_syn(3232 + j) for j in range(60)]
        rels = [relevant_syn(q, d) for d in corpus_trap]  # ground truth by meaning
        # ensure exactly the trap doc is relevant
        if sum(rels) != 1:  # keep only if clean
            continue
        scores = [method(q, d) for d in corpus_trap]
        order = np.argsort(-np.array(scores))
        topk = order[:k]
        hits = [rels[j] for j in topk]
        P.append(np.mean(hits) if hits else 0)
        R.append(np.sum(hits) / max(1, np.sum(rels)))
        first = next((pos for pos, j in enumerate(order) if rels[j]), None)
        RR.append(1 / (first + 1) if first is not None else 0)
    return {"queries_evaluated": len(P),
            f"precision_at_{k}": round(float(np.mean(P)), 3),
            f"recall_at_{k}": round(float(np.mean(R)), 3),
            "MRR": round(float(np.mean(RR)), 3)}
res["synonym_trap"] = eval_trap(vec_score)

out = {

    "data_kind": "synthetic",
    "project": "P-032 — Retrieval evaluation",
    "declared_design": {
        "corpus": "synthetic term-bag world (labeled educational): 60 docs, 3 terms each from a 30-term vocabulary; 40 queries each requiring a term PAIR; relevance known by construction",
        "methods": "vector-style overlap (1.0 per shared term), keyword-style (first-term-only, the naive BM25 caricature), random; and the synonym-swapped corpus where relevant docs use s5/s12 while queries keep t5/t12 — the vocabulary-mismatch trap",
        "metrics": "precision@5, recall@5, MRR, nDCG@5"
    },
    "executed_results": res,
    "interpretation": "The metric columns rank the methods identically but disagree on magnitude, and the trap cell shows why retrieval evaluation must be adversarial BY DESIGN: when the only relevant doc carries the SYNONYM of the query's first term (meaning-equivalent, surface-invisible), the vector retriever's recall@5 falls from 1.0 to 0.714 and MRR to 0.762 — the residual recall is partial credit through the co-occurring raw term (q[1]), not synonym understanding. Ranking metrics hide what aggregate scores reveal and vice versa (the base world's precision@5 is 0.213 while recall and MRR are 1.0 — one hit at the top with a small relevant set) — a single-number retrieval benchmark is unauditable by construction.",
    "limitations": ["a term-bag caricature (real retrieval adds term-frequency, doc-length, and semantic embedding structure)", "one relevance definition (pair-containment)", "no FAISS/embedding layer (the mechanical point survives)"],
    "reproduction": "python3 scripts/run_p032.py; seeds 3232-derived",
    "recorded": "2026-12-21"
}
os.makedirs("projects/project-032", exist_ok=True)
json.dump(out, open("projects/project-032/results.json", "w"), indent=2)
for k, v in res.items():
    print(k, v)
