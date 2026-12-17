#!/usr/bin/env python3
"""Day 20 — Literature and Questions group close."""
import json

rec = {
  "day": 20, "id": "day-20", "title": "Research proposals: the first full artifact",
  "group": "literature-questions", "group_name": "Literature and Questions", "difficulty": "beginner",
  "duration_minutes": 50,
  "objective": "assemble the proposal: gap, question, hypothesis, design sketch, and the contribution it promises",
  "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
  "prerequisites": ["day-19"], "next_title": "Research designs (Design and Analysis)",
  "sections": [
    {"id": "why", "title": "Why this matters", "body": "The proposal is the first whole artifact a researcher produces — a document that names the gap (with its three legs), the question (with its anatomy), the hypothesis (with its three clauses), a design sketch, and the contribution the study promises if the hypothesis holds. It is the document your future self inherits, your reviewers interrogate, and your pre-registration (Day 5 discipline) grows from. This group's deliverable converges here."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 16–19 artifacts: the tested gap, the anatomy, the hypothesis, the review skeleton."},
    {"id": "intuition", "title": "The intuition first", "body": ["Five sections, each one day's discipline compressed:", {"ul": ["Gap (Day 16): the three legs, in three sentences.", "Question (Day 17): the one-sentence anatomy question.", "Hypothesis (Day 18): the three clauses.", "Design sketch (Day 2/3): design family, sample, measures, analysis — the shape without the operational detail (the next group's job).", "Contribution (Day 4): who changes what they do if the answer arrives, and what it opens next."]} , "A proposal is judged by whether its five sections lock: gap implies question implies hypothesis implies sketch implies contribution. Any seam where one section does not follow from the last is a flaw to fix now — at proposal time, not after data."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination proposal, five sections at one sentence each: gap — no study measures downstream conclusions (legs: panel methodologists act; paired design feasible; Day-11 trail open). Question — the Day-17 sentence. Hypothesis — the Day-18 clauses. Sketch — paired panel study, matched human/AI responses, item-mean comparison with pre-set analysis. Contribution — screening guidelines gain a decision rule, and detection research gains an outcome-level benchmark. Five sentences, five locked seams. A reviewer can hold the whole project in mind — which is the proposal's actual job."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Proposals are grant paperwork. A proposal is a design review performed on paper, when changes are free; the grant form is just one audience.", "More detail = stronger. The five-section lock is the strength; operational detail belongs to the protocol (next group).", "The contribution section is where you inflate. It is a contract like any other: named who, named change, defensible scope — inflation there is exactly the Day-6 integrity failure pattern."]},
    {"id": "practice", "title": "Hands-on · assemble the proposal", "body": "Write your five sections (one to three sentences each), then test the lock: for each seam, write the sentence that shows the next section follows. Fix any seam that fails. The locked proposal is the deliverable — it is the first portfolio-grade artifact (the portfolio system will collect it in the Research Practice group)."}
  ],
  "assessment": {"criterion": "proposal structure and lock logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "b", "d"],
    "questions": [
      {"q": "The proposal's five sections are…", "opts": ["title, abstract, intro, methods, refs", "gap, question, hypothesis, design sketch, contribution", "aims, budget, timeline, team, refs", "settled, contested, open, analysis, venue"]},
      {"q": "The 'lock' means…", "opts": ["the file is read-only", "each section follows from the previous one", "a funding commitment", "the data are encrypted"]},
      {"q": "Operational protocol detail belongs…", "opts": ["in the proposal", "in the next group's protocol document", "in the abstract", "nowhere — it is never written"]},
      {"q": "The contribution section is honestly written as…", "opts": ["maximal impact claims", "named who, named change, defensible scope", "a restatement of the gap", "the funding justification"]}
    ]
  },
  "deliverable": {"title": "the locked five-section proposal",
    "desc": "Gap/question/hypothesis/sketch/contribution, each 1-3 sentences, with the seam-sentences tested.",
    "prompt": "proposal", "feeds": "The Design and Analysis group (Day 21) opens with the design the sketch implies."},
  "skills": [
    {"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "the proposal is its primary artifact — design review on paper"},
    {"path": "skills/01_ideation/SKILL.md", "name": "Ideation Engine", "use": "contribution scoring before submission anywhere"}
  ],
  "refs": [
    {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "the gate a proposal's design axes must clear", "type": "ARES evaluator"},
    {"path": "research_paper_writing/00_GETTING_STARTED/README.md", "name": "Getting-started shelf", "role": "the 12-step program's proposal-adjacent steps", "type": "Library shelf"}
  ]
}

json.dump(rec, open("research_academy/curriculum/lessons/day-20.json", "w"), indent=2, ensure_ascii=False)
print("wrote day-20.json")
