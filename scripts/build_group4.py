#!/usr/bin/env python3
"""Lesson records for Group 4 — Literature and Questions (Days 16-20)."""
import json

GN = "Literature and Questions"

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "literature-questions",
            "group_name": GN, "difficulty": "beginner", "duration_minutes": mins, "objective": objective,
            "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
            "prerequisites": [f"day-{day-1:02d}"], "next_title": nxt, "sections": sections,
            "assessment": assessment, "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(16, "Turning literature into research questions", "test an empty matrix cell for gap-worthiness before claiming it",
  "What makes a question researchable", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Day 14's empty cells are candidates, not gaps. This day is the test: an empty cell becomes a gap only when (a) the question matters to someone, (b) it is answerable with means that exist, and (c) nobody has answered it — all three verified, not assumed. The difference between these two states is the difference between a contribution and a dead project."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 11–15 (the whole Find and Read group) — the matrix and its grades are the input."},
    {"id": "intuition", "title": "The intuition first", "body": ["The gap test, one question per leg:", {"ul": ["Matters: who changes what they do if the answer arrives? Name them. 'Everyone interested in X' is nobody.", "Answerable: what evidence would settle it, and can you plausibly collect that evidence? (Day 1's evidence-criterion discipline, applied forward)", "Open: has anyone answered it — searched how? Your Day-11 audit trail, pointed at the cell, is the proof of openness."]}, "An empty cell can fail any leg: impossible (no measure exists for it), pointless (nobody would act on it), or already-filled (the answer exists in an adjacent literature you have not searched — the most common failure). The gap narrative you will later write is exactly these three legs, in order."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The survey-contamination cell, tested: matters — panel researchers and survey methodologists would change screening practice (nameable: they publish screening guidelines); answerable — a paired design on panel data with labeled AI-generated responses is feasible (Day 3's methods; the paired-comparison logic Day 24 extends); open — the Day-11 search trail shows zero direct studies, one adjacent (detection benchmarks — different question). It passes all three legs: a gap. The 'replication' cell from Day 14, tested: matters is weak (the original authors only), answerable yes, open yes — a methodological hole, not a contribution-shaped gap. Same test, different verdicts."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Empty = novel. Novelty is what remains after the three legs pass; emptiness is just the starting signal.", "A gap narrative is rhetoric. It is a verification claim — each leg cites the search that backs it, which is why Day 11's audit trail mattered.", "Nobody has written about it = gap. 'About it' and 'answering it' differ; adjacent literatures frequently answer by implication."]},
    {"id": "practice", "title": "Hands-on · test two cells", "body": "Take your two most promising empty cells from Day 14. For each, write the three legs: the nameable who-changes-what, the evidence that would settle it, and the openness proof (which search, what coverage). Verdict: gap or not — with the failing leg named. Two tested verdicts are the deliverable."}
  ],
  {"criterion": "gap-test logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "An empty matrix cell becomes a research gap only when…", "opts": ["it looks interesting", "it passes matters/answerable/open — all three, verified", "no one has heard of it", "a reviewer suggests it"]},
     {"q": "The matters leg requires…", "opts": ["a large literature", "a nameable someone who changes what they do", "funding availability", "a theoretical framework"]},
     {"q": "The most common gap-test failure is…", "opts": ["impossibility of measurement", "pointlessness", "already answered in an adjacent literature", "too small a cell"]},
     {"q": "The openness leg is backed by…", "opts": ["your confidence", "the Day-11 search audit trail pointed at the cell", "the matrix itself", "peer opinion"]}
   ]},
  {"title": "two tested gap verdicts", "desc": "For each cell: the three legs in one sentence each, the verdict, and the failing/named leg.",
   "prompt": "two gap verdicts", "feeds": "Day 17 shapes the surviving gap into a researchable question."},
  [{"path": "skills/01_ideation/SKILL.md", "name": "Ideation Engine", "use": "the gap typology and novelty scoring — the production form of this day's test"},
   {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "the openness verification"}],
  [{"path": "skills/01_ideation/SKILL.md", "name": "Ideation Engine", "role": "gap typology", "type": "ARES skill"},
   {"path": "evaluators/NOVELTY_SCORE_RUBRIC.md", "name": "Novelty rubric", "role": "gate >= 70 for gap claims", "type": "ARES evaluator"}]),

L(17, "What makes a question researchable", "sharpen a gap into a question that specifies population, comparison, and outcome",
  "From question to hypothesis", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "A gap names what is missing; a researchable question specifies what you will do about it. Most project failures at the proposal stage are question failures: populations too vague to sample, comparisons too diffuse to measure, outcomes with no instrument. The FINER-style discipline (feasible, interesting, novel, ethical, relevant) is a checklist — the anatomy below is the machine that actually produces the sentence."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 16's surviving gap."},
    {"id": "intuition", "title": "The intuition first", "body": ["A researchable question names three things, each a commitment:", {"ul": ["Population: who or what, bounded — sampleable with means you have.", "Comparison: the contrast that produces evidence — without it nothing could refute you (Day 1).", "Outcome: the measurable with a named instrument — and its analysis, pre-stated."]}, "Test each with its failure question: can I recruit/reach it? what result would count against me? does the measure exist and validate? A question failing any of the three is not wrong — it is not yet a question, it is a topic."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination gap as anatomy: population — online-panel survey responses (bounded: purchasable panels; reachable); comparison — responses known AI-generated vs known human-written on the same items (a paired design; refutable if rates match); outcome — item-level inflation of conclusions with a stated analysis (measure exists from the survey literature). Three commitments, three failure questions answered. The question sentence: 'Do AI-generated panel responses change item-level conclusions, compared with matched human responses, on standard survey instruments?' — each phrase carries one commitment."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["A topic is a question. 'AI and surveys' is a topic; the anatomy shows what is missing — all three commitments.", "Refinability excuses vagueness — 'we will figure out the comparison later.' The comparison IS the evidence machine; deferred comparisons produce unfalsifiable studies.", "Novelty requires exotic populations or measures. Re-pairing an existing instrument with an existing population can be the novel act if the comparison is new."]},
    {"id": "practice", "title": "Hands-on · the anatomy drill", "body": "Take your Day-16 gap. Write the three commitments (population / comparison / outcome+analysis), run each failure question on it, then write the one-sentence question where each phrase carries a commitment. Where a commitment fails, iterate it — the drill is the point. The anatomy + question sentence is the deliverable."}
  ],
  {"criterion": "question anatomy, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "A researchable question commits to all three of…", "opts": ["title, abstract, keywords", "population, comparison, outcome", "hypothesis, method, statistic", "venue, genre, timeline"]},
     {"q": "The comparison's failure question is…", "opts": ["can I recruit it?", "what result would count against me?", "does the measure exist?", "is it novel?"]},
     {"q": "'AI and surveys' is…", "opts": ["a researchable question", "a topic — missing all three commitments", "a comparison", "a population"]},
     {"q": "A deferred comparison tends to produce…", "opts": ["faster studies", "unfalsifiable studies", "better venues", "cheaper measures"]}
   ]},
  {"title": "question anatomy + the sentence", "desc": "Three commitments with their failure-question answers, and the one-sentence question.",
   "prompt": "anatomy + question", "feeds": "Day 18 turns it into a testable hypothesis."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "question-to-design matching"},
   {"path": "skills/01_ideation/SKILL.md", "name": "Ideation Engine", "use": "novelty scoring of the sharpened question"}],
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "question anatomy", "type": "ARES skill"},
   {"path": "research_paper_writing/01_COURSES/README.md", "name": "Courses shelf", "role": "question-formation materials", "type": "Library shelf"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
