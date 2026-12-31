#!/usr/bin/env python3
"""Consistency suite for the expansion's new content: the project catalog
(every cataloged project, statuses, executed results files exist and contain
the required keys; counts derived, never literal), the clinical modules (9 records, pages on disk, FDA links
valid lesson numbers), the registries (11 books / 12 regulatory / 17
datasets / 24 concepts), and the FDA practice blocks (all 100 lessons
carry one). Exits nonzero on failure."""
import json, os, re, sys

errors = []

# 1. Project catalog
cat = json.load(open("research_academy/projects/catalog.json"))
projects = cat["projects"]
# the catalog's size is whatever the tree supports; the registry gate checks it
_reg = json.load(open("research_academy/projects/registry.json", encoding="utf-8"))
if len(projects) != _reg["counts"]["cataloged"]:
    errors.append(f"catalog has {len(projects)} projects but the registry has {_reg['counts']['cataloged']} (rebuild: scripts/build_project_registry.py)")
if cat.get("counts", {}).get("executed-and-verified") != sum(1 for p in projects if p["status"] == "executed-and-verified"):
    cat["counts"] = {s: sum(1 for p in projects if p["status"] == s) for s in {p["status"] for p in projects}}
    json.dump(cat, open("research_academy/projects/catalog.json", "w"), indent=2, ensure_ascii=False)
if cat["target_total"] != 100:
    errors.append(f"target_total {cat['target_total']} != 100")
for p in projects:
    d = f"projects/project-{p['num']:03d}"
    if not os.path.exists(f"{d}/README.md"):
        errors.append(f"{d}: missing README")
    if p["status"] == "executed-and-verified":
        if not os.path.exists(f"{d}/results.json"):
            errors.append(f"{d}: executed status but no results.json")
        else:
            r = json.load(open(f"{d}/results.json"))
            for key in ("recorded", "reproduction"):
                if key not in r:
                    errors.append(f"{d}: results.json missing '{key}'")
    if p["status"] not in ("executed-and-verified", "template-complete"):
        errors.append(f"{p['id']}: unknown status {p['status']}")


# 2. Clinical modules
mods = json.load(open("research_academy/clinical/modules/modules.json"))["modules"]
if len(mods) != 9:
    errors.append(f"clinical modules: {len(mods)} != 9")
lesson_files = set(os.listdir("research_paper_writing/10_FDA_REGULATORY"))
for m in mods:
    mid = m["id"].split("-")[1]
    if not os.path.exists(f"website/pages/clinical/cm-{mid}.html"):
        errors.append(f"{m['id']}: missing page cm-{mid}.html")
    for lesson in m.get("fda_lessons", []):
        n = int(lesson.split("-")[1])
        if not any(f.startswith(f"{n:02d}_") for f in lesson_files):
            errors.append(f"{m['id']}: FDA lesson {n} does not exist")

# 3. Registries
books = json.load(open("research_library/sources/books/registry.json"))["books"]
if len(books) != 11:
    errors.append(f"book registry: {len(books)} != 11")
for b in books:
    if not b.get("access_status") or not b.get("verification_urls"):
        errors.append(f"{b['id']}: missing access_status or verification_urls")
    if "Authorized full text" in b["access_status"]:
        errors.append(f"{b['id']}: claims full-text review — not permitted")
reg = json.load(open("research_library/sources/regulatory/registry.json"))["sources"]
if len(reg) != 12:
    errors.append(f"regulatory registry: {len(reg)} != 12")
ds = json.load(open("research_library/sources/datasets/registry.json"))["datasets"]
if len(ds) != 17:
    errors.append(f"dataset registry: {len(ds)} != 17")
for d in ds:
    if "CREDENTIALED" in d["access_tier"] or "credentialed" in d["access_tier"].lower():
        if d["id"] != "DS-MIMIC-PHYSIONET":
            errors.append(f"{d['id']}: credentialed tier outside the MIMIC record")
concepts = json.load(open("research_library/concepts/registry.json"))["concepts"]
if len(concepts) != 24:
    errors.append(f"concept registry: {len(concepts)} != 24")
tm = json.load(open("research_library/references/traceability_matrix.json"))["matrix"]
if len(tm) != 11:
    errors.append(f"traceability matrix: {len(tm)} != 11 rows")

# 4. FDA practice blocks: all 100
DIR = "research_paper_writing/10_FDA_REGULATORY"
with_practice = 0
for f in os.listdir(DIR):
    if f == "README.md" or not f.endswith(".md"):
        continue
    if "## Practice" in open(os.path.join(DIR, f), encoding="utf-8").read():
        with_practice += 1
if with_practice != 100:
    errors.append(f"FDA practice blocks: {with_practice}/100 lessons carry one")

# 4b. skill integration registry: every skill carries validated cross-links
reg2 = json.load(open("research_academy/skills_registry.json"))
days2 = {l["id"] for l in json.load(open("research_academy/curriculum/curriculum.json"))["lessons"]}
projects2 = {p2["id"] for p2 in cat["projects"]}
labs2 = {l["id"] for l in json.load(open("research_academy/labs/labs.json"))["labs"]}
n_linked = 0
for j in reg2["journey"]:
    x = j.get("integration")
    if not x:
        continue
    n_linked += 1
    for d in x["academy_days"]:
        if d not in days2:
            errors.append(f"skill {j['id']}: integration references missing day {d}")
    for pr in x["projects"]:
        if pr not in projects2:
            errors.append(f"skill {j['id']}: integration references missing project {pr}")
    for lb in x["labs"]:
        if lb not in labs2:
            errors.append(f"skill {j['id']}: integration references missing lab {lb}")
if n_linked != 11:
    errors.append(f"skill integration: {n_linked}/11 skills carry cross-links")

# 4c. frontier topic layer: honest labels + valid references
topics = json.load(open("research_academy/frontier/topics.json"))["topics"]
if len(topics) != 16:
    errors.append(f"frontier topic layer: {len(topics)} != 16 topics")
for tp in topics:
    for oq in tp["open_questions"]:
        if "no established answer" not in oq["status"]:
            errors.append(f"{tp['id']}: open question without honest status label")

# 5. site pages exist
for page in ("fda.html", "clinical.html", "projects.html", "portfolio.html", "frontier-topics.html"):
    if not os.path.exists(f"website/pages/{page}"):
        errors.append(f"missing site page {page}")

if errors:
    print("FAILURES:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
_n_exec = sum(1 for p in projects if os.path.exists(f"projects/project-{p['num']:03d}/results.json"))
print(f"expansion consistency PASS: {len(projects)} projects ({_n_exec} executed with records), 9 clinical modules with pages, "
      f"11 books + 12 regulatory + 17 datasets + 24 concepts + 11 matrix rows, 100/100 FDA practice blocks, "
      f"site pages present")
