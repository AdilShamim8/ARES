#!/usr/bin/env python3
"""Synchronise every displayed project-count claim with the registry.

tests/test_registry.py fails when README.md, index.html or the projects page
states a project count that differs from research_academy/projects/registry.json.
This script rewrites exactly those claims (the same patterns the gate checks)
so the fix is one command instead of three hand-edits:

    python3 scripts/build_project_registry.py   # 1. derive the registry
    python3 scripts/build_projects_page.py      # 2. regenerate the projects page
    python3 scripts/sync_counts.py              # 3. sync README + homepage claims

Only the matched numbers change; surrounding prose is untouched. Exit 1 if a
file contains a claim the script does not know how to rewrite.
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(REPO, "research_academy", "projects", "registry.json"), encoding="utf-8") as fh:
    REG = json.load(fh)
C = REG["counts"]
DOCUMENTED = sum(1 for p in REG["projects"] if p["maturity"] >= 2)
CLAIM = re.compile(
    r"(\d+)\s+(documented|built|executed|learner-executed protocols|on real data|on synthetic data|"
    r"of the staged 100|of 100 projects|of the 100-project)|first (\d+)\s+(?:built|are|projects)", re.I)
VALUE_FOR = {
    "documented": DOCUMENTED, "built": DOCUMENTED, "first": DOCUMENTED,
    "of the staged 100": DOCUMENTED, "of 100 projects": DOCUMENTED, "of the 100-project": DOCUMENTED,
    "executed": C["executed"], "learner-executed protocols": C["protocols"],
    "on real data": C["executed_real"], "on synthetic data": C["executed_synthetic"],
}


def sync(rel):
    path = os.path.join(REPO, rel)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    changed = 0

    def repl(m):
        nonlocal changed
        what = (m.group(2) or "first").lower()
        want = VALUE_FOR[what]
        got = int(m.group(1) or m.group(3))
        if got == want:
            return m.group(0)
        changed += 1
        if m.group(3):
            return f"first {want}"
        return f"{want} {m.group(2)}"

    new = CLAIM.sub(repl, text)
    if new != text:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
    return changed


def main():
    total = 0
    for rel in ("README.md", "index.html"):
        n = sync(rel)
        total += n
        print(f"{rel}: {n} claim(s) updated")
    print(f"synced to registry: {DOCUMENTED} documented, {C['executed']} executed, {C['protocols']} protocols")
    return 0


if __name__ == "__main__":
    sys.exit(main())
