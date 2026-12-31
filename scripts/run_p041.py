#!/usr/bin/env python3
"""P-041 — Registry audit on REAL data: phases, enrollment and results
reporting in ClinicalTrials.gov.

What does a trial registry itself reveal about the evidence pipeline? Using
the public ClinicalTrials.gov API v2, this project takes a fixed query
(interventional studies for breast cancer), caches the records it reads,
and measures three things a beginner is usually told but rarely checks:

  1. how registered trials distribute across phases;
  2. whether enrollment rises with phase (the expected dose-escalation /
     confirmatory structure);
  3. what fraction of completed trials have posted results — the registry's
     own accountability gap — and how it varies by phase.

Pre-registered expectations: median enrollment rises from Phase 1 to
Phase 3; results posting is higher for later-phase trials (FDAAA 801
applies to certain trials, and later-phase trials are more likely to be
applicable trials).

Data: real, public registry records; fetched once and cached (the cache is
git-ignored); the NCT IDs and a content hash are recorded. The sample is
the first N records in the registry's default (relevance) order for the
query — NOT a random sample, which the limitations state plainly.

Usage: python3 scripts/run_p041.py            (fetches if the cache is missing)
"""
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

PROJ = os.path.join(ROOT, "projects", "project-041")
CACHE = os.path.join(PROJ, "data", "studies.json")
OUT = os.path.join(PROJ, "results.json")
QUERY = {"query.cond": "breast cancer", "filter.advanced": "AREA[StudyType]INTERVENTIONAL"}
N_RECORDS = 2000
FIELDS = ["NCTId", "BriefTitle", "Phase", "EnrollmentCount", "EnrollmentType", "OverallStatus",
          "ResultsFirstPostDate", "StudyFirstPostDate", "StartDate"]
API = "https://clinicaltrials.gov/api/v2/studies"
PHASE_RANK = {"NA": 0, "EARLY_PHASE1": 0.5, "PHASE1": 1, "PHASE2": 2, "PHASE3": 3, "PHASE4": 4}


def fetch():
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    params = {**QUERY, "pageSize": 100, "format": "json", "fields": ",".join(FIELDS)}
    token, records = None, []
    while len(records) < N_RECORDS:
        if token:
            params["pageToken"] = token
        url = API + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"Accept": "application/json",
                                                   "User-Agent": "ARES-registry-audit (research reproducibility check)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            page = json.loads(r.read().decode("utf-8"))
        records.extend(page.get("studies", []))
        token = page.get("nextPageToken")
        if not token:
            break
    records = records[:N_RECORDS]
    json.dump({"query": QUERY, "retrieved": time.strftime("%Y-%m-%d"),
               "source": API, "records": records}, open(CACHE, "w", encoding="utf-8"))
    return records


def max_phase(phases):
    ranks = [PHASE_RANK[p] for p in (phases or []) if p in PHASE_RANK]
    return max(ranks) if ranks else None


def label(rank):
    return {0: "NA", 0.5: "Early Phase 1", 1: "Phase 1", 2: "Phase 2", 3: "Phase 3", 4: "Phase 4"}.get(rank)


def analyse(records):
    rows = []
    for s in records:
        ps = s.get("protocolSection", {})
        design, status = ps.get("designModule", {}), ps.get("statusModule", {})
        rows.append({"nctId": ps.get("identificationModule", {}).get("nctId"),
                     "rank": max_phase(design.get("phases")),
                     "enroll": design.get("enrollmentInfo", {}).get("count"),
                     "enroll_type": design.get("enrollmentInfo", {}).get("type"),
                     "status": status.get("overallStatus"),
                     "has_results": bool(status.get("resultsFirstPostDateStruct"))})
    by_phase = {}
    for r in rows:
        if r["rank"] is None:
            continue
        d = by_phase.setdefault(label(r["rank"]), {"trials": 0, "enrollments": [], "completed": 0, "completed_with_results": 0})
        d["trials"] += 1
        if isinstance(r["enroll"], (int, float)):
            d["enrollments"].append(r["enroll"])
        if r["status"] == "COMPLETED":
            d["completed"] += 1
            d["completed_with_results"] += int(r["has_results"])
    out = {}
    for k, d in by_phase.items():
        e = sorted(d["enrollments"])
        out[k] = {"trials": d["trials"], "share": d["trials"] / len(rows),
                  "median_enrollment": e[len(e) // 2] if e else None,
                  "enrollment_reported": len(e),
                  "completed": d["completed"],
                  "completed_with_results_posted": d["completed_with_results"],
                  "results_posting_rate_completed": (d["completed_with_results"] / d["completed"]) if d["completed"] else None}
    ids = sorted(r["nctId"] for r in rows if r["nctId"])
    return out, {"records": len(rows), "distinct_nct_ids": len(ids),
                 "sha256_nct_ids": hashlib.sha256("\n".join(ids).encode()).hexdigest()}


def main():
    t0 = time.time()
    if os.path.exists(CACHE):
        cached = json.load(open(CACHE, encoding="utf-8"))
        records, retrieved = cached["records"], cached["retrieved"]
    else:
        records = fetch()
        retrieved = time.strftime("%Y-%m-%d")
    by_phase, ident = analyse(records)
    p1, p3 = by_phase.get("Phase 1", {}), by_phase.get("Phase 3", {})
    order_ok = all((by_phase.get(a, {}).get("median_enrollment") or 0) <= (by_phase.get(b, {}).get("median_enrollment") or 0)
                   for a, b in (("Phase 1", "Phase 2"), ("Phase 2", "Phase 3")))
    results = {"by_max_phase": by_phase, "sample": ident,
               "enrollment_rises_with_phase": order_ok,
               "enrollment_type_counts": {t: sum(1 for s in records if s.get("protocolSection", {}).get("designModule", {}).get("enrollmentInfo", {}).get("type") == t)
                                          for t in ("ACTUAL", "ESTIMATED")},
               "overall_status_counts": {k: sum(1 for s in records if s.get("protocolSection", {}).get("statusModule", {}).get("overallStatus") == k)
                                         for k in ("COMPLETED", "RECRUITING", "ACTIVE_NOT_RECRUITING", "NOT_YET_RECRUITING", "TERMINATED", "WITHDRAWN", "SUSPENDED", "ENROLLING_BY_INVITATION", "UNKNOWN")}}
    interp = (f"Among {ident['records']} registered interventional breast-cancer trials (the first {ident['records']} in the registry's relevance order, "
              f"retrieved {retrieved}; not a random sample), median enrollment "
              f"{'rises' if order_ok else 'does NOT rise'} monotonically from Phase 1 ({p1.get('median_enrollment')}) through Phase 2 "
              f"({by_phase.get('Phase 2', {}).get('median_enrollment')}) to Phase 3 ({p3.get('median_enrollment')}). Of completed trials with actual "
              f"enrollment, results are posted for {100 * (p1.get('results_posting_rate_completed') or 0):.0f}% of Phase 1 and "
              f"{100 * (p3.get('results_posting_rate_completed') or 0):.0f}% of Phase 3 trials. The registry is a record of what sponsors entered: "
              f"it shows the shape of the pipeline, and it shows where accountability ends — a trial can be completed with no results anywhere in it.")
    write_manifest(
        "P-041", OUT, seeds=[], data_kind="real", config={**QUERY, "n_records": N_RECORDS, "fields": FIELDS,
                                                          "phase_rule": "max phase among listed phases"}, results=results,
        declared_design={"query": QUERY, "n_records": N_RECORDS, "fields": FIELDS, "sample": "first records in default relevance order",
                         "expectations": ["median enrollment rises Phase 1 -> Phase 3", "results posting rises with phase"]},
        interpretation=interp,
        limitations=["Relevance-ordered, not random: shares by phase describe this page of the registry, not breast-cancer research as a whole.",
                     "Registry fields are sponsor-entered and unverified; 'completed with results posted' measures posting in this registry, not publication or quality.",
                     "Max-phase rule collapses combination phases (e.g. Phase 1/2) to the later phase.",
                     "The registry changes daily; reruns refetch only if the cache is deleted — the recorded hash identifies the exact sample."],
        dataset={"dataset": "ClinicalTrials.gov API v2 — interventional studies, query.cond='breast cancer'",
                 "source": API, "query": QUERY, "retrieved": retrieved, "records": ident["records"],
                 "sha256_nct_ids": ident["sha256_nct_ids"],
                 "license": "public U.S. government registry data (NLM); no redistribution beyond the cached identifiers"},
        reproduction="python3 scripts/run_p041.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p041.py (stdlib only)")
    print(json.dumps({"by_phase": {k: {kk: v[kk] for kk in ("trials", "median_enrollment", "results_posting_rate_completed")} for k, v in by_phase.items()},
                      "rises": order_ok}, indent=1))


if __name__ == "__main__":
    main()
