#!/usr/bin/env python3
"""G-009 — the skill integration registry: extends research_academy/
skills_registry.json's journey with cross-links (mission §6): lessons
(Academy days), project stages (which catalog projects exercise the skill),
laboratory experiments, and assessment surfaces. Validation: every
lesson-day, project-id and lab-id referenced must exist. Writes the
extended registry + a validation gate used by tests/test_expansion.py."""
import json, os, sys

reg = json.load(open("research_academy/skills_registry.json"))
cur = json.load(open("research_academy/curriculum/curriculum.json"))
cat = json.load(open("research_academy/projects/catalog.json"))
labs = json.load(open("research_academy/labs/labs.json"))

day_ids = {l["id"] for l in cur["lessons"]}
project_ids = {p["id"] for p in cat["first_20"]}
lab_ids = {l["id"] for l in labs["labs"]}

# the cross-links (skill id -> days, projects, labs) — grounded in the
# actual curriculum's related_skills fields plus the project catalog's relies
CROSS = {
    "ideation": {
        "academy_days": ["day-01", "day-16", "day-17"],
        "projects": ["P-001"],
        "labs": [],
        "assessment": "the novelty certificate's gate (70) is the skill's own evaluator; Academy D16-17 carry the question-score instrument",
    },
    "literature": {
        "academy_days": ["day-11", "day-12", "day-13", "day-14"],
        "projects": ["P-003"],
        "labs": [],
        "assessment": "P-003's three-round search trail + the reading matrix; the citation-verification discipline in 09_SOURCE_VERIFICATION",
    },
    "methodology": {
        "academy_days": ["day-18", "day-19", "day-21", "day-22", "day-23", "day-24"],
        "projects": ["P-002", "P-007", "P-008", "P-013", "P-014", "P-015"],
        "labs": ["lab-02", "lab-03", "lab-04"],
        "assessment": "the pre-registered three-clause hypothesis (D18) and the design audits P-007/008 measure",
    },
    "data": {
        "academy_days": ["day-20", "day-22", "day-27"],
        "projects": ["P-004", "P-005", "P-009", "P-010", "P-025"],
        "labs": ["lab-01", "lab-06"],
        "assessment": "the dataset quality audit (P-004) and the missingness table (P-010); Lab 06's leakage experiment",
    },
    "writing": {
        "academy_days": ["day-25", "day-26", "day-28", "day-29", "day-30"],
        "projects": ["P-020"],
        "labs": [],
        "assessment": "the IMRAD lock (D25) executed in P-020's manuscript skeleton",
    },
    "quality": {
        "academy_days": ["day-39", "day-40", "day-41", "day-42", "day-43"],
        "projects": ["P-021", "P-022", "P-023", "P-026"],
        "labs": ["lab-05"],
        "assessment": "the evaluation batch (P-021..P-026) IS the quality fortress in executable form; Lab 05's dual dials",
    },
    "journal": {
        "academy_days": ["day-32", "day-33"],
        "projects": ["P-020"],
        "labs": [],
        "assessment": "venue-fit executed against the P-020 skeleton's target journal",
    },
    "ethics": {
        "academy_days": ["day-06", "day-47"],
        "projects": ["P-016", "P-017"],
        "labs": [],
        "assessment": "the privacy audit (P-016) and the FDA RWE assessment (P-017); FDA lessons 51-75 as the regulatory spine",
    },
    "citation": {
        "academy_days": ["day-11", "day-34", "day-35"],
        "projects": ["P-003"],
        "labs": [],
        "assessment": "the citation-verification tests (09_SOURCE_VERIFICATION); every project's references row",
    },
    "impact": {
        "academy_days": ["day-36", "day-37"],
        "projects": [],
        "labs": [],
        "assessment": "the honest-impact paragraph (D36-37) — no synthetic metric claimed",
    },
    "interview": {
        "academy_days": ["day-46"],
        "projects": ["P-019"],
        "labs": ["lab-05"],
        "assessment": "P-019's adjudicator agreement (kappa) — the interview-adjacent reliability machinery",
    },
}

# verify against ground truth
errors = []
for j in reg["journey"]:
    x = CROSS.get(j["id"])
    if not x:
        errors.append(f"skill {j['id']} missing cross-links")
        continue
    for d in x["academy_days"]:
        if d not in day_ids:
            errors.append(f"skill {j['id']} references missing day {d}")
    for p in x["projects"]:
        if p not in project_ids:
            errors.append(f"skill {j['id']} references missing project {p}")
    for l in x["labs"]:
        if l not in lab_ids:
            errors.append(f"skill {j['id']} references missing lab {l}")
    j["integration"] = x

if errors:
    print("INTEGRATION ERRORS:")
    for e in errors: print(" -", e)
    sys.exit(1)

reg["integration_review_date"] = "2026-12-20"
json.dump(reg, open("research_academy/skills_registry.json", "w"), indent=2, ensure_ascii=False)
n = sum(1 for j in reg["journey"] if j.get("integration"))
print(f"integration registry: {n}/11 skills cross-linked (days+projects+labs+assessment), all references validated against the curriculum, catalog, and labs JSON")
