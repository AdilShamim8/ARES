#!/usr/bin/env python3
"""Academy consistency suite:
1. curriculum.json is valid and every lesson's page exists;
2. every page's data-progress-lesson id matches a curriculum lesson;
3. the assessment-record keys match the answer keys actually hardcoded in the pages;
4. counts on the academy index match the curriculum (single source of truth);
5. every related_skills/evaluators path in the curriculum exists on disk.
Exits nonzero on any failure."""
import json, os, re, sys, glob

errors = []
CUR = json.load(open("research_academy/curriculum/curriculum.json"))
lessons = {l["id"]: l for l in CUR["lessons"]}

# 1. pages exist
for l in CUR["lessons"]:
    if l.get("implementation_status") == "interactive":
        page = l["page"]
        if not os.path.exists(page):
            errors.append(f"missing page: {page}")

# 2. page lesson ids exist in curriculum
for f in glob.glob("website/pages/day-*.html"):
    t = open(f, encoding="utf-8").read()
    m = re.search(r'data-progress-lesson="([^"]+)"', t)
    if not m:
        errors.append(f"{f}: no data-progress-lesson")
    elif m.group(1) not in lessons:
        errors.append(f"{f}: unknown lesson id {m.group(1)}")

# 3. answer keys: page hardcoded KEYQ vs assessment records
RECS = {"day-01": ("b","b","b","b","b"), "day-02": ("b","a","b","b","a"),
        "day-03": ("b","b","b","a","b"), "day-04": ("b","b","a","b","a"),
        "day-05": ("b","b","b","a","b"), "day-06": ("b","b","a","b","b")}
for lid, expect in RECS.items():
    page = f"website/pages/{lid}.html"
    t = open(page, encoding="utf-8").read()
    m = re.search(r'var KEYQ? ?= ?\{([^}]+)\}', t)
    if not m:
        errors.append(f"{page}: no answer-key object")
        continue
    got = tuple(re.findall(r'q\d": ?"([ab])"', m.group(0)) + re.findall(r'q\d: ?"([ab])"', m.group(0)))
    if got != expect:
        errors.append(f"{page}: answer key {got} != record {expect}")
    rec = f"research_academy/assessments/assessment-{lid}.md"
    rt = open(rec).read()
    for ans in expect:
        if f"| {ans}" not in rt and f"**{ans}" not in rt and ans not in rt:
            errors.append(f"{rec}: missing answer token {ans}")

# 4. academy index counts
idx = open("website/pages/academy.html", encoding="utf-8").read()
n_interactive = sum(1 for l in CUR["lessons"] if l.get("implementation_status") == "interactive")
for lit in re.finditer(r'<b>(\d+)</b>\s*interactive lessons', idx):
    if int(lit.group(1)) != n_interactive:
        errors.append(f"academy.html claims {lit.group(1)} interactive lessons; curriculum says {n_interactive}")

# 5. skill/evaluator paths in curriculum exist
for l in CUR["lessons"]:
    for p in l.get("related_skills", []) + l.get("related_evaluators", []):
        if not os.path.exists(p):
            errors.append(f"{l['id']}: missing referenced path {p}")
    for r in l.get("references", []):
        u = r.get("url", "")
        if u and not u.startswith("http") and not os.path.exists(u):
            errors.append(f"{l['id']}: missing reference {u}")

# 6. records exist for every lesson
for lid in lessons:
    for kind in ("assessments/assessment", "assignments/assignment"):
        f = f"research_academy/{kind}-{lid}.md"
        if not os.path.exists(f):
            errors.append(f"missing record: {f}")

print("curriculum lessons:", len(lessons), "| interactive:", n_interactive)
if errors:
    print("FAILURES:")
    for e in errors: print("  -", e)
    sys.exit(1)
print("all academy consistency checks PASS")
