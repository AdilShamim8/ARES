#!/usr/bin/env python3
"""Days 27-28 — Write the Paper group (continued)."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "write-paper",
            "group_name": "Write the Paper", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(27, "Methods that a stranger could redo", "write methods whose procedures, measures, and analyses another researcher could execute",
  "Results: numbers with uncertainty", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The Methods section is the reproducibility contract: design (Day 21), sampling (Day 22), instruments (Day 23), power (Day 24), and the pre-set analysis (Day 18) — written so a stranger could rerun the study, not merely admire it. Every ambiguous sentence in Methods is a future replication failure, a retracted claim, or a reviewer's doubt. This day is where the paper earns the word 'method'."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 21–24 artifacts (the Methods' content already exists — this day is its writing)."},
    {"id": "intuition", "title": "The intuition first", "body": ["Five blocks, in execution order — the paper follows the study's own chronology:", {"ul": ["Design: the three axes with their justifications (the Day-21 table, in prose).", "Sample: frame, recruitment, rung, exclusions — including who declined and who was dropped, with reasons (the Day-22 audit, honest).", "Measures: each instrument with its validity evidence (the Day-23 dossier); labels with agreement quantified.", "Power: the four ingredients and the computed n (the Day-24 plan) — written as pre-commitment, not post-hoc.", "Analysis: the pre-registered test, alpha, and handling of exclusions/missingness — stated before Results exists."]} , "Write each block so that a reader could perform it: procedural verbs, quantities, named instruments — never 'standard procedures were followed' (which is the sentence that means nothing)."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination Methods, first sentences of each block: 'We used a paired design: each instrument's items were answered by both response origins…' / 'Participants were recruited from two commercial panels…; we report exclusions with reasons in a flow table' / 'Origin labels were adjudicated by two annotators (kappa = [value reported])…' / 'The study was powered at 0.8 to detect 0.1-scale-unit differences…' / 'Item means were compared with paired tests at alpha = 0.05, analysis pre-registered at [OSF-like link]…'. Each sentence executable by a stranger — that executable-ness is the only criterion that matters."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Methods are the boring part readers skip. Replicators, reviewers, and meta-analysts read Methods first — and the 'boring' is where validity lives.", "Detail belongs in the supplement. The contract's load-bearing facts stay in the main text; supplements extend, they do not replace.", "Passive voice is required. Passive hides agency — who did what is exactly the procedural information a replicator needs; write active."]},
    {"id": "practice", "title": "Hands-on · the stranger test", "body": "Write your five Methods blocks in execution order. Then perform the stranger test: for each block, would a competent stranger with your resources need to ask you anything to redo it? Every question they would ask is a sentence you owe. The tested Methods draft is the deliverable."}
  ],
  {"criterion": "methods-contract logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "The Methods section's criterion is…", "opts": ["brevity", "a stranger could redo the study", "covering every citation", "the reviewer's template"]},
     {"q": "'Standard procedures were followed' fails because…", "opts": ["it is too short", "it carries no procedural information — it means nothing", "it is active voice", "it lacks a citation"]},
     {"q": "Reporting exclusions with reasons is part of…", "opts": ["the discussion", "the honest sample block", "the supplement only", "the abstract"]},
     {"q": "The analysis block is written…", "opts": ["after seeing results", "before Results exists — pre-commitment", "in the discussion", "by the statistician later"]}
   ]},
  {"title": "Methods draft passing the stranger test", "desc": "Five blocks in execution order; each survives 'could a stranger redo it from this alone?'",
   "prompt": "methods draft", "feeds": "Day 28 reports the numbers."},
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "methods precision discipline"},
   {"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "the design/power content the methods reports"}],
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "role": "methods precision", "type": "ARES skill"},
   {"path": "research_paper_writing/07_SECTION_GUIDES/README.md", "name": "Section guides", "role": "methods-section guides", "type": "Library shelf"}]),

L(28, "Results: numbers with uncertainty", "report what was found with uncertainty attached, and nothing else",
  "The discussion's contract", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The Results section is the paper's ledger: effects with their uncertainty, stated plainly. One number without its interval is a claim wearing a costume; one interpretation inside Results is smuggling (Day 25's rule). This day is the reporting half of Day 5's discipline: the analysis was pre-set, the uncertainty was planned, and the ledger just records — no narrative rescue missions, no favorable subsets."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 27's Methods (the ledger records what the methods prescribed)."},
    {"id": "intuition", "title": "The intuition first", "body": ["Ledger rules:", {"ul": ["Every effect carries its uncertainty — estimate + interval, or estimate + test + p, as pre-planned; never a naked number.", "The sequence mirrors the pre-registered analysis, in order — deviations appear as named, flagged deviations, not silent ones.", "Figures and tables carry the load; text points ('Table 1; Figure 2') and states the direction, it does not narrate interpretations.", "Negative and null results are reported with the same care as positives — the ledger does not have moods."]} , "The Data Intelligence skill's results audit exists for this section; the effect-size architecture (Day 23's cousins) is what gets reported."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination ledger's core row, as it would appear: 'Item means differed by 0.14 scale units (95% CI [0.09, 0.19]; paired t = 4.6, p < .001, d = 0.31) — pre-registered analysis, all items, no exclusions beyond the flow table.' The companion sentence that must NOT appear in Results: '…suggesting alarming contamination of survey conclusions' — that is the Discussion's sentence, wearing Results clothes (the smuggling pattern)."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Significant = reportable, non-significant = omit. Selective reporting is the file-drawer problem manufacturing itself in your own Results — the ledger reports the pre-planned set, all of it.", "p-values need no intervals. The interval is what carries magnitude and precision; p alone says 'surprised, given the null' — Day 15's certainty-language discipline applies to your own writing.", "Beautiful figures rescue weak ledgers. The 30-second figure test (Day 4 / Data Intelligence) — a figure is load-bearing or it is decoration; decoration belongs nowhere."]},
    {"id": "practice", "title": "Hands-on · the ledger pass", "body": "Write your Results as ledger rows: each pre-planned analysis, its estimate with interval and test, deviations flagged, text that points and states direction only. Then the smuggling sweep: strike every interpretive word (suggests/alarming/important) — those belong to Discussion. The swept ledger is the deliverable."}
  ],
  {"criterion": "ledger discipline, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "A naked number (no interval) in Results is…", "opts": ["fine if significant", "a claim wearing a costume", "required by some venues", "a space-saving choice"]},
     {"q": "'Suggesting alarming conclusions' inside Results is…", "opts": ["good writing", "interpretation smuggling — Discussion's sentence in Results clothes", "a hedge", "required"]},
     {"q": "Null results in the pre-planned set are…", "opts": ["omitted for space", "reported with the same care — the ledger has no moods", "moved to supplement silently", "re-analyzed until significant"]},
     {"q": "Results text's job is to…", "opts": ["narrate the story", "point at tables/figures and state direction", "interpret meaning", "repeat the abstract"]}
   ]},
  {"title": "the swept ledger", "desc": "Results rows with uncertainty, flagged deviations, and every interpretive word struck.",
   "prompt": "results ledger", "feeds": "Day 29 writes the Discussion's contract."},
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "results audit and effect-size architecture — this section's production form"},
   {"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "the reporting discipline"}],
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "role": "results audits", "type": "ARES skill"},
   {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "analysis-validity axes", "type": "ARES evaluator"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
