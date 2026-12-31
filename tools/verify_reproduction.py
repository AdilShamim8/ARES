#!/usr/bin/env python3
"""Reproduce an experiment and record whether the rerun matches.

Runs the manifest's own `reproduction` command, compares the reproducible
view of the freshly written manifest (everything except the recording date,
environment and wall-clock timing) with the committed one, restores the
committed file, and writes `projects/<id>/reproduction.json`. The registry
builder reads that record: a matched rerun promotes the project to maturity
6 (internally reproduced); a mismatch is recorded as a mismatch.

Usage:
  python3 tools/verify_reproduction.py P-035 [P-021 ...]
  python3 tools/verify_reproduction.py --all          # every executed project
  python3 tools/verify_reproduction.py --all --only-schema-2   # only schema-2 manifests
Exit code 1 if any rerun fails to reproduce.
"""
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import compare_manifests, reproducible_view, write_reproduction_record  # noqa: E402

REGISTRY = os.path.join(ROOT, "research_academy", "projects", "registry.json")


def projects_to_check(argv):
    with open(REGISTRY, encoding="utf-8") as fh:
        reg = json.load(fh)
    ids = [p["id"] for p in reg["projects"] if p["executed"]]
    if "--all" in argv:
        return ids
    want = [a for a in argv if a.startswith("P-")]
    return [i for i in ids if i in want]


def reproduce(pid):
    d = os.path.join(ROOT, "projects", pid.lower().replace("p-", "project-"))
    path = os.path.join(d, "results.json")
    with open(path, "rb") as fh:
        committed_bytes = fh.read()
    committed = json.loads(committed_bytes)
    if committed.get("schema_version") != "2.0" and "--only-schema-2" in sys.argv:
        return pid, "skipped", []
    cmd = committed.get("reproduction", "").split(";")[0].strip()
    if "&&" in cmd:
        parts = [c.strip() for c in cmd.split("&&")]
    else:
        parts = [cmd]
    for c in parts:
        if not c.startswith("python3 "):
            return pid, "unsupported-command", [c]
        r = subprocess.run(c.split(), cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            return pid, "run-failed", [r.stderr[-800:]]
    try:
        with open(path, encoding="utf-8") as fh:
            rerun = json.load(fh)
    except ValueError as e:
        return pid, "unparseable", [str(e)]
    view = reproducible_view(committed)
    diffs = compare_manifests(committed, rerun)
    matched = not diffs
    # restore the committed bytes so a reproduction check never dirties the tree
    with open(path, "wb") as fh:
        fh.write(committed_bytes)
    write_reproduction_record(d, experiment_id=pid, matched=matched, diffs=diffs[:50],
                              rerun_sha256=hashlib.sha256(view.encode()).hexdigest(),
                              note=("reproducible view compared after rerunning: " + cmd))
    return pid, ("matched" if matched else "MISMATCH"), diffs[:50]


def main():
    ids = projects_to_check(sys.argv[1:])
    if not ids:
        sys.exit("no matching executed projects (run scripts/build_project_registry.py first)")
    bad = 0
    for pid in ids:
        try:
            pid, status, info = reproduce(pid)
        except Exception as e:  # record, do not hide
            pid, status, info = pid, f"ERROR {type(e).__name__}", [str(e)]
        print(f"{status:18s} {pid}" + (f"  {len(info)} diff(s)" if info else ""))
        for line in info[:5]:
            print("     ", line)
        if status not in ("matched", "skipped"):
            bad += 1
    if bad:
        print(f"reproduction: {bad} project(s) did not reproduce")
        sys.exit(1)
    print(f"reproduction: all {len(ids)} checked project(s) reproduced")


if __name__ == "__main__":
    main()
