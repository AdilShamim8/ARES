#!/usr/bin/env python3
"""Registry and count-consistency gate.

Two failure modes brought this suite into existence:
1. The registry drifted from the tree (a results file added, the registry not
   rebuilt). The gate rebuilds the registry in memory and compares.
2. A page kept a stale literal count: the live site said "20 implemented / 17
   executed" for ten days while the tree held 34 / 31. The gate reads every
   project-count claim in README.md, index.html and the projects page and
   requires each to equal the registry.

Exit code 1 on any mismatch. Run: python3 tests/test_registry.py
"""
import importlib.util
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(REPO, "research_academy", "projects", "registry.json")


def load_builder():
    spec = importlib.util.spec_from_file_location(
        "bpr", os.path.join(REPO, "scripts", "build_project_registry.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    fails = []
    builder = load_builder()
    fresh, problems = builder.build()
    for p in problems:
        fails.append(f"registry problem: {p}")
    with open(REGISTRY, encoding="utf-8") as fh:
        committed = json.load(fh)
    if committed != fresh:
        fails.append("registry.json is stale — run: python3 scripts/build_project_registry.py")
    reg = fresh
    c = reg["counts"]
    documented = sum(1 for p in reg["projects"] if p["maturity"] >= 2)

    # --- every displayed project-count claim must equal the registry -------
    claim = re.compile(
        r"(\d+)\s+(documented|built|executed|learner-executed protocols|on real data|on synthetic data|"
        r"of the staged 100|of 100 projects|of the 100-project)|first (\d+)\s+(?:built|are|projects)", re.I)
    for rel in ("README.md", "index.html", "website/pages/projects.html"):
        with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
            text = fh.read()
        for m in claim.finditer(text):
            n = int(m.group(1) or m.group(3))
            what = (m.group(2) or "first").lower()
            if what in ("documented", "built", "of the staged 100", "of 100 projects", "of the 100-project", "first"):
                if n != documented:
                    fails.append(f"{rel}: claims {m.group(0)!r} but registry documents {documented} projects")
            elif what == "executed":
                if n != c["executed"]:
                    fails.append(f"{rel}: claims {m.group(0)!r} but registry executes {c['executed']}")
            elif what == "learner-executed protocols":
                if n != c["protocols"]:
                    fails.append(f"{rel}: claims {m.group(0)!r} but registry has {c['protocols']} protocols")
            elif what == "on real data":
                if n != c["executed_real"]:
                    fails.append(f"{rel}: claims {m.group(0)!r} but registry has {c['executed_real']} real-data experiments")
            elif what == "on synthetic data":
                if n != c["executed_synthetic"]:
                    fails.append(f"{rel}: claims {m.group(0)!r} but registry has {c['executed_synthetic']} synthetic experiments")

    # --- structural invariants --------------------------------------------
    if sum(v["target"] for v in c["by_category"].values()) != reg["target_total"]:
        fails.append("category targets do not sum to target_total")
    if sum(v["built"] for v in c["by_category"].values()) != c["implemented"]:
        fails.append("by_category built counts do not sum to implemented")
    ids = [p["id"] for p in reg["projects"]]
    if ids != sorted(ids):
        fails.append("registry projects are not sorted by id")
    for p in reg["projects"]:
        for kind, path in p["artifacts"].items():
            if path and not os.path.exists(os.path.join(REPO, path)):
                fails.append(f"{p['id']}: registry lists missing artifact {path}")
        if p["executed"]:
            if not p["artifacts"]["runner"] or not p["artifacts"]["results"]:
                fails.append(f"{p['id']}: executed without runner or results")
            if p["data_kind"] not in ("synthetic", "real"):
                fails.append(f"{p['id']}: executed without an explicit data_kind")
            if p["maturity"] >= 6 and not p["artifacts"]["reproduction"]:
                fails.append(f"{p['id']}: maturity >= 6 without a reproduction record")
        if p["maturity"] == 7 and not os.path.exists(os.path.join(
                REPO, p["artifacts"]["reproduction"] or "")):
            fails.append(f"{p['id']}: level 7 requires an external-evidence reproduction record")

    for f in fails:
        print("REGISTRY FAIL", f)
    if fails:
        print(f"registry gate: {len(fails)} failure(s)")
        sys.exit(1)
    print(f"registry gate PASS: {c['cataloged']} cataloged, {documented} documented, "
          f"{c['executed']} executed, {c['protocols']} protocols; README, homepage and "
          f"projects page agree with the tree")


if __name__ == "__main__":
    main()
