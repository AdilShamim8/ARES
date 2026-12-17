#!/usr/bin/env python3
"""Verified asset counts derived from the repository tree itself.
Single source of truth for audit documents; rerun any time the tree changes."""
import os, json, subprocess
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
print(json.dumps(R, indent=1))
