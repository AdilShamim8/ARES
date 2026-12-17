#!/usr/bin/env python3
"""Lesson records for Days 18-20 (Literature and Questions close)."""
import json

GN = "Literature and Questions"

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "literature-questions",
            "group_name": GN, "difficulty": "beginner", "duration_minutes": mins, "objective": objective,
            "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
            "prerequisites": [f"day-{day-1:02d}"], "next_title": nxt, "sections": sections,
            "assessment": assessment, "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(18, "From question to hypothesis", "write a directional, falsifiable hypothesis with a stated analysis before any data",
  "Literature reviews that argue", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "A question asks; a hypothesis bets. The bet is what makes the study a test instead of a tour: a direction (which way the difference goes), a falsifier (what result would prove it wrong), and an analysis stated before data arrives (Day 5's pre-commitment, now at the origin). Studies without pre-stated analyses measure whatever the data happens to reward — Lab 02 showed exactly what that does to the error rate."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 17's question anatomy."},
    {"id": "intuition", "title": "The intuition first", "body": ["The hypothesis sentence is three clauses:", {"ul": ["Direction: the effect's sign, with its mechanism story — 'AI-generated responses inflate item means' carries a mechanism (bots answer toward the middle, where humans spread).", "Falsifier: the pre-decided result that would count against — 'inflation below the pre-registered threshold refutes it'.", "Analysis: the test and its inferential frame, named in advance — paired comparison, alpha, and the uncertainty you will report."]} , "Direction + falsifier + analysis. Miss one and you have a wish, not a hypothesis: directionless = unfalsifiable, falsifierless = unkillable, analysis-less = whatever-the-data-says."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "From Day 17's sentence, the hypothesis: 'AI-generated responses inflate item means relative to matched human responses (direction, mechanism: response-distribution compression), refuted if the paired difference falls below the pre-registered threshold (falsifier), tested by paired comparison of item means with 95% CIs, alpha pre-set (analysis).' Three clauses, one sentence. Everything Day 24's design and Day 21's power plan will do is already implied by these three clauses — that is the point: the hypothesis is the design compressed."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["A hypothesis is a guess at the result. It is a commitment to the test — the direction is falsifiable precisely because you could be wrong.", "The null hypothesis is the study's hypothesis. Your research hypothesis is the directional bet; the null is the contrast's other side, an analysis device.", "Exploratory findings excuse analysis post-hoc. They produce hypotheses for the NEXT study, not conclusions for this one — the two-register rule from Day 5."]},
    {"id": "practice", "title": "Hands-on · the three-clause drill", "body": "Write your hypothesis in exactly three clauses: direction (+mechanism), falsifier (+threshold), analysis (+inferential frame). Check each clause against its failure mode (unfalsifiable / unkillable / data-driven). Then write the one-sentence version. The clause drill + sentence is the deliverable."}
  ],
  {"criterion": "hypothesis clause logic, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "The three hypothesis clauses are…", "opts": ["why, how, when", "direction, falsifier, analysis", "intro, methods, results", "sample, measure, venue"]},
     {"q": "A directionless hypothesis is…", "opts": ["safer", "unfalsifiable", "cheaper", "more novel"]},
     {"q": "The analysis clause exists to prevent…", "opts": ["longer papers", "whatever-the-data-rewards conclusions (Day 5 / Lab 02)", "replication", "peer review"]},
     {"q": "Exploratory findings produce…", "opts": ["conclusions for this study", "hypotheses for the next study", "proofs", "null results only"]}
   ]},
  {"title": "three-clause hypothesis", "desc": "Direction (+mechanism), falsifier (+threshold), analysis (+frame) — plus the one-sentence version.",
   "prompt": "hypothesis clauses", "feeds": "Day 19 embeds it in an argued review."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "hypothesis-to-design and pre-registration language"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "the analysis clause's inferential frame"}],
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "pre-registration language", "type": "ARES skill"},
   {"path": "research_paper_writing/THE_WRITING_ROADMAP.md", "name": "THE_WRITING_ROADMAP", "role": "argument construction for the review that follows", "type": "Educational reference"}]),

L(19, "Literature reviews that argue", "write a synthesis review where the literature becomes the argument for your gap",
  "Scoping a study (Design and Analysis)", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "A review that summarizes is a list; a review that argues is a machine that delivers your reader to your gap believing it is real. The difference is structure: not 'here is what everyone did' but 'here is what is settled, here is what is contested, here is what is missing — and the missing cell is where this study lives'. Reviewers reject narrative lists and accept argued syntheses; the same document decides both fates."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 13–18: the matrix (Day 14), the grades (Day 15), the tested gap (Day 16), the question and hypothesis (Days 17–18)."},
    {"id": "intuition", "title": "The intuition first", "body": ["Three moves, in this order:", {"ul": ["Settled: what the field agrees on — the cluster cells — stated so the reader trusts your command. One paragraph, cited densely.", "Contested: where credible studies disagree — the comparison problem — analyzed, not just reported: what differs between the designs that could explain the disagreement.", "Open: the tested gap, with the three legs from Day 16 visible — the reader arrives already convinced it is a gap because they watched you test it."]} , "The funnel: broad claims narrow to the single empty cell your hypothesis occupies. Every sentence either earns the next one or dies."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination review in three moves: settled — response-quality screening is standard practice in panel research (cluster cites); contested — detection tools disagree wildly across benchmarks (the matrix's comparison problem, with the design differences that explain it); open — no study measures downstream item-level conclusions, the Day-16-tested gap, arriving with its three legs. Then the hypothesis sentence lands as the review's final sentence — the reader has been waiting for it."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["More citations = stronger review. Density in the settled paragraph, analysis in the contested one; a citation that does no argumentative work is filler reviewers can smell.", "Chronology is structure. 'First X (2020), then Y (2022)…' is a list wearing a clock; the argued structure is settled/contested/open, regardless of years.", "The review must be 'balanced'. It must be fair — every claim graded honestly (Day 15) — but it argues for a gap, and fairness is what makes the argument win."]},
    {"id": "practice", "title": "Hands-on · the three-move paragraph set", "body": "Write your review's skeleton: one settled paragraph (cluster cites), one contested paragraph (the disagreement + the design differences that explain it), one open paragraph (the gap + its three legs), ending with your hypothesis sentence. The four-paragraph skeleton is the deliverable."}
  ],
  {"criterion": "argued-review structure, 3 of 4", "pass_score": 3, "key": ["b", "d", "a", "c"],
   "questions": [
     {"q": "The argued review's three moves are…", "opts": ["intro, body, conclusion", "settled, contested, open", "methods, results, discussion", "past, present, future"]},
     {"q": "In the contested move, a researcher does not just report disagreement but…", "opts": ["sides with the majority", "analyzes what design differences could explain it", "drops the disagreeing studies", "averages the findings"]},
     {"q": "A citation that does no argumentative work is…", "opts": ["required", "filler", "evidence of breadth", "a hedge"]},
     {"q": "The review's final sentence should be…", "opts": ["a summary", "your hypothesis — the reader has been argued into waiting for it", "the funding statement", "a limitation list"]}
   ]},
  {"title": "the four-paragraph review skeleton", "desc": "Settled / contested / open paragraphs ending in the hypothesis sentence.",
   "prompt": "review skeleton", "feeds": "Day 20 stages the full proposal; the Design group starts next."},
  [{"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "synthesis discipline — this day's production form"},
   {"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "introduction-arc structure that hosts the three moves"}],
  [{"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "role": "synthesis", "type": "ARES skill"},
   {"path": "research_paper_writing/07_SECTION_GUIDES/README.md", "name": "Section guides", "role": "review-section construction", "type": "Library shelf"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
