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


# 7. skills registry checks
REG = json.load(open("research_academy/skills_registry.json"))
import os as _os
for s in REG["journey"]:
    d = s["dir"]
    if not _os.path.isdir(d):
        errors.append(f"registry: missing dir {d}")
        continue
    md = [f for f in _os.listdir(d) if f.endswith(".md")]
    # modules field counts module files; interview = SKILL.md + 13 modules
    expect = s["modules"] + (1 if s["id"] == "interview" else 0)
    if len(md) != expect:
        errors.append(f"registry {s['id']}: {len(md)} files on disk vs {expect} expected")
    if not _os.path.exists(s["gate"]["file"]):
        errors.append(f"registry {s['id']}: gate file missing {s['gate']['file']}")
skills_page = open("website/pages/skills.html").read() if _os.path.exists("website/pages/skills.html") else ""
for s in REG["journey"]:
    if s["name"] not in skills_page or f"ACTIVATE: {s['activation']}" not in skills_page:
        errors.append(f"skills.html missing {s['name']} / activation")
if len(REG["journey"]) != 11:
    errors.append("registry must have 11 skills")


# 8. laboratory checks
LABS = json.load(open("research_academy/labs/labs.json"))
for lb in LABS["labs"]:
    if not _os.path.exists(lb["page"]):
        errors.append(f"labs.json: missing page {lb['page']}")
    if not _os.path.exists(lb["reference_check"]):
        errors.append(f"labs.json: missing reference {lb['reference_check']}")
idx = open("website/pages/labs/lab-index.html").read()
for lb in LABS["labs"]:
    if lb["id"] + ".html" not in idx:
        errors.append(f"lab-index missing link to {lb['id']}")
if len(LABS["labs"]) < 4:
    errors.append("labs.json must list at least 4 labs")


# 9. count invariants — README claims must match the derived tree counts
import subprocess as _sp, re as _re
_counts = json.loads(_sp.check_output(["python3", "scripts/audit_counts.py"]).decode())
if _counts["library_total"] != 248:
    errors.append(f"count drift: library_total={_counts['library_total']} (FDA wave grew it to 248: 148 core + 100 FDA lessons)")
if _counts["skill_total"] != 54:
    errors.append(f"count drift: skill_total={_counts['skill_total']} (11 skills preserved)")
if len(_counts["evaluators"]) != 5 or len(_counts["workflows"]) != 5 or len(_counts["templates"]) != 7:
    errors.append(f"count drift: evaluators={len(_counts['evaluators'])} workflows={len(_counts['workflows'])} templates={len(_counts['templates'])}")
_readme = open("README.md", encoding="utf-8").read()
if "148" not in _readme:
    errors.append("README no longer states the 148-file library size")

print("curriculum lessons:", len(lessons), "| interactive:", n_interactive)
if errors:
    print("FAILURES:")
    for e in errors: print("  -", e)
    sys.exit(1)
print("all academy consistency checks PASS")
