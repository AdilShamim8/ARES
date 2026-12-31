#!/usr/bin/env python3
"""Register a project record and refresh everything derived from it.

    python3 scripts/register_project.py --num 36 --title "..." --cat rwd-evidence \
        --level intermediate --duration "~2h" --question "..." \
        --relies "Academy D12" "CM-03" --one-liner "..."

Appends (or replaces) the record in research_academy/projects/catalog.json,
derives the catalog counts, then runs the chain that must follow any catalog
change: build_project_registry -> build_projects_page -> sync_counts, and the
registry gate. The status is derived from the artifacts on disk, so a project
with a runner and a results manifest becomes 'executed-and-verified'
automatically; one with only a README becomes 'template-complete'.
"""
import argparse
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(REPO, "research_academy", "projects", "catalog.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--num", type=int, required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--cat", required=True)
    ap.add_argument("--level", default="intermediate")
    ap.add_argument("--duration", default="~2h")
    ap.add_argument("--question", required=True)
    ap.add_argument("--relies", nargs="*", default=[])
    ap.add_argument("--one-liner", required=True)
    a = ap.parse_args()

    cat = json.load(open(CAT, encoding="utf-8"))
    if a.cat not in cat["target_distribution"]:
        sys.exit(f"category {a.cat!r} is not in target_distribution: {sorted(cat['target_distribution'])}")
    d = f"projects/project-{a.num:03d}"
    executed = os.path.exists(os.path.join(REPO, d, "results.json")) and os.path.exists(
        os.path.join(REPO, f"scripts/run_p{a.num:03d}.py"))
    status = "executed-and-verified" if executed else "template-complete"
    rec = {"id": f"P-{a.num:03d}", "num": a.num, "title": a.title, "cat": a.cat, "status": status,
           "level": a.level, "duration": a.duration, "question": a.question, "relies": a.relies,
           "one_liner": a.one_liner}
    cat["projects"] = [p for p in cat["projects"] if p["num"] != a.num] + [rec]
    cat["projects"].sort(key=lambda p: p["num"])
    cat["counts"] = {s: sum(1 for p in cat["projects"] if p["status"] == s) for s in {p["status"] for p in cat["projects"]}}
    with open(CAT, "w", encoding="utf-8") as fh:
        json.dump(cat, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"registered {rec['id']} as {status}")
    for cmd in (["scripts/build_project_registry.py"], ["scripts/build_projects_page.py"],
                ["scripts/sync_counts.py"], ["tests/test_registry.py"]):
        r = subprocess.run([sys.executable, *cmd], cwd=REPO, capture_output=True, text=True)
        print("  ", " ".join(cmd), "->", "OK" if r.returncode == 0 else "FAIL")
        if r.returncode != 0:
            print(r.stdout[-1500:], r.stderr[-1500:])
            sys.exit(1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
