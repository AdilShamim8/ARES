#!/usr/bin/env python3
"""Build the canonical project registry from the repository tree.

The registry (`research_academy/projects/registry.json`) is DERIVED, never
hand-edited: it reconciles the catalog records in `catalog.json` against the
artifacts that actually exist (README, runner script, results manifest) and
assigns every project an explicit maturity level on the seven-point scale:

  1 planned                     catalog record only
  2 protocol-documented         README, no runner, no results
  3 implementation-available    runner script, no results
  4 executed-synthetic          runner + results manifest (synthetic data)
  5 executed-real               runner + results manifest on real data/models
  6 internally-reproduced       a recorded rerun matched the committed manifest
  7 independently-reproduced    only with recorded external evidence

Every displayed project count (README, homepage, projects page) reads from
this file, so the 20/26/34 disagreement of December 2026 cannot recur: there
is one number and one place it comes from.

The script FAILS (exit 1) when the tree disagrees with the catalog — a
project folder without a record, a record without its artifacts, a status the
artifacts do not support, or a category outside the declared distribution.

Usage: python3 scripts/build_project_registry.py [--check]
  --check  exit 1 if the committed registry differs from a fresh build
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(REPO, "research_academy", "projects", "catalog.json")
REGISTRY = os.path.join(REPO, "research_academy", "projects", "registry.json")

MATURITY = {
    1: "planned",
    2: "protocol-documented",
    3: "implementation-available",
    4: "executed-synthetic",
    5: "executed-real",
    6: "internally-reproduced",
    7: "independently-reproduced",
}
IMPLEMENTED_MIN = 3   # maturity at or above this counts as "built"
EXECUTED_MIN = 4      # maturity at or above this counts as "executed"


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def artifact_paths(num):
    return {
        "readme": f"projects/project-{num:03d}/README.md",
        "runner": f"scripts/run_p{num:03d}.py",
        "results": f"projects/project-{num:03d}/results.json",
        "reproduction": f"projects/project-{num:03d}/reproduction.json",
    }


def data_kind_of(results):
    """Real versus synthetic is an explicit declaration in the manifest
    (`"data_kind": "synthetic" | "real"`), never inferred from prose: an
    earlier text heuristic misread P-004's "no real data source" as real."""
    kind = results.get("data_kind")
    if kind in ("synthetic", "real"):
        return kind
    return "undeclared"


def classify(record, paths):
    """Return (maturity, problems) for one project from its artifacts."""
    problems = []
    have = {k: os.path.exists(os.path.join(REPO, v)) for k, v in paths.items()}
    status = record.get("status")
    results = load_json(os.path.join(REPO, paths["results"])) if have["results"] else None

    if not have["readme"]:
        maturity = 1
    elif not have["runner"]:
        maturity = 2
    elif not have["results"]:
        maturity = 3
    else:
        maturity = 5 if results and data_kind_of(results) == "real" else 4

    if have["reproduction"]:
        rep = load_json(os.path.join(REPO, paths["reproduction"]))
        if maturity >= EXECUTED_MIN and rep.get("matched") is True:
            maturity = 6
            # Level 7 is never assigned by this script: it requires evidence
            # from outside this repository, recorded by a human.
            if rep.get("external_evidence_url"):
                maturity = 7
        elif maturity >= EXECUTED_MIN:
            pass  # a recorded mismatch is a finding (counted below), not a registry error
        elif maturity < EXECUTED_MIN:
            problems.append("reproduction.json present for a project without results")

    # The catalog status must be supported by the artifacts.
    if status == "executed-and-verified" and maturity < EXECUTED_MIN:
        problems.append(f"status '{status}' but maturity is {MATURITY[maturity]}")
    if status == "template-complete" and maturity >= EXECUTED_MIN:
        problems.append(f"status '{status}' but results/runner exist (maturity {MATURITY[maturity]})")
    if maturity >= EXECUTED_MIN:
        if not have["runner"]:
            problems.append("results without a runner script")
        if not isinstance(results.get("reproduction"), str) or "python3" not in results.get("reproduction", ""):
            problems.append("results manifest lacks a runnable 'reproduction' command")
        if not isinstance(results.get("recorded"), str) or not re.match(r"\d{4}-\d{2}-\d{2}$", results.get("recorded", "")):
            problems.append("results manifest lacks an ISO 'recorded' date")
        if not isinstance(results.get("limitations"), (str, list)) or not results.get("limitations"):
            problems.append("results manifest lacks 'limitations'")
        if results.get("data_kind") not in ("synthetic", "real"):
            problems.append("results manifest lacks an explicit data_kind ('synthetic' or 'real')")
    return maturity, problems, have, results


def build():
    catalog = load_json(CATALOG)
    records = catalog["projects"]
    distribution = catalog["target_distribution"]
    problems = []

    nums_in_catalog = [r["num"] for r in records]
    if len(set(nums_in_catalog)) != len(nums_in_catalog):
        problems.append("duplicate project numbers in catalog")
    folders = sorted(int(m.group(1)) for d in os.listdir(os.path.join(REPO, "projects"))
                     if (m := re.match(r"project-(\d{3})$", d)))
    for n in folders:
        if n not in nums_in_catalog:
            problems.append(f"projects/project-{n:03d}/ exists without a catalog record")
    for n in nums_in_catalog:
        if n not in folders:
            problems.append(f"catalog record P-{n:03d} has no projects/project-{n:03d}/ folder")

    projects = []
    for rec in sorted(records, key=lambda r: r["num"]):
        if rec["cat"] not in distribution:
            problems.append(f"{rec['id']}: category '{rec['cat']}' is not in target_distribution")
        if rec["id"] != f"P-{rec['num']:03d}":
            problems.append(f"{rec['id']}: id does not match num {rec['num']}")
        paths = artifact_paths(rec["num"])
        maturity, p, have, results = classify(rec, paths)
        problems.extend(f"{rec['id']}: {x}" for x in p)
        projects.append({
            "id": rec["id"],
            "num": rec["num"],
            "title": rec["title"],
            "category": rec["cat"],
            "level": rec.get("level"),
            "duration": rec.get("duration"),
            "question": rec.get("question"),
            "relies": rec.get("relies", []),
            "one_liner": rec.get("one_liner"),
            "catalog_status": rec.get("status"),
            "maturity": maturity,
            "maturity_label": MATURITY[maturity],
            "implemented": maturity >= IMPLEMENTED_MIN,
            "executed": maturity >= EXECUTED_MIN,
            "data_kind": data_kind_of(results) if results else None,
            "recorded": results.get("recorded") if results else None,
            "reproduction": results.get("reproduction") if results else None,
            "artifacts": {k: (v if have[k] else None) for k, v in paths.items()},
        })

    by_maturity = {MATURITY[k]: 0 for k in MATURITY}
    by_category = {k: {"name": v["name"], "target": v["target"], "built": 0, "executed": 0} for k, v in distribution.items()}
    undeclared = []
    for p in projects:
        by_maturity[MATURITY[p["maturity"]]] += 1
        if p["category"] in by_category:
            by_category[p["category"]]["built"] += int(p["implemented"])
            by_category[p["category"]]["executed"] += int(p["executed"])
        if p["executed"] and p["data_kind"] != "synthetic" and p["data_kind"] != "real":
            undeclared.append(p["id"])

    executed = [p for p in projects if p["executed"]]
    registry = {
        "schema_version": "1.0.0",
        "generated_by": "scripts/build_project_registry.py",
        "source_of_truth": "research_academy/projects/catalog.json reconciled against the repository tree",
        "maturity_scale": {str(k): v for k, v in MATURITY.items()},
        "target_total": catalog["target_total"],
        "counts": {
            "cataloged": len(projects),
            "implemented": sum(p["implemented"] for p in projects),
            "executed": len(executed),
            "executed_synthetic": sum(1 for p in executed if p["data_kind"] == "synthetic"),
            "executed_real": sum(1 for p in executed if p["data_kind"] == "real"),
            "internally_reproduced": sum(1 for p in projects if p["maturity"] == 6),
            "protocols": sum(1 for p in projects if p["maturity"] == 2),
            "planned": sum(1 for p in projects if p["maturity"] == 1),
            "remaining_to_target": catalog["target_total"] - sum(p["implemented"] for p in projects),
            "by_maturity": by_maturity,
            "by_category": by_category,
            "data_kind_undeclared": undeclared,
            "reproduction_mismatches": [p["id"] for p in projects
                                       if p["artifacts"]["reproduction"] and p["maturity"] < 6],
        },
        "projects": projects,
    }
    return registry, problems


def main():
    check = "--check" in sys.argv
    registry, problems = build()
    c = registry["counts"]
    print(f"registry: {c['cataloged']} cataloged · {c['implemented']} implemented · "
          f"{c['executed']} executed ({c['executed_synthetic']} synthetic, {c['executed_real']} real) · "
          f"{c['protocols']} protocols · {c['remaining_to_target']} to target")
    for p in problems:
        print("REGISTRY FAIL", p)
    if problems:
        sys.exit(1)
    rendered = json.dumps(registry, indent=2, ensure_ascii=False) + "\n"
    if check:
        with open(REGISTRY, encoding="utf-8") as fh:
            if fh.read() != rendered:
                print("REGISTRY STALE — run: python3 scripts/build_project_registry.py")
                sys.exit(1)
        print("registry is current")
        return
    with open(REGISTRY, "w", encoding="utf-8") as fh:
        fh.write(rendered)
    print("wrote", os.path.relpath(REGISTRY, REPO))


if __name__ == "__main__":
    main()
