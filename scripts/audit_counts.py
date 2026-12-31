#!/usr/bin/env python3
"""Verified asset counts derived from the repository tree itself.
Single source of truth for audit documents; rerun any time the tree changes.

2026-12-31: adds the `platform` block (lessons, FDA lessons, clinical modules,
labs, site pages, frontier topics, and the project registry counts). Until
then this script — the declared single source of truth — counted nothing
about the learning platform, which is how three files came to disagree about
how many projects exist."""
import os, re, json, importlib.util
R = {"skills": {}, "skill_total": 0, "evaluators": [], "workflows": [], "templates": [],
     "examples": [], "library": {}, "library_total": 0, "root_docs": [], "total_md": 0}
for d in sorted(os.listdir("skills")):
    n = len([f for f in os.listdir(f"skills/{d}") if f.endswith(".md")])
    R["skills"][d] = n; R["skill_total"] += n
R["evaluators"] = [f for f in os.listdir("evaluators") if f.endswith(".md")]
R["workflows"] = [f for f in os.listdir("workflows") if f.endswith(".md")]
R["templates"] = [f for f in os.listdir("templates") if f.endswith(".md")]
R["examples"] = [f for f in os.listdir("examples") if f.endswith(".md")]
for rt, ds, fs in os.walk("research_paper_writing"):
    for f in fs:
        if f.endswith(".md") and f != "README.md":
            top = rt.split(os.sep)[1] if rt != "research_paper_writing" else "ROOT_FILES"
            R["library"][top] = R["library"].get(top, 0) + 1
            R["library_total"] += 1
R["root_docs"] = [f for f in os.listdir(".") if f.endswith(".md")]
R["total_md"] = sum(len([f for f in fs if f.endswith(".md")]) for rt, _, fs in os.walk(".") if ".git" not in rt)
# The learning platform, derived the same way: from the tree.
P = {}
cur = json.load(open("research_academy/curriculum/curriculum.json", encoding="utf-8"))
P["academy_lessons"] = len(cur.get("lessons", cur)) if isinstance(cur, dict) else len(cur)
P["fda_lessons"] = len([f for f in os.listdir("research_paper_writing/10_FDA_REGULATORY") if f.endswith(".md") and f != "README.md"])
P["clinical_modules"] = len([f for f in os.listdir("website/pages/clinical") if re.match(r"cm-\d+\.html$", f)])
P["labs"] = len([f for f in os.listdir("website/pages/labs") if re.match(r"lab-\d+\.html$", f)])
P["site_pages"] = sum(len(fs) for rt, _, fs in os.walk("website/pages"))
try:
    t = json.load(open("research_academy/frontier/topics.json", encoding="utf-8"))
    P["frontier_topics"] = len(t["topics"]) if isinstance(t, dict) else len(t)
except (OSError, ValueError):
    P["frontier_topics"] = None
spec = importlib.util.spec_from_file_location("bpr", "scripts/build_project_registry.py")
bpr = importlib.util.module_from_spec(spec); spec.loader.exec_module(bpr)
registry, problems = bpr.build()
P["projects"] = registry["counts"]
P["projects"]["documented"] = sum(1 for p in registry["projects"] if p["maturity"] >= 2)
if problems:
    P["projects"]["problems"] = problems
R["platform"] = P
print(json.dumps(R, indent=1))
