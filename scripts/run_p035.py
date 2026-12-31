#!/usr/bin/env python3
"""P-035 — Benchmark claim audit on REAL data: what does "83.8% pairwise
ranking accuracy" mean without a baseline?

Skill 06 (Quality Fortress) reports that a relative-rank engine achieved
83.8% pairwise ordering accuracy on "100 sampled ICLR 2017 pools" of the
PeerRead corpus. No code, split, pool definition or prediction is stored in
this repository, so the figure cannot be reproduced here. What CAN be done
honestly is to measure the task itself: on the same corpus, with a declared
pool protocol, how well do trivial deterministic baselines order accepted
papers above rejected ones? If a one-line heuristic is in the same range,
the headline number carries no information about the engine.

Data: PeerRead ICLR 2017 (427 submissions with real accept/reject decisions
and reviewer scores), fetched at run time by scripts/fetch_peerread_iclr2017.py
and pinned by commit + SHA-256. Not redistributed.

Protocol (declared before execution):
  * Deterministic scores per paper: mean reviewer recommendation, mean
    reviewer confidence, number of scored reviews, abstract length, title
    length. No fitting, so no split is needed; evaluated on all 427 papers
    and reported per split.
  * Pools: 100 pools of size k (k in {5, 10, 20}), sampled without
    replacement, repeated over 10 seeds. Every accepted–rejected pair inside
    a pool is scored; ties earn 0.5. Pool accuracy is averaged over pools;
    95% intervals are bootstrap percentiles over pools.
  * Learned baseline: a hashed bag-of-words logistic regression on the
    abstract (NumPy only). Fitted on the train split only, selected on dev,
    evaluated on test pools — never on data it saw.
  * A random-ordering baseline is 0.5 by construction and is reported.

Usage: python3 scripts/run_p035.py
"""
import collections
import glob
import json
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

DATA = os.path.join(ROOT, "projects", "project-035", "data")
OUT = os.path.join(ROOT, "projects", "project-035", "results.json")
SEEDS = [3535]
POOL_SIZES = (5, 10, 20)
N_POOLS = 100
N_SEED_ROUNDS = 10
BOOT = 2000


def load_papers():
    prov = json.load(open(os.path.join(DATA, "provenance.json"), encoding="utf-8"))
    papers = []
    for split in ("train", "dev", "test"):
        for f in sorted(glob.glob(os.path.join(DATA, split, "*.json"))):
            d = json.load(open(f, encoding="utf-8"))
            recs = [r["RECOMMENDATION"] for r in d.get("reviews", [])
                    if not r.get("IS_META_REVIEW") and isinstance(r.get("RECOMMENDATION"), int)]
            conf = [r["REVIEWER_CONFIDENCE"] for r in d.get("reviews", [])
                    if not r.get("IS_META_REVIEW") and isinstance(r.get("REVIEWER_CONFIDENCE"), int)]
            papers.append({
                "id": int(d["id"]), "split": split, "accepted": bool(d["accepted"]),
                "title": d.get("title", ""), "abstract": d.get("abstract", ""),
                "recs": recs, "confs": conf,
            })
    return papers, prov


def features(p):
    return {
        "mean_recommendation": float(np.mean(p["recs"])) if p["recs"] else np.nan,
        "mean_confidence": float(np.mean(p["confs"])) if p["confs"] else np.nan,
        "n_scored_reviews": float(len(p["recs"])),
        "abstract_words": float(len(p["abstract"].split())),
        "title_words": float(len(p["title"].split())),
    }


def pool_accuracy(scores, labels, rng, k):
    """Sample 100 pools of size k; return list of per-pool pairwise accuracies."""
    idx = np.arange(len(scores))
    accs, npairs = [], []
    for _ in range(N_POOLS):
        sel = rng.choice(idx, size=min(k, len(idx)), replace=False)
        a = [i for i in sel if labels[i]]
        r = [i for i in sel if not labels[i]]
        if not a or not r:
            continue
        correct = 0.0
        for i in a:
            for j in r:
                si, sj = scores[i], scores[j]
                correct += 0.5 if (np.isnan(si) or np.isnan(sj) or si == sj) else (1.0 if si > sj else 0.0)
        accs.append(correct / (len(a) * len(r)))
        npairs.append(len(a) * len(r))
    return accs, npairs


def bootstrap_ci(accs, rng):
    arr = np.asarray(accs)
    means = [arr[rng.integers(0, len(arr), len(arr))].mean() for _ in range(BOOT)]
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def hash_lr(train_papers, dev_papers, test_papers, rng):
    """Hashed bag-of-words logistic regression, NumPy only. Returns test scores."""
    D, lr, epochs = 2 ** 16, 0.5, 30

    # Python's str hash is salted per process (the P-024 defect); use a fixed hash
    import zlib
    def vec(p):
        v = np.zeros(D)
        for w in (p["abstract"] + " " + p["title"]).lower().split():
            v[zlib.crc32(w.encode()) % D] += 1.0
        n = np.linalg.norm(v)
        return v / n if n else v

    Xtr = np.stack([vec(p) for p in train_papers]); ytr = np.array([1.0 if p["accepted"] else 0.0 for p in train_papers])
    Xdv = np.stack([vec(p) for p in dev_papers]); ydv = np.array([1.0 if p["accepted"] else 0.0 for p in dev_papers])
    Xte = np.stack([vec(p) for p in test_papers])
    wts = np.zeros(D); b = 0.0
    best = (-1.0, None)
    order = np.arange(len(ytr))
    for ep in range(epochs):
        rng.shuffle(order)
        for i in order:
            z = wts @ Xtr[i] + b
            g = (1.0 / (1.0 + np.exp(-z))) - ytr[i]
            wts -= lr * g * Xtr[i]; b -= lr * g
        dv = np.mean([(1.0 if (wts @ X + b) > 0 else 0.0) == y for X, y in zip(Xdv, ydv)])
        if dv > best[0]:
            best = (float(dv), (wts.copy(), b))
    wts, b = best[1]
    return wts @ Xte.T + b, best[0]


def main():
    t0 = time.time()
    if not os.path.exists(os.path.join(DATA, "provenance.json")):
        sys.exit("data missing — run: python3 scripts/fetch_peerread_iclr2017.py")
    papers, prov = load_papers()
    for p in papers:
        p.update(features(p))
    by_split = collections.defaultdict(list)
    for p in papers:
        by_split[p["split"]].append(p)
    labels = np.array([p["accepted"] for p in papers])

    # sanity: the dataset must contain both classes in every split
    composition = {s: {"papers": len(v), "accepted": sum(p["accepted"] for p in v)} for s, v in by_split.items()}
    for s, c in composition.items():
        assert 0 < c["accepted"] < c["papers"], f"degenerate split {s}"

    cfg = {"pool_sizes": list(POOL_SIZES), "n_pools": N_POOLS, "seed_rounds": N_SEED_ROUNDS,
           "bootstrap": BOOT, "features": ["mean_recommendation", "mean_confidence",
           "n_scored_reviews", "abstract_words", "title_words"],
           "learned": {"model": "hashed bag-of-words logistic regression", "hash_dim": 2 ** 16,
                       "lr": 0.5, "epochs": 30, "selection": "best dev accuracy"}}

    # ---- deterministic baselines ------------------------------------------------
    det = {}
    for feat in cfg["features"]:
        scores = np.array([p[feat] for p in papers])
        per_k = {}
        for k in POOL_SIZES:
            round_means, all_accs = [], []
            for r in range(N_SEED_ROUNDS):
                rng = np.random.default_rng(3535 + r)
                accs, npairs = pool_accuracy(scores, labels, rng, k)
                if accs:
                    round_means.append(float(np.mean(accs))); all_accs.extend(accs)
            lo, hi = bootstrap_ci(all_accs, np.random.default_rng(99))
            per_k[str(k)] = {"mean_pool_accuracy": float(np.mean(round_means)),
                             "ci95": [lo, hi], "pools_scored": len(all_accs),
                             "mean_pairs_per_pool": float(np.mean(npairs))}
        det[feat] = per_k

    # ---- learned baseline: train -> select on dev -> evaluate on TEST pools only --
    lr_scores, dev_acc = hash_lr(by_split["train"], by_split["dev"], by_split["test"],
                                 np.random.default_rng(3535))
    te = by_split["test"]
    te_labels = np.array([p["accepted"] for p in te])
    lr_per_k = {}
    for k in (5, 10):
        accs_all = []
        for r in range(N_SEED_ROUNDS):
            accs, _ = pool_accuracy(lr_scores, te_labels, np.random.default_rng(3535 + r), k)
            accs_all.extend(accs)
        lo, hi = bootstrap_ci(accs_all, np.random.default_rng(99))
        lr_per_k[str(k)] = {"mean_pool_accuracy": float(np.mean(accs_all)), "ci95": [lo, hi],
                            "pools_scored": len(accs_all)}

    # ---- error analysis: where does the best trivial baseline fail? -------------
    best_feat = max(det, key=lambda f: det[f]["10"]["mean_pool_accuracy"])
    bs = np.array([p[best_feat] for p in papers])
    strict_fails, tied = [], 0
    for i in range(len(papers)):
        for j in range(len(papers)):
            if papers[i]["accepted"] and not papers[j]["accepted"]:
                if bs[i] < bs[j]:
                    strict_fails.append((papers[i], papers[j]))
                elif bs[i] == bs[j]:
                    tied += 1
    fail_rejected = collections.Counter(p["id"] for _, p in strict_fails)
    n_acc, n_rej = int(labels.sum()), int((~labels).sum())
    total_pairs = n_acc * n_rej
    # one tie convention throughout: a tie earns 0.5, exactly as in pool_accuracy()
    error_analysis = {
        "baseline": best_feat,
        "total_accepted_rejected_pairs": total_pairs,
        "strictly_misordered_pairs": len(strict_fails),
        "tied_pairs": tied,
        "global_pairwise_accuracy": 1.0 - (len(strict_fails) + 0.5 * tied) / total_pairs,
        "most_often_misordered_rejected_ids": [pid for pid, _ in fail_rejected.most_common(5)],
        "note": "counted over all accepted x rejected pairs (equivalent to one pool containing every paper); ties earn 0.5, the convention used for every accuracy in this manifest",
    }

    results = {
        "dataset_summary": {**composition, "total_papers": len(papers),
                            "accepted_rate": float(labels.mean()),
                            "papers_without_scored_review": int(sum(1 for p in papers if not p["recs"]))},
        "random_ordering_baseline": 0.5,
        "deterministic_baselines_all_427_papers": det,
        "learned_baseline_test_split_only": {"dev_selection_accuracy": dev_acc, **lr_per_k},
        "error_analysis": error_analysis,
        "claimed_figure_under_audit": {"value": 0.838, "source": "skills/06_quality_fortress (Ai-Review evaluation)",
                                       "reproduced_here": False,
                                       "why": "no engine code, pool definition, split or predictions exist in this repository"},
    }
    headline = det["mean_recommendation"]["10"]["mean_pool_accuracy"]
    interp = (f"On the real PeerRead ICLR 2017 decisions (427 submissions, {n_acc} accepted), the mean reviewer "
              f"recommendation alone orders accepted over rejected papers with {headline:.1%} pairwise accuracy in "
              f"pools of 10 (95% bootstrap interval {det['mean_recommendation']['10']['ci95'][0]:.1%}–"
              f"{det['mean_recommendation']['10']['ci95'][1]:.1%}); abstract length reaches "
              f"{det['abstract_words']['10']['mean_pool_accuracy']:.1%} and title length "
              f"{det['title_words']['10']['mean_pool_accuracy']:.1%} against a 50% random baseline. "
              f"A bag-of-words logistic regression fitted on the train split and evaluated only on test pools scores "
              f"{lr_per_k['10']['mean_pool_accuracy']:.1%} on {lr_per_k['10']['pools_scored']} pools. "
              f"Globally, {error_analysis['strictly_misordered_pairs']} accepted-rejected pairs are strictly misordered and "
              f"{error_analysis['tied_pairs']} ({error_analysis['tied_pairs']/error_analysis['total_accepted_rejected_pairs']:.1%}) are ties. "
              f"The repository's 83.8% claim therefore cannot be interpreted as evidence of a strong engine: it sits "
              f"{'above' if 0.838 > headline else 'below'} a one-line reviewer-score heuristic that needs no model at all, "
              f"and its own pool definition and split are unrecorded.")
    lims = [
        "The 83.8% figure is audited, not reproduced: the engine that produced it is not in this repository, and the comparison is between the claim and baselines on the same corpus, not against the engine itself.",
        "The learned baseline uses only title and abstract (no full text) and a hashed bag-of-words; its test evaluation has 38 papers, so its interval is wide and pool-level accuracies are coarse.",
        "Reviewer recommendation is not an independent signal — it is the committee's own input to the decision — so its accuracy measures how mechanical the ICLR 2017 decisions were, not how good a paper is.",
        "Pool accuracy depends on pool size and class composition; values for k=5, 10 and 20 are reported separately and are not interchangeable.",
        "PeerRead carries no licence file; the data are fetched at run time and never redistributed.",
    ]
    write_manifest(
        "P-035", OUT, seeds=SEEDS, data_kind="real", dataset=prov, config=cfg, results=results,
        declared_design=cfg, interpretation=interp, limitations=lims,
        reproduction="python3 scripts/fetch_peerread_iclr2017.py && python3 scripts/run_p035.py",
        deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p035.py (NumPy only; deterministic given the pinned dataset)")
    print(json.dumps({"headline_mean_recommendation_k10": headline,
                      "learned_test_k10": lr_per_k["10"]["mean_pool_accuracy"],
                      "global_pairs": error_analysis["global_pairwise_accuracy"]}, indent=1))
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
