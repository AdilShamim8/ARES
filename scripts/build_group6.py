#!/usr/bin/env python3
"""Lesson records for Group 6 — Write the Paper (Days 25-30)."""
import json

GN = "Write the Paper"

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "write-paper",
            "group_name": GN, "difficulty": "beginner", "duration_minutes": mins, "objective": objective,
            "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
            "prerequisites": [f"day-{day-1:02d}"], "next_title": nxt, "sections": sections,
            "assessment": assessment, "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(25, "Paper anatomy and the IMRAD logic", "read the paper shape as an argument machine before writing your own",
  "The introduction's arc", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Every paper is the same argument wearing the same clothes: Introduction establishes the tension, Methods says what you did, Results says what you found, Discussion says what it means, and the abstract is the whole thing at one-30th the size. You have read in this shape since Day 12; this day is writing in it. The shape is not a formality — it is the argument's load-bearing structure, and every section has exactly one job."},
    {"id": "prereq", "title": "Prerequisites", "body": "The proposal (Day 20) — a paper is the proposal after data. This group opens the writing half of the course."},
    {"id": "intuition", "title": "The intuition first", "body": ["One job per section:", {"ul": ["Abstract: the claim + the evidence in one sentence each — written last, read first.", "Introduction: why this question and why now — ending at your hypothesis (Day 19's three moves).", "Methods: what you did, in enough detail that a stranger could redo it — the reproducibility contract (Day 5).", "Results: what was found, numbers with uncertainty, no interpretation — the Day 18 analysis clause's execution.", "Discussion: what it means, what it limits, what it opens — interpretation with its contracts stated."]} , "The order of writing is not the order of reading: Methods and Results first (facts), Discussion second (meaning), Introduction and Abstract last (the funnel built once the argument exists)."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination study's skeleton mapped to sections: the Day-19 review becomes the Introduction's middle; the design table (Day 21) and instrument dossier (Day 23) are the Methods' spine; the pre-set analysis (Day 18) executes in Results; and the Discussion's first paragraph is the Day-20 contribution section — who changes what they do — plus the frame limitations from Day 22. Nothing written today is new: the paper is the accumulated deliverables in IMRAD order. That is the cumulative project's payoff."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Write it linearly, abstract first. The abstract compresses a finished argument; writing it first produces a promise the paper then fails to keep.", "Methods can be compressed for space. The Methods is the reproducibility contract; cutting it converts your paper into an anecdote with extra steps.", "Results and Discussion can mix 'for flow'. Interpretation inside Results is how unsupported claims smuggle aboard — the strict split is a validity mechanism, not a style."]},
    {"id": "practice", "title": "Hands-on · the section map", "body": "Map your accumulated deliverables (Days 16-24) onto the five sections: for each section, list which deliverable fills it and what gap remains. The map plus the writing-order plan is the deliverable."}
  ],
  {"criterion": "IMRAD load-bearing logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "The Methods section's contract is…", "opts": ["summarize the field", "enough detail that a stranger could redo it", "present the statistics", "state the limitations"]},
     {"q": "The recommended writing order begins with…", "opts": ["the abstract", "Methods and Results — the facts", "the title", "the conclusion"]},
     {"q": "Interpretation inside the Results section is…", "opts": ["good flow", "how unsupported claims smuggle aboard", "required by venues", "a style choice"]},
     {"q": "The Introduction's final sentence should be…", "opts": ["the hypothesis — the funnel's end", "a citation", "the funding", "the contribution's restatement"]}
   ]},
  {"title": "section map + writing-order plan", "desc": "Which deliverable fills each IMRAD section, what remains, and the order you will write in.",
   "prompt": "section map", "feeds": "Day 26 builds the introduction's arc."},
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "the seven-sentence abstract and section discipline — this group's production form"},
   {"path": "research_paper_writing/THE_WRITING_ROADMAP.md", "name": "THE_WRITING_ROADMAP", "use": "per-section conventions with sources"}],
  [{"path": "research_paper_writing/THE_WRITING_ROADMAP.md", "name": "THE_WRITING_ROADMAP", "role": "section-by-section writing manual", "type": "Educational reference"},
   {"path": "research_paper_writing/07_SECTION_GUIDES/README.md", "name": "Section guides", "role": "per-section guides", "type": "Library shelf"}]),

L(26, "The introduction's arc", "write an introduction that lands the reader at your hypothesis wanting it tested",
  "Methods that a stranger could redo", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The introduction is a funnel with five stations: what is at stake, what is known (settled), what is contested, what is missing (the gap), and what this paper does (the hypothesis + preview). Reviewers decide much of their judgment in these 600 words — not from bias, but because a muddled introduction reliably signals a muddled study behind it. The arc is learnable: Day 19's three moves plus two new stations."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 19's review skeleton (its three moves live here); Day 25's section map."},
    {"id": "intuition", "title": "The intuition first", "body": ["The five stations, each exactly one paragraph's job:", {"ul": ["Stakes: the real-world thing that makes anyone care — one concrete sentence, no abstractions.", "Settled: the cluster paragraph from Day 19 — dense citations, narrow.", "Contested: the disagreement + its design explanation, one tight paragraph.", "Gap: the three legs from Day 16, compressed to three sentences.", "This paper: hypothesis (Day 18) + one-sentence preview of design + the contribution if it holds."]} , "Each station earns the next: delete any one and the arc collapses — the reader stops needing your study."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination introduction in five sentences (one per station): panel surveys steer decisions (stakes); response-quality screening is standard practice (settled, cited); detection tools disagree across benchmarks — design differences explain it (contested); no study measures what contamination does to conclusions (gap, three legs compressed); this study tests whether AI-generated responses change item-level conclusions on standard instruments, in a paired design (this paper). Five sentences, five stations, one landing."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Start broad for a general readership. 'Since the dawn of time…' style openings delay stakes; the reader is gone by the gap.", "The introduction must prove the gap. It must state the gap's three legs — proof lives in the search trail and the review's fullness, not in an intro's word count.", "Save the contribution for the discussion. The last station promises it in one sentence; reviewers read introductions with that promise in mind."]},
    {"id": "practice", "title": "Hands-on · the five-station draft", "body": "Write your introduction's five stations, one sentence to one paragraph each, each station's first word doing the transition work. Then the deletion test: would removing any station collapse the need for your study? Fix until no. The five-station draft is the deliverable."}
  ],
  {"criterion": "intro-arc structure, 3 of 4", "pass_score": 3, "key": ["b", "d", "a", "c"],
   "questions": [
     {"q": "The five stations are…", "opts": ["intro, methods, results, discussion, refs", "stakes, settled, contested, gap, this-paper", "why, how, what, so-what, who", "title, abstract, figure, table, caption"]},
     {"q": "The stakes station should be…", "opts": ["a broad historical sweep", "one concrete sentence about the real-world thing at stake", "the full literature", "the funding statement"]},
     {"q": "The deletion test checks…", "opts": ["grammar", "whether removing any station collapses the need for the study", "citation format", "word count"]},
     {"q": "The final station contains…", "opts": ["only citations", "hypothesis + design preview + contribution promise", "the limitations", "the statistical power plan"]}
   ]},
  {"title": "five-station introduction draft", "desc": "One sentence-to-paragraph per station, passing the deletion test.",
   "prompt": "intro draft", "feeds": "Day 27 writes the methods."},
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "introduction-arc construction"},
   {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "the settled/contested stations' material"}],
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "role": "intro arcs", "type": "ARES skill"},
   {"path": "research_paper_writing/02_VIDEO_COURSES/README.md", "name": "Video-course shelf", "role": "introduction-writing channel notes", "type": "Library shelf"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
