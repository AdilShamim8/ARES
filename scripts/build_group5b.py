#!/usr/bin/env python3
"""Days 23-24 — Design and Analysis group close."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "design-analysis",
            "group_name": "Design and Analysis", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(23, "Measurement and instruments", "choose or build a measure with demonstrated validity and reliability",
  "Power and sample size (the Lab 03 connection)", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Every statistic you will ever compute is about a number the instrument produced, not about the construct you care about. The bridge between them — validity — is built by evidence, not by naming: a measure called 'anxiety' measures whatever it measures, and calling it anxiety adds nothing. Weak instruments attenuate effects (you find less than there is) and add noise (you find things that are not there); no analysis downstream can repair a broken bridge."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 22's frame audit."},
    {"id": "intuition", "title": "The intuition first", "body": ["Four validity flavors, four different questions:", {"ul": ["Content: does the instrument cover the construct's full territory? (items span the domain — evidence: domain mapping, expert review)", "Construct: does it actually measure the intended thing? (evidence: convergent/discriminant patterns — correlates with what it should, not with what it shouldn't)", "Criterion: does it agree with a gold standard? (concurrent/predictive — the contamination study's outcome measure is criterion-validated against labeled truth)", "Reliability: does it repeat consistently? (test-retest, inter-rater — agreement quantified, not asserted)"]}, "For established instruments you inherit this evidence (cite it); for new ones you owe it. Inter-rater reliability is where annotation studies live or die — the Day 41-43 capstone's agreement statistics exist for exactly this reason."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination study's outcome: 'item-level conclusion change' needs an instrument — the survey literature's index scores, criterion-validated in prior panel-quality studies. Inherited evidence: content (the item battery's domain mapping, cited), criterion (agreement with adjudicated outcomes). The AI-label side needs its own instrument: labeled origin, with inter-rater agreement quantified (two annotators, kappa reported) — because the labels ARE the treatment, mislabeling dilutes the effect toward the null. Each instrument's evidence type is named in the methods section — that naming is the discipline."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["A published instrument is a validated one. Publication is documentation; read which validity flavors carry evidence and which are claimed.", "Reliability implies validity. A bathroom scale measures weight reliably — consistently wrong if miscalibrated; consistency and truth are separate bridges.", "Our labels are obviously correct. Adjudicated labels with quantified agreement are correct enough to state; obviousness is not an evidence type."]},
    {"id": "practice", "title": "Hands-on · the instrument dossier", "body": "For each construct in your design: name the instrument, and write which validity flavors carry evidence (cited) and which you owe (and how you will collect it — the kappa plan, the domain map). The dossier is the deliverable."}
  ],
  {"criterion": "validity-flavor logic, 3 of 4", "pass_score": 3, "key": ["b", "d", "a", "c"],
   "questions": [
     {"q": "Content validity asks…", "opts": ["does it repeat consistently?", "does it span the construct's territory?", "does it predict the gold standard?", "does it correlate with itself?"]},
     {"q": "Criterion validity is agreement with…", "opts": ["theory", "a gold standard", "other constructs", "expert opinion only"]},
     {"q": "Reliable-but-invalid is like…", "opts": ["a miscalibrated scale — consistently wrong", "a broken clock", "a random number", "an unreliable scale"]},
     {"q": "In annotation studies, label quality is typically evidenced by…", "opts": ["novelty", "inter-rater agreement, quantified", "sample size", "venue prestige"]}
   ]},
  {"title": "instrument dossier", "desc": "Per construct: instrument, evidence flavors (cited or owed), and the plan for owed evidence.",
   "prompt": "instrument dossier", "feeds": "Day 24 computes the n the instruments imply."},
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "measure provenance and reliability reporting"},
   {"path": "skills/11_interview_excellence/SKILL.md", "name": "Interview Excellence", "use": "guide-as-instrument discipline for qualitative strands"}],
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "role": "measure audit", "type": "ARES skill"},
   {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "measurement axes", "type": "ARES evaluator"}]),

L(24, "Power and sample size: the Lab 03 connection", "size the study before running it — the arithmetic behind every 'n per group' you will ever write",
  "Writing the paper (Write the Paper group)", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "An underpowered study is not a cheap study — it is an expensive non-answer: it can only detect large effects, so it returns 'no significant difference' regardless of truth, wasting every unit recruited. Sample size is the one design number set entirely before data, from three ingredients you already possess: the effect you expect, the error rate you accept, and the design you chose. Lab 03 measured the whole curve; this day is the planner as a design decision."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 23's instruments (the effect's measurable form); Lab 03 (the curve you will use); Day 18's analysis clause (the test the plan must power)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The four-ingredient recipe:", {"ul": ["Effect size: the smallest difference that matters — from Day 15's graded literature (what counts as consequential in this field), not from hope.", "Alpha: the false-positive rate you accept (conventionally 0.05; Day 5 taught it is a choice, not a law).", "Power: the true-positive rate you demand (conventionally 0.8 — meaning one-in-five real effects still go undetected; Lab 01 showed that number being live).", "Design: paired/clustered structures change the effective n — matched designs (Day 21) often need far fewer units."]} , "Change any ingredient and n moves: halve the effect and n roughly quadruples (the square law); that is why effect-size honesty is where the plan lives or dies."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination study's plan: effect — from the detection literature, a consequence-threshold of 0.1 scale units on item means (the smallest change that alters a conclusion); alpha 0.05, power 0.8; paired structure at item level. The formula (Lab 03's planner applied with d=0.5 equivalents) lands near n=63 independent units per arm — but items cluster within surveys, so the effective n shrinks by the design effect; the honest plan recruits for it. Every number traceable to its ingredient, and the plan is written before recruitment: the pre-registration (Day 5) exists to make this day's numbers binding."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Power analysis after seeing data. Then it is a rationalization, not a plan — the peeking logic of Lab 02 applies to planning too.", "More is always better. Beyond the powered n, units buy precision, not validity — and budget has opportunity cost (Day 26's ethics of recruitment).", "The convention 0.8 is a law. It is one-in-five real effects missed; whether that is acceptable is the learner's evidence criterion (Day 1) applied to their own study."]},
    {"id": "practice", "title": "Hands-on · the power plan", "body": "Write your four ingredients with sources (literature-graded effect, chosen alpha, chosen power with its meaning stated, design structure), compute or look up the n, and adjust for design effect where clustered. Then verify in Lab 03's planner (same ingredients) and record the match. The plan + the verification line is the deliverable."}
  ],
  {"criterion": "power-plan logic, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "An underpowered study is accurately described as…", "opts": ["cheap", "an expensive non-answer", "ethical", "sufficient for small effects"]},
     {"q": "Halving the expected effect size typically changes n by…", "opts": ["halves it", "roughly quadruples it", "no change", "doubles it"]},
     {"q": "The effect-size ingredient should come from…", "opts": ["hope", "the graded literature's consequential threshold", "the venue", "the statistician's mood"]},
     {"q": "Lab 03's role in this day is…", "opts": ["a decorative chart", "the measured, formula-verified planner you verify against", "a citation", "an alternative to pre-registration"]}
   ]},
  {"title": "power plan + Lab 03 verification", "desc": "Four sourced ingredients, computed n, design-effect adjustment, verification line.",
   "prompt": "power plan", "feeds": "The Write the Paper group (Day 25) opens: the paper that reports this design."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "power plans in production form"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "effect-size architecture feeding the plan"}],
  [{"path": "website/pages/labs/lab-03.html", "name": "Lab 03", "role": "the measured power planner", "type": "Laboratory"},
   {"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "power plans", "type": "ARES skill"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
