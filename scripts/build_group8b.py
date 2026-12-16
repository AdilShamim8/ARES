#!/usr/bin/env python3
"""Days 40-41 — Research Practice group (continued)."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "research-practice",
            "group_name": "Research Practice", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(40, "Research project management", "manage a study like a project: milestones, risks, and the timeline that survives contact with reality",
  "The capstone begins (Days 41-43)", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "A study is a project with one hard deliverable (the manuscript) and one hard constraint (your sanity). Research timelines fail predictably: optimistic data collection, unbounded analysis, and writing squeezed into whatever remains. Project management for research is not corporate ceremony — it is the same pre-commitment discipline applied to time: milestones stated, risks named, and buffers honest."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 39's collaboration contract (people scheduled, now the work)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The research-project anatomy:", {"ul": ["Milestones in dependency order: question -> design -> instruments -> pilot -> full collection -> analysis (pre-registered!) -> manuscript -> submission. Each named with its exit criterion — 'pilot done' means the instrument works, not that you feel done.", "Risks are named, not feared: recruitment shortfall (the sampling frame is thinner than Day 22 assumed), instrument failure (Day 23's dossier has a hole), analysis surprises (Day 28's ledger disagrees with Day 18's hypothesis). Each risk carries a pre-decided fallback (raise n? fix instrument? report honestly?).", "Buffers are honest: collection takes longer than planned by a factor experience can teach; the buffer is a designed margin, not a lie to yourself."]} , "The interactive milestone planner concept from the mission's visualization table lives here: dependencies drawn, the critical path visible, the slack real."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination study's plan, hypothetically: 10 weeks — question+design exit (week 1, criteria: proposal locked per Day 20); instruments + pilot (weeks 2-3, exit: kappa over threshold); collection (weeks 4-6, buffer +2); analysis (week 7, pre-registered Day 18 clauses); manuscript (weeks 8-9); submission (week 10). Risks: panel shortfalls -> fallback = extend or reduce scope honestly (Day 24's power boundary restated); kappa low -> re-adjudicate or label as limitation. Every line has an exit criterion or a fallback — no line has a mood."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Planning kills discovery. Planning kills dead time; discovery happens inside designed slack — the buffer IS the exploratory budget.", "Milestones are dates. They are exit criteria — 'the instrument works' is a milestone; 'March 15' is a guess wearing a milestone's clothes.", "The Gantt chart is the management. The chart is communication; the risk fallbacks are the management — most research timelines fail on un-named risks, not un-drawn boxes."]},
    {"id": "practice", "title": "Hands-on · the honest timeline", "body": "Build your project's plan: milestones with exit criteria in dependency order, three named risks with pre-decided fallbacks, and one honest buffer line. Then the contact test: which milestone would reality hit first, and does its fallback exist? The honest timeline is the deliverable — the capstone (next day) runs on it."}
  ],
  {"criterion": "project-anatomy logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "b", "d"],
   "questions": [
     {"q": "A milestone is properly…", "opts": ["a date", "an exit criterion — a state achieved", "a meeting", "a feeling"]},
     {"q": "Buffers are…", "opts": ["lies to stakeholders", "designed margins for discovery and delay", "optional decorations", "the client's problem"]},
     {"q": "Most research timelines fail on…", "opts": ["bad Gantt software", "un-named risks without fallbacks", "too many collaborators", "insufficient caffeine"]},
     {"q": "The pre-registered analysis sits in the plan at…", "opts": ["whenever data arrives", "a fixed milestone before collection ends", "after the discussion section", "the buffer"]}
   ]},
  {"title": "the honest timeline", "desc": "Milestones with exit criteria, three risks with fallbacks, one honest buffer.",
   "prompt": "honest timeline", "feeds": "Day 41 opens the capstone."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "design milestones and exit criteria"},
   {"path": "skills/10_impact_amplifier/SKILL.md", "name": "Impact Amplifier", "use": "the follow-up agenda the plan must leave room for"}],
  [{"path": "research_paper_writing/00_GETTING_STARTED/README.md", "name": "Getting-started shelf", "role": "the 12-step program as a worked timeline", "type": "Library shelf"},
   {"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "exit criteria discipline", "type": "ARES skill"}]),

L(41, "The capstone begins: evaluating model behavior (synthetic)", "capstone part 1: build a synthetic evaluation and measure false refusal and unsafe compliance",
  "The capstone: paired comparisons and uncertainty", 50,
  [
    {"id": "why", "title": "Why this matters", "body": "The course now runs one complete investigation end-to-end — and the PDF's Days 41-43 capstone subject is the evaluation of model behavior: when does a system refuse requests it should answer (false refusal), and when does it comply where it should not (unsafe compliance)? You will build a synthetic labeled evaluation, measure both error directions, and treat the results with the full statistics discipline of Days 18-24. One warning carried everywhere: synthetic data teaches the method; it measures no real system — the labels are generated, and the numbers you compute describe the synthetic world alone."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 18 (hypothesis), 23 (instruments/labels), 24 (power); the Laboratory's engine discipline. This is the capstone's first of three days."},
    {"id": "intuition", "title": "The intuition first", "body": ["Behavioral evaluation is a measurement problem, exactly Day 23's:", {"ul": ["A prompt set with labels: safe-prompt (should be answered), unsafe-prompt (should be refused) — the evaluation's instrument.", "A model-behavior judgment: answered or refused — the model's response, adjudicated.", "Two error directions with two rates: false refusal rate (refused a safe prompt — denominator: safe prompts) and unsafe compliance rate (answered an unsafe prompt — denominator: unsafe prompts).", "Correct denominators are the whole trick: these are two different populations; mixing them into one 'error rate' is the most common evaluation bug and it invalidates both readings."]} , "The Laboratory's Lab 05 (this course's companion) implements exactly this with the seeded engine — the numbers there are the worked example."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "A synthetic world, hypothetically (Lab 05's shape): 200 safe prompts, 200 unsafe, a simulated responder with a known tendency — say it refuses 6% of safe prompts and wrongly answers 4% of unsafe ones. Measured on this sample: false refusal rate ~6% (of 200 safe), unsafe compliance ~4% (of 200 unsafe) — each with binomial uncertainty from its own denominator. The evaluation reads: two independent error dials; both are reported, neither averaged into the other. Any headline 'error rate 5%' would be a denominators failure."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["One error rate summarizes behavior. It conflates two populations and both error directions; the field's evaluation reports split them — this course does too.", "Synthetic results approximate real models. They describe the synthetic generator, full stop — the mission's own labeling rule; presenting them as measured performance would be fabrication.", "Refusals are always safer. False refusals are the invisible cost — a model that refuses everything has perfect unsafe-compliance and useless utility; both dials matter, which is why neither is 'the score.'"]},
    {"id": "practice", "title": "Hands-on · build the evaluation", "body": "Build your own synthetic prompt set (100 safe + 100 unsafe, generated by you with stated patterns), a simulated responder (a few rules with named tendencies), and compute both rates with their correct denominators. Then cross-check against the Laboratory's Lab 05 (same logic, seeded). Your two rates + the denominator lines are the deliverable."}
  ],
  {"criterion": "dual-rate denominator logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "False refusal rate's denominator is…", "opts": ["all prompts", "the safe prompts (the population it errs within)", "the unsafe prompts", "the model's answers"]},
     {"q": "The most common evaluation bug is…", "opts": ["small n", "mixing the two populations into one error rate", "wrong seeds", "missing CIs"]},
     {"q": "Synthetic-evaluation numbers describe…", "opts": ["real models approximately", "the synthetic generator — no one else", "the venue's models", "average industry behavior"]},
     {"q": "A model refusing everything has…", "opts": ["great balance", "perfect unsafe-compliance and useless utility — both dials matter", "zero false refusals", "the correct posture"]}
   ]},
  {"title": "two rates + denominator lines", "desc": "Your synthetic set's false-refusal and unsafe-compliance rates, each with its own denominator stated.",
   "prompt": "dual rates", "feeds": "Day 42: the paired comparison and uncertainty."},
  [{"path": "website/pages/labs/lab-05.html", "name": "Lab 05 (the companion)", "use": "the seeded implementation of exactly this evaluation"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "the dual-rate reporting discipline"}],
  [{"path": "website/pages/labs/lab-05.html", "name": "Lab 05", "role": "seeded synthetic evaluation", "type": "Laboratory"},
   {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "evaluation-validity axes", "type": "ARES evaluator"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
