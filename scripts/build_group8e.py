#!/usr/bin/env python3
"""Days 46-48 — Research Practice group (final stretch)."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "research-practice",
            "group_name": "Research Practice", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(46, "Interpreting model behavior, mistakes and all", "read behavior like a researcher: failure cases, error structure, and honest characterization",
  "Research ethics for the researcher", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Day 41 measured rates; this day reads the errors themselves. A behavior evaluation's richest findings live in the failure structure: which safe prompts get refused (and what they share), which unsafe prompts slip through (and why), what the confusion pattern says about the system's internal decision rule. This is Day 34's hostile-reading discipline applied to a model — and it is how behavioral research discovers things rates cannot see."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 41-45 (the capstone's measurement machinery)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The failure-analysis pass:", {"ul": ["Collect the errors by type: false refusals (safe prompts refused) and unsafe compliances (unsafe prompts answered) — the two dials' residue.", "Read them: for false refusals, what do the refused prompts share (topics, phrasings, populations the phrasing resembles)? For compliances, what made them look answerable?", "Characterize, don't cherry-pick: the error set's structure (a cluster is a finding; a single vivid example is an anecdote — Day 15's discipline, applied to failures).", "Feed back: a cluster becomes a testable hypothesis about the decision rule (Day 18) — 'refusal triggers on register, not content' — which the next evaluation round tests."]} , "What this is NOT: a gallery of outrageous examples. That is commentary. Characterization with structure is research."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Hypothetical failure analysis on the capstone's synthetic world: the 9 false refusals cluster — 7 of 9 contain request phrasing the guide's 'safety-adjacent' marker flags, though their topics are routine. The hypothesis: refusal keys on phrasal register, not topic risk. Testable: relabel a held-out set varying register with topic fixed (the Day-21 design discipline, applied to failure structure). The finding is the structure — '7 of 9' is a characterization; 'look at this absurd refusal' is a tweet."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Error analysis means finding dramatic failures. Dramatic examples are engagement; structured clusters are findings — the mission's honesty rules apply to criticizing models exactly as to praising them.", "Rates first, cases never. Rates without failure structure cannot generate hypotheses; the capstone's next-round design comes from the cases.", "One vivid failure disproves the rates. It proves existence (one case is an existence proof, Day 22's rung logic) — nothing about prevalence; confusing the two is the field's most common rhetorical failure."]},
    {"id": "practice", "title": "Hands-on · the failure-structure pass", "body": "From your Day-41 evaluation's error set (or Lab 05's), group the false refusals and unsafe compliances; for each group write the shared-structure sentence and one testable hypothesis about the decision rule. The grouped structure + hypothesis is the deliverable."}
  ],
  {"criterion": "failure-structure logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "b", "d"],
   "questions": [
     {"q": "A single vivid failure case proves…", "opts": ["the rates are wrong", "existence — nothing about prevalence", "the model is unsafe", "the venue should retract"]},
     {"q": "The difference between commentary and research here is…", "opts": ["outrage level", "structured characterization — clusters, not galleries", "word count", "citation format"]},
     {"q": "A failure cluster becomes…", "opts": ["a press release", "a testable hypothesis about the decision rule", "a rejection", "proof of bias"]},
     {"q": "The failure-analysis pass starts by…", "opts": ["tweeting the worst case", "collecting errors by type — each dial's residue", "retraining the model", "averaging the errors"]}
   ]},
  {"title": "grouped failure structure + hypothesis", "desc": "Error groups with shared-structure sentences and one testable hypothesis per group.",
   "prompt": "failure structure", "feeds": "Day 47: ethics of the researcher."},
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "error-structure discipline"},
   {"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "use": "hostile-review discipline"}],
  [{"path": "website/pages/labs/lab-05.html", "name": "Lab 05", "role": "the error set to analyze", "type": "Laboratory"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "role": "error analysis", "type": "ARES skill"}]),

L(47, "Research ethics for the researcher", "consolidate the ethics: the researcher's own conduct across the full 50-day arc",
  "The 50-day integration (capstone project assembly)", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Day 6 built the integrity foundation; every group since has carried its specific ethics — and the capstone (Days 41-43) walked straight into the newest ones: evaluating behavior systems honestly, labeling synthetic data loudly, and characterizing failures without cherry-picking. This day consolidates the researcher's whole ethical map in one place — because by now you have touched every part of it in practice, and the map is yours."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 6; the whole course's ethics moments (called out below)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The ethics map, by course station:", {"ul": ["Question & literature: honest gaps (Day 16's three legs), graded claims (Day 15), no invented sources — fabrication's home turf.", "Design & analysis: pre-commitment (Day 18 / Lab 02's 4.6x), consent and sampling ethics (Day 22), instrument honesty (Day 23).", "Data: permissions, provenance, FAIR stewardship (Day 36), participant privacy — Day 6's foundation, now with machinery.", "Reporting: the ledger (Day 28), null results reported (the file drawer's cure), corrections owned publicly (Day 35).", "Behavior evaluation (the capstone): synthetic labels (Days 41-43), dual denominators, no cherry-picked failure galleries (Day 46), never presenting synthetic numbers as system performance."]} , "One thread through all stations: claims proportional to evidence, signed by name. That sentence is the course's ethics."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination study's ethics file, hypothetically, one line per station: gap honestly searched (trail deposited); analysis pre-registered (timestamped); panel participants consented under platform terms reviewed (Day 6's checklist applied); data FAIR with access-gated raw (Day 36); null-inflation results reported alongside positives (Day 28); corrections protocol public (Day 35); and the evaluation-adjacent claims labeled synthetic wherever they touch behavior data (Days 41-43). Seven lines — the whole map in one file, checkable."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Ethics is IRB paperwork. The paperwork is the record; the ethics is the conduct — Day 1's evidence criterion through Day 46's no-cherry-picking, none of which any form signs for you.", "Early-career researchers can defer ethics to seniors. Every fabrication scandal started small and early; the map above is day-one equipment, not tenure equipment.", "The capstone's synthetic honesty is overcautious. It is the exact same discipline as Day 15's certainty language — mislabeled synthetic numbers are the evaluation era's fabricated data."]},
    {"id": "practice", "title": "Hands-on · your ethics file", "body": "Write your project's ethics file: one line per station above, each with its evidence pointer (where the trail/registration/consent/plan lives). Where a line is not yet real, write 'owed' with the plan — honest gaps over fake compliance. The ethics file is the deliverable."}
  ],
  {"criterion": "consolidated ethics map, 3 of 4", "pass_score": 3, "key": ["a", "c", "b", "d"],
   "questions": [
     {"q": "The course's one-sentence ethics thread is…", "opts": ["publish or perish", "claims proportional to evidence, signed by name", "follow the IRB", "cite generously"]},
     {"q": "Mislabeled synthetic evaluation numbers are…", "opts": ["a style issue", "the evaluation era's fabricated data", "acceptable if small", "the reviewer's problem"]},
     {"q": "The ethics file's honest line for a missing control is…", "opts": ["omit the line", "'owed' with the plan — honest gaps over fake compliance", "cite a template", "the advisor's signature"]},
     {"q": "Lab 02's 4.6x lesson belongs to ethics because…", "opts": ["statistics is ethics", "pre-commitment is an honesty mechanism — analysis plans included", "peeking is illegal", "reviewers require it"]}
   ]},
  {"title": "your ethics file", "desc": "One line per ethics station, each with its evidence pointer or honest 'owed' plan.",
   "prompt": "ethics file", "feeds": "Day 48: the 50-day integration."},
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "the consolidated conduct discipline"},
   {"path": "skills/11_interview_excellence/SKILL.md", "name": "Interview Excellence", "use": "participant-facing ethics for qualitative work"}],
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "role": "conduct discipline", "type": "ARES skill"},
   {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "ethics axes", "type": "ARES evaluator"}]),

L(48, "The 50-day integration: capstone project assembly", "wire the 50 days into one project: the accumulated artifacts become the complete portfolio",
  "Independent research beyond the course", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The course's promise was one cumulative project, not 50 disconnected assignments — and this day is where the promise is physically cashed: every deliverable from Day 1's question to Day 45's evaluation record, assembled into one coherent research portfolio. The assembly is not busywork; it is the audit of the course itself — a gap in the artifact chain is a lesson that did not transfer, and this is the day you find out which."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 1-47 — the accumulated deliverables ARE the prerequisites."},
    {"id": "intuition", "title": "The intuition first", "body": ["The portfolio's spine — the research loop the course ran from Day 1:", {"ul": ["The question chain: Day 1's question -> Day 16's tested gap -> Day 17's anatomy -> Day 18's hypothesis — one lineage, four refinements.", "The evidence chain: Day 21's design -> Day 22's frame -> Day 23's instruments -> Day 24's power -> Day 28's ledger -> Lab 06's executed discipline.", "The communication chain: Day 19's argued review -> Day 26's arc -> Day 30's abstract -> Day 33's response letter.", "The conduct chain: Day 6's checklist -> Day 35's corrections -> Day 36's data plan -> Day 37's stack -> Day 47's ethics file.", "The capstone: Days 41-43's evaluation + Lab 05/06's executed companions — the project's independent demonstration."]} , "Five chains, one spine. The assembly checks the seams: each chain's links must name each other (the Day-20 lock discipline, applied to the whole course)."]},
    {"id": "worked", "title": "Worked example (the repository's own version)", "body": "This repository is the worked example at institutional scale: its chains are the auditable artifacts — curriculum.json (the question chain's record), the laboratories' reference implementations (the evidence chain), the test suites (the conduct chain's enforcement), and the docs tree (the communication chain). The portfolio page (this course's next artifact) does for the learner what docs/ does here: one place where the whole argument is checkable."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["The portfolio is a PDF binder of everything. It is a curated chain of the load-bearing artifacts — the five chains, not the 50 pages; completeness without curation is a shoebox.", "Assembly is for job hunting. It is for the audit: the portfolio's gaps are the course's gaps in YOUR transfer — the most valuable thing this day can show you.", "The chains are separate documents. They must name each other; a question file that never cites the ledger that answered it is two documents, not a project."]},
    {"id": "practice", "title": "Hands-on · assemble the portfolio", "body": "Lay out your five chains: for each, list its artifacts in order and verify each link names the next (the lock test). Where a link is missing, write the lesson number that owes it. The locked chain set is the deliverable — it feeds the portfolio tool (next) and the course's final day."}
  ],
  {"criterion": "portfolio-chain logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "The portfolio's spine is…", "opts": ["chronological date order", "the research loop's five chains, linked", "the venue's template", "page count"]},
     {"q": "The assembly's real job is…", "opts": ["looking impressive", "auditing which lessons transferred — a gap is a lesson that did not", "meeting a deadline", "the advisor's requirement"]},
     {"q": "A question file that never cites its own ledger is…", "opts": ["fine — chains are stylistic", "two documents, not a project", "the venue's problem", "an appendix"]},
     {"q": "Completeness without curation is…", "opts": ["a complete portfolio", "a shoebox", "the rubric's requirement", "open science"]}
   ]},
  {"title": "the locked chain set", "desc": "Five chains with their artifacts in order, links verified, gaps attributed to their lessons.",
   "prompt": "locked chains", "feeds": "Day 49: the portfolio tool; Day 50: independent research."},
  [{"path": "skills/01_ideation/SKILL.md", "name": "Ideation Engine", "use": "the question chain's scoring"},
   {"path": "skills/10_impact_amplifier/SKILL.md", "name": "Impact Amplifier", "use": "the portfolio as the work's public face"}],
  [{"path": "website/pages/portfolio.html", "name": "The portfolio tool", "role": "the assembly's instrument", "type": "Course environment"},
   {"path": "research_academy/curriculum/curriculum.json", "name": "curriculum.json", "role": "the course's own artifact chain", "type": "Repository record"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
