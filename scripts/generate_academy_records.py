#!/usr/bin/env python3
"""Generates the assessment and assignment records from curriculum.json,
so the 12 record files can never drift from the lesson pages (they carry
the same questions/keys the pages score)."""
import json, os

CUR = json.load(open("research_academy/curriculum/curriculum.json"))

# The assessment keys as actually implemented in the lesson pages (validated
# against the pages by tests/test_academy.py — drift here fails CI locally).
ASSESSMENTS = {
    "day-01": {"n": 5, "pass": 4, "items": [
        ("Q1 research vs learning", "b — settled by evidence that could have gone the other way"),
        ("Q2 answerable question", "b — bounded, comparative, measurable"),
        ("Q3 evidence-criterion timing", "b — fixed before data, incl. refutation condition"),
        ("Q4 weakness diagnosis", "b — unoperationalized comparatives"),
        ("Q4 skipped pipeline stage", "b — the evidence criterion")]},
    "day-02": {"n": 5, "pass": 4, "items": [
        ("Q1 dependent variable", "b"), ("Q2 confounder", "a"), ("Q3 why randomize", "b"),
        ("Q4 HARKing", "b"), ("Q5 no-control artifacts", "a")]},
    "day-03": {"n": 5, "pass": 4, "items": [
        ("Q1 first move", "b"), ("Q2 integration", "b"), ("Q3 saturation", "b"),
        ("Q4 when numbers", "a"), ("Q5 mixed failure", "b")]},
    "day-04": {"n": 5, "pass": 4, "items": [
        ("Q1 combination novelty", "b"), ("Q2 empty cell", "b"), ("Q3 reproducible search", "a"),
        ("Q4 topic vs contribution", "b"), ("Q5 one-sentence test", "a")]},
    "day-05": {"n": 5, "pass": 4, "items": [
        ("Q1 row leakage", "b"), ("Q2 split unit", "b"), ("Q3 99%-score meaning", "b"),
        ("Q4 temporal split", "a"), ("Q5 shuffling grouped data", "b")]},
    "day-06": {"n": 5, "pass": 4, "items": [
        ("Q1 public data", "b"), ("Q2 pre-registered primary", "b"), ("Q3 AI disclosure", "a"),
        ("Q4 consent-specific reuse", "b"), ("Q5 pre-commitment mechanism", "b")]},
}

ASSIGNMENTS = {
    "day-01": "Build a research question with a testable verb, comparison, bounded population, and measurable outcome; attach the evidence criterion.",
    "day-02": "Turn the question into a design: independent variable, dependent variable, two controls, the most-feared confounder and its neutralization.",
    "day-03": "Choose the approach (quantitative/qualitative/mixed-with-integration-point) and justify it against the two rivals for your question.",
    "day-04": "State the candidate contribution (one-sentence test) plus the preliminary search record: databases, strings, window, findings, demand argument.",
    "day-05": "Audit your dataset's entity structure and split rule across the four leak types, with the fix for each.",
    "day-06": "Assemble the ethics and data-management checklist: permissions, attribution, verification, disclosure, pre-commitment, local rules.",
}

def ass_md(lid, meta):
    a = ASSESSMENTS[lid]
    lines = [f"# Assessment record — {meta['title']} (Day {meta['day']})", "",
             f"**Lesson page:** `website/pages/{lid.replace('day','day')}.html` (as `{meta['page']}`) · **Format:** {a['n']} single-answer items, criterion-referenced",
             f"**Pass mark:** {a['pass']}/{a['n']} · **Scoring:** local only (device-side, no server)",
             f"**Status:** implemented · **Reviewed:** 2026-12-15 · **Version:** 1.0.0", "",
             "| Item | Correct answer |", "|---|---|"]
    for q, k in a["items"]:
        lines.append(f"| {q} | {k} |")
    lines += ["", "Retakes are unlimited and expected (retrieval practice). The assessment gates nothing "
              "except the learner's own mastery chip; the deliverable is the evidence of capability.",
              "", "*Assessments with open-ended deliverables are never auto-graded beyond these fixed items — "
              "the deliverables are reviewed by transparent criteria (see assignment record).*"]
    return "\n".join(lines) + "\n"

def asg_md(lid, meta):
    d = meta["deliverable"]
    return (f"# Assignment record — {meta['title']} (Day {meta['day']})\n\n"
            f"**Deliverable id:** `{d['id']}` · **Type:** {d['type']}\n"
            f"**Name:** {d['name']}\n"
            f"**Saved via:** the lesson page's deliverable box (localStorage; device-local, exportable as JSON)\n\n"
            f"**Task:**\n\n> {ASSIGNMENTS[lid]}\n\n"
            f"**Cumulative link:** this deliverable feeds the same learner-owned project started on Day 1 — "
            f"question → design → approach → contribution → validity audit → ethics plan.\n\n"
            f"**Assessment criteria (transparent):** the four-check rule (Day 1) / role-assignment correctness (Day 2) / "
            f"approach-scenario match (Day 3) / one-sentence test + reproducible search record (Day 4) / leak-audit completeness (Day 5) / "
            f"checklist line completeness with local-rule citation (Day 6). Where a human reviewer is needed, the lesson says so.\n\n"
            f"*Status: implemented · Reviewed 2026-12-15 · Version 1.0.0*\n")

os.makedirs("research_academy/assessments", exist_ok=True)
os.makedirs("research_academy/assignments", exist_ok=True)
for l in CUR["lessons"]:
    lid = l["id"]
    open(f"research_academy/assessments/assessment-{lid}.md", "w").write(ass_md(lid, l))
    open(f"research_academy/assignments/assignment-{lid}.md", "w").write(asg_md(lid, l))
    print("wrote", lid)
print("12 files")
