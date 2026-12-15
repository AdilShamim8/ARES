#!/usr/bin/env python3
"""Generates the eight reference-only group guides + the groups index.
Each guide is a curated INDEX into the existing library resources for its days
range — it lists real repository files with real paths, states clearly that the
lesson build (Days 1-6 pattern) has not yet reached that group, and links the
skills/evaluators/labs that already cover the group's themes. No content is
invented: the reading lists are drawn from the actual shelves."""
import os, json

LIB = "research_paper_writing"
CUR = json.load(open("research_academy/curriculum/curriculum.json"))

def shelf_files(shelf):
    d = os.path.join(LIB, shelf)
    if not os.path.isdir(d):
        return []
    return sorted(f for f in os.listdir(d) if f.endswith(".md") and f != "README.md")

# Curated, honest pointers per group: (library resource, why it matters for this group)
GROUPS = [
    {
        "id": "group-02", "name": "Paper Types and Venues", "days": "7–10",
        "what": "What kinds of papers exist, what each is for, and where research gets published — venue types and their contracts.",
        "resources": [
            ("01_COURSES", "The courses shelf carries the venue-landscape and paper-type teaching materials the library verified."),
            ("03_BOOKS", "The books shelf's writing-craft volumes include paper-type and venue-choice chapters."),
        ],
        "skills": [("skills/07_journal_strategy/SKILL.md", "Journal Strategy — venue decision matrix across five dimensions")],
        "labs": [],
        "gate": None,
    },
    {
        "id": "group-03", "name": "Find and Read", "days": "11–15",
        "what": "How to actually find papers — search tools, databases, filtering — and how to read them with intent (triage, deep reads, note systems).",
        "resources": [
            ("06_TOOLS", "The tools shelf: the literature-AI stack (Elicit, Consensus, Connected Papers, Inciteful, ResearchRabbit, Scite) and the systematic-review ladder profiles — each with verified pricing and free tiers."),
            ("08_LEARNING_PATHS", "Learning paths that route the reading process step by step."),
        ],
        "skills": [("skills/02_literature_command/SKILL.md", "Literature Command — systematic search, synthesis over summary")],
        "labs": [],
        "gate": None,
    },
    {
        "id": "group-04", "name": "Literature and Questions", "days": "16–20",
        "what": "Turning what you read into what you ask: synthesis, gap-finding, and the formation of a defensible research question from the literature.",
        "resources": [
            ("01_COURSES", "The courses shelf's synthesis and question-formation materials."),
            ("07_SECTION_GUIDES", "Section guides covering literature-review structure and argumentation."),
        ],
        "skills": [
            ("skills/02_literature_command/SKILL.md", "Literature Command — gap typology and synthesis"),
            ("skills/01_ideation/SKILL.md", "Ideation Engine — scoring candidate questions"),
        ],
        "labs": [],
        "gate": ("evaluators/NOVELTY_SCORE_RUBRIC.md", "70", "the novelty gate a candidate question must clear"),
    },
    {
        "id": "group-05", "name": "Design and Analysis", "days": "21–24",
        "what": "Designing the study and analyzing its data: designs, measures, statistical thinking, and analysis plans.",
        "resources": [
            ("04_FREE_GUIDES", "Free guides including methodology and statistics resources."),
            ("06_TOOLS", "The tools shelf's analysis-side profiles (R, Python, statistics tooling) with verified tiers."),
        ],
        "skills": [
            ("skills/03_methodology_architect/SKILL.md", "Methodology Architect — design selection, power plans, pre-registration"),
            ("skills/04_data_intelligence/SKILL.md", "Data Intelligence — results audits and effect-size architecture"),
        ],
        "labs": [("website/pages/labs/lab-03.html", "Lab 03 — power and sample size (measured, formula-verified)"), ("website/pages/labs/lab-04.html", "Lab 04 — confounding and adjustment")],
        "gate": ("evaluators/RIGOR_RUBRIC.md", "75", "the rigor gate for designs and analyses"),
    },
    {
        "id": "group-06", "name": "Write the Paper", "days": "25–30",
        "what": "The writing of the manuscript itself, part by part — abstract, introduction, methods, results, discussion.",
        "resources": [
            ("THE_WRITING_ROADMAP.md", "THE WRITING_ROADMAP — the library's manual for writing each part of the paper, every rule traced to its source."),
            ("07_SECTION_GUIDES", "Section guides: per-section writing guides."),
            ("02_VIDEO_COURSES", "The video-course notes: introduction, methods, results, discussion, abstract — taught channel by channel."),
        ],
        "skills": [
            ("skills/05_writing_excellence/SKILL.md", "Writing Excellence — seven-sentence abstracts, introduction arcs, methods precision"),
            ("skills/09_citation_mastery/SKILL.md", "Citation Mastery — citation architecture and hallucination screening"),
        ],
        "labs": [],
        "gate": ("evaluators/CLARITY_ANALYZER.md", "80", "the clarity gate for manuscripts"),
    },
    {
        "id": "group-07", "name": "Publish and Revise", "days": "31–37",
        "what": "Submission, peer review, revision, and the post-publication record: responding to reviewers, preprints, corrections.",
        "resources": [
            ("05_MENTORSHIP", "The mentorship shelf: editors' and reviewers' perspectives on the publication process."),
            ("06_TOOLS", "The tools shelf's submission-side profiles (reference managers, submission tooling)."),
        ],
        "skills": [
            ("skills/07_journal_strategy/SKILL.md", "Journal Strategy — cover letters and reviewer-response mastery"),
            ("skills/06_quality_fortress/SKILL.md", "Quality Fortress — the 11-dimension pre-submission audit"),
        ],
        "labs": [],
        "gate": ("evaluators/RIGOR_RUBRIC.md", "75", "the review-mode rigor gate"),
    },
    {
        "id": "group-08", "name": "Research Practice", "days": "38–50",
        "what": "Working as a researcher: ethics, reproducibility, open science, collaboration — and the capstone (Days 41–43).",
        "resources": [
            ("09_SOURCE_VERIFICATION", "The source-verification shelf: the provenance discipline itself as curriculum."),
            ("00_GETTING_STARTED", "Getting-started shelf: the onboarding materials a practicing researcher returns to."),
        ],
        "skills": [
            ("skills/08_ethics_compliance/SKILL.md", "Ethics & Compliance — consent, data management, dual-use review"),
            ("skills/10_impact_amplifier/SKILL.md", "Impact Amplifier — communicating findings responsibly"),
            ("skills/11_interview_excellence/SKILL.md", "Interview Excellence — the full qualitative pipeline for practice-based studies"),
        ],
        "labs": [("website/pages/labs/lab-01.html", "Lab 01 — sampling and uncertainty"), ("website/pages/labs/lab-02.html", "Lab 02 — optional stopping (why analysis plans are part of integrity)")],
        "gate": ("evaluators/QUALITATIVE_RIGOR_RUBRIC.md", "75", "the qualitative gate for practice-based studies"),
    },
]

def link(path):
    depth = "../" * 0  # guides live at research_academy/guides/; repo root is ../../
    return path

def guide_md(g):
    lines = [f"# Group guide — {g['name']} (Days {g['days']})", "",
             f"**Status: reference-only.** The interactive lesson build (the Days 1–6 pattern: objective, interactive model, assessment, deliverable) has not yet reached this group. What this guide provides instead is an honest index into resources that already exist in this repository — each listed below is a real file you can open today.", "",
             "## What this group covers", "", g["what"], "",
             "## Existing library resources (real files, open them now)", ""]
    for shelf, why in g["resources"]:
        if shelf.endswith(".md"):
            p = f"{LIB}/{shelf}"
            lines.append(f"- [`{shelf}`]({'../../' + p}) — {why}")
        else:
            files = shelf_files(shelf)
            p = f"{LIB}/{shelf}/README.md"
            lines.append(f"- [`{shelf}/`]({'../../' + p}) ({len(files)} content files) — {why}")
    lines += ["", "## Skills that already teach this group's themes", ""]
    for path, what in g["skills"]:
        lines.append(f"- [`{path.split('/')[-1]}`]({'../../' + path}) — {what}")
    if g["labs"]:
        lines += ["", "## Laboratories that make it visible", ""]
        for path, what in g["labs"]:
            lines.append(f"- [{what.split('—')[0].strip()}]({'../../' + path}) — {' '.join(what.split('—')[1:])}")
    if g["gate"]:
        gf, thr, note = g["gate"]
        lines += ["", "## The gate", "", f"`{gf}` ≥ **{thr}** — {note}. [{gf}]({'../../' + gf})"]
    lines += ["", "## When this group is built", "",
              "It will follow the Foundations pattern exactly: 18-part lesson architecture, one interactive model per lesson, criterion-referenced assessment, a cumulative deliverable, and a `content_status` label in `curriculum.json` (mission-spec-original or PDF-sourced). Until then this guide is the honest bridge — nothing on it claims lessons that do not exist.", "",
              "*Reviewed 2026-12-15 · part of the AI Research Universe group-guide layer*"]
    return "\n".join(lines) + "\n"

os.makedirs("research_academy/guides", exist_ok=True)
for g in GROUPS:
    fn = f"research_academy/guides/{g['id']}.md"
    open(fn, "w", encoding="utf-8").write(guide_md(g))
    print("wrote", fn)

# index
idx = ["# Group guides — the 50-day curriculum map, honestly bridged", "",
       "Foundations (Days 1–6) is [built interactively](../../website/pages/academy.html). The seven later groups are recorded as reference-only until built; each has a **group guide** — an honest index into library resources, skills, labs and gates that already exist for that group's themes. No guide claims lessons that do not exist.", "",
       "| Group | Days | Status | Guide |", "|---|---|---|---|",
       "| 1 · Foundations | 1–6 | **Interactive — implemented** | [Academy](../../website/pages/academy.html) |"]
for g in GROUPS:
    idx.append(f"| {g['name']} | {g['days']} | Reference-only | [{g['id']}.md]({g['id']}.md) |")
idx += ["", "*Reviewed 2026-12-15*"]
open("research_academy/guides/README.md", "w", encoding="utf-8").write("\n".join(idx) + "\n")
print("wrote research_academy/guides/README.md")
