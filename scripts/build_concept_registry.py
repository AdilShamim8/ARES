#!/usr/bin/env python3
"""Concept registry + the source-to-concept-to-lesson-to-project traceability
matrix (mission §5). Concepts from the 80/20 list (mission §6) mapped to their
book sources (topic areas only — statuses honest) and repository targets."""
import json

# 80/20 concept backbone: concept -> (book sources by ID, target lesson/module, target project)
CONCEPTS = [
    ("scientific-reasoning", ["B06"], "Academy D1-D2", ["P-001"]),
    ("research-questions", ["B06"], "Academy D1, D16-D17", ["P-001"]),
    ("literature-evaluation", ["B06"], "Academy D11-D15", ["P-003"]),
    ("experimental-design", ["B08"], "Academy D21-D24", ["P-002"]),
    ("probability-and-statistics", ["B08", "B05"], "M4 modules; Lab 01-03", ["P-005", "P-006"]),
    ("bias-and-confounding", ["B01", "B03"], "Lab 04; M4 confounding module; FDA-73", ["P-012"]),
    ("causal-reasoning", ["B03", "B01"], "M4 causal modules; P-013/014/015", ["P-013", "P-014", "P-015"]),
    ("data-quality", ["B01", "B02"], "FDA-72; P-004", ["P-004"]),
    ("research-ethics", ["B04"], "Academy D6; FDA-75; D47", ["P-016"]),
    ("privacy", ["B04"], "FDA-51/52/74; privacy module", ["P-016"]),
    ("reproducibility", ["B06"], "Academy D37; P-020", ["P-020"]),
    ("scientific-communication", ["B06"], "Academy D25-D30", ["P-020"]),
    ("ai-evaluation", ["B11"], "Lab 05; D41-D46; P-019", ["P-019"]),
    ("regulatory-science", ["B01"], "FDA library (all 100)", ["P-017"]),
    ("real-world-evidence", ["B01"], "FDA-37-D50; M4 RWE module", ["P-008", "P-009"]),
    ("survival-analysis", ["B02", "B01"], "M4 survival module; P-011", ["P-011"]),
    ("observational-design", ["B01"], "M4 epidemiology module", ["P-008"]),
    ("missing-data", ["B02"], "M4 missing-data module; P-010", ["P-010"]),
    ("de-identification", ["B04"], "FDA-51/52; privacy module", ["P-016"]),
    ("propensity-scores", ["B03", "B01"], "M4 causal module; P-014", ["P-014"]),
    ("transformer-architecture", ["B09"], "P-018 (original small implementation)", ["P-018"]),
    ("agent-capabilities", ["B10"], "skills library framing; P-019", ["P-019"]),
    ("differential-privacy", ["B04"], "privacy module", ["P-016"]),
    ("tokenization-attention", ["B09"], "P-018", ["P-018"]),
]

records = [{"id": c[0], "name": c[0].replace("-", " ").title(), "book_sources": c[1],
            "repository_target": c[2], "project_ids": c[3],
            "source_note": "Book sources are topic-area mappings (books at metadata/ToC access level — no full-text review claimed)",
            "review_date": "2026-12-17"} for c in CONCEPTS]
json.dump({"registry_version": "1.0.0", "review_date": "2026-12-17", "concepts": records},
          open("research_library/concepts/registry.json", "w"), indent=2, ensure_ascii=False)

# Traceability matrix: source -> concepts -> lessons -> projects
books = json.load(open("research_library/sources/books/registry.json"))["books"]
matrix = []
for b in books:
    concepts = [r["id"] for r in records if b["id"] in r["book_sources"]]
    lessons = sorted(set(sum([r["repository_target"].split("; ") for r in records if b["id"] in r["book_sources"]], [])))
    projects = sorted(set(p for r in records if b["id"] in r["book_sources"] for p in r["project_ids"]))
    matrix.append({"source_id": b["id"], "title": b["title"][:70], "access_status": b["access_status"],
                   "concepts": concepts, "lesson_targets": lessons[:6], "project_ids": projects})
json.dump({"matrix_version": "1.0.0", "review_date": "2026-12-17", "matrix": matrix},
          open("research_library/references/traceability_matrix.json", "w"), indent=2, ensure_ascii=False)
print("concepts:", len(records), "| traceability rows:", len(matrix))
for m in matrix[:4]:
    print(" ", m["source_id"], "->", len(m["concepts"]), "concepts,", len(m["project_ids"]), "projects")
