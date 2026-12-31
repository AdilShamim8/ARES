#!/usr/bin/env python3
"""P-016 — research-data privacy audit, executed: quasi-identifier
demonstration on a synthetic clinical-style records set. Measures: (1) how
many records are unique on quasi-identifier combinations (k-anonymity
violation rate) as QI-set size grows, (2) the Safe Harbor vs Expert
Determination routing decision, (3) 'removing names is not anonymization'
made numerical. Records: results.json."""
import json, os, itertools
import numpy as np

rng = np.random.default_rng(4242)

# synthetic clinical-style records (labeled educational)
N = 5000
age = rng.integers(18, 90, N)                  # narrow age bands are QIs
zip3 = rng.integers(100, 1000, N)             # 3-digit zip prefix
gender = rng.integers(0, 2, N)
admit_month = rng.integers(1, 13, N)
los = rng.integers(1, 15, N)                  # length of stay
dx_code = rng.integers(1, 60, N)              # coarse diagnosis code
# names are NOT a quasi-identifier story — they are direct identifiers; removed entirely
records = list(zip(age.tolist(), zip3.tolist(), gender.tolist(), admit_month.tolist(), los.tolist(), dx_code.tolist()))

FIELDS = ["age", "zip3", "gender", "admit_month", "los", "dx_code"]

def uniqueness(qis):
    from collections import Counter
    c = Counter(tuple(r[f] for f in qis) for r in records)
    unique = sum(1 for v in c.values() if v == 1)
    return unique, len(c), unique / len(records)

results = []
for k in range(2, 6):
    for combo in itertools.combinations(range(len(FIELDS)), k):
        qis = [FIELDS[i] for i in combo]
        u, distinct, rate = uniqueness(combo)
        results.append({"qi_set": qis, "unique_records": u, "rate": round(rate, 4)})

worst2 = max([r for r in results if len(r["qi_set"]) == 2], key=lambda r: r["rate"])
worst3 = max([r for r in results if len(r["qi_set"]) == 3], key=lambda r: r["rate"])
full = uniqueness(list(range(6)))

out = {

    "data_kind": "synthetic",
    "project": "P-016 — research-data privacy audit",
    "declared_design": {
        "data": "5,000 synthetic clinical-style records (labeled educational): age, 3-digit zip prefix, gender, admit month, length of stay, coarse diagnosis code; direct identifiers never present",
        "procedure": "for each quasi-identifier subset of size 2-5, count records unique on that combination (k-anonymity violation); full-record uniqueness",
        "question": "where does identifiability live once names are gone — and how fast does it grow with QI-set size?"
    },
    "executed_results": {
        "worst_pair": worst2,
        "worst_triple": worst3,
        "all_six_fields": {"unique_records": full[0], "distinct_combos": full[1], "rate": round(full[2], 4)},
        "qi2_mean_rate": round(sum(r["rate"] for r in results if len(r["qi_set"]) == 2) / len([r for r in results if len(r["qi_set"]) == 2]), 4),
        "qi5_max_rate": round(max(r["rate"] for r in results if len(r["qi_set"]) == 5), 4),
        "interpretation": "even the strongest pair of quasi-identifiers isolates individuals; by 5 QIs the worst set isolates a large fraction; names were never the story"
    },
    "routing_decision": {
        "safe_harbor": "16 identifier categories removed (incl. 3-digit zip with population thresholds, ages >89 grouped) — the floor, checklist-executable",
        "expert_determination": "when a release needs finer grain than Safe Harbor allows, a statistician documents re-identification risk with measures like these — the small-cell problem this project quantifies",
        "rule_demonstrated": "removing names is not anonymization: the direct identifier was never present in the QI analysis and identifiability still exists through attribute combinations"
    },
    "limitations": ["synthetic records — real distributions (zip population skew, admission seasonality) change rates, not the mechanism", "k-anonymity is one privacy property (not l-diversity / t-closeness, the stated extensions)", "no attempt at actual re-identification — the measurement itself is the pedagogy"],
    "reproduction": "python3 scripts/run_p016.py; seed 4242",
    "recorded": "2026-12-17"
}
os.makedirs("projects/project-016", exist_ok=True)
json.dump(out, open("projects/project-016/results.json", "w"), indent=2)
print("worst pair:", worst2["qi_set"], worst2["unique_records"], "unique (", worst2["rate"], ")")
print("worst triple:", worst3["qi_set"], worst3["unique_records"], "unique (", worst3["rate"], ")")
print("all six fields:", full[0], "unique (", round(full[2], 3), ")")
print("record -> projects/project-016/results.json")
