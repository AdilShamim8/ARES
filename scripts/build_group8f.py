#!/usr/bin/env python3
"""Days 49-50 — the course's final lessons."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "research-practice",
            "group_name": "Research Practice", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(49, "Independent research beyond the course", "plan the next study yourself: from idea to pre-registration without the course's scaffolding",
  "The 50-day close", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The course's scaffolding — the stations, the templates, the checks — was training wheels, and this day takes them off. The test of the course is not what you can do inside it; it is the study you design when nothing prompts you. This day is that test, run safely: the full research cycle one more time, deliberately, at the speed you will actually work at — and with the habits that survive when nobody is watching."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 48's locked chains (the portfolio is your reference library of yourself)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The unscaffolded cycle — Day 1's loop, run without prompts:", {"ul": ["Curiosity -> question: pick something you actually wonder about (not a 'good research topic' — your wonder); run Day 1's testable-verb and evidence-criterion checks from memory.", "Gap test, unscaffolded: the three legs, searched honestly — Day 11's three-round trail, Day 16's verdict.", "Pre-commit everything: question anatomy, hypothesis clauses, analysis plan — written and timestamped BEFORE any data exists (Day 18's discipline, unenforced).", "Design and power: the axes, the frame, the instruments, the n — the Day 21-24 sequence compressed to a working document.", "The honesty rail: when (not if) you deviate, flag it (Day 28); when the result is null, report it (the file drawer's cure); when you are wrong, say so (Day 35)."]}, "The deliverable is a complete pre-registration package for a study you intend to actually run — the course's whole arc in one document, self-generated."]},
    {"id": "worked", "title": "Worked example (the course's own design, honestly)", "body": "This course was itself designed by the loop it teaches: the gap (mission document's stated gap in research education, tested against what existed), the question (can a static, framework-free site take a beginner to independent-researcher capability?), the hypothesis (interactive stations with criterion assessments and one cumulative project), the design (50-day structure, eight groups, executable laboratories), and the pre-commitment (the mission's own non-negotiables: no fabricated numbers, execute-before-publish, tests-not-weakened — violated nowhere, auditable everywhere in docs/ and tests/). One full cycle, self-referential, and it is the pattern this day hands over."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Independent means alone. It means unprompted; the collaboration contracts (Day 39) and communities (Day 38) are part of independent research, not its opposite.", "The course's skills are the ceiling. They are the floor — the ARES skills extend each station beyond the course's teaching scope (the Skills Registry maps exactly where), and real research will demand their depth.", "The next study must be impressive. It must be honest and finishable — small, complete, reported: the mission's own definition of success (one defensible investigation)."]},
    {"id": "practice", "title": "Hands-on · the unscaffolded pre-registration", "body": "Choose a question you genuinely wonder about (small is fine). Produce the package: question with evidence criterion, three-leg gap verdict with a real search trail, the three-clause hypothesis, the design sketch with power plan, and a one-paragraph ethics note. Timestamp it before any data. The package is the deliverable — and it is real: nothing stops you from running it."}
  ],
  {"criterion": "unscaffolded-cycle logic, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "The unscaffolded cycle's key test is…", "opts": ["speed", "the study you design when nothing prompts you", "publication venue", "funding"]},
     {"q": "The pre-registration package is timestamped…", "opts": ["after data", "before any data exists — unenforced, self-imposed", "by the venue", "by the advisor"]},
     {"q": "'Independent research' means…", "opts": ["working alone", "unprompted — communities and contracts are part of it, not its opposite", "no funding", "no advisors ever"]},
     {"q": "The course's own design followed…", "opts": ["a different methodology", "the same loop it teaches — gap, question, hypothesis, pre-commitment, auditable", "no documented design", "the PDF exclusively"]}
   ]},
  {"title": "the unscaffolded pre-registration package", "desc": "A real question's question/gap-verdict/hypothesis/design/power/ethics package, timestamped before data.",
   "prompt": "pre-registration package", "feeds": "Day 50: the course's close."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "the pre-registration language your package uses"},
   {"path": "skills/01_ideation/SKILL.md", "name": "Ideation Engine", "use": "scoring your chosen question before committing"}],
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "pre-registration", "type": "ARES skill"},
   {"path": "evaluators/NOVELTY_SCORE_RUBRIC.md", "name": "Novelty rubric", "role": "gap-claim gate", "type": "ARES evaluator"}]),

L(50, "The 50-day close: what you now are", "close the course: what you carry, what you owe, and the first study that is fully yours",
  "", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Fifty days ago research was something other people did — a foreign country with unfamiliar customs, gated by institutions you did not belong to. Today you hold the whole loop: you can test a gap, sharpen a question, commit an analysis, size a study, read a paper hostilely, write an argument, take a review, correct a record, and evaluate behavior systems honestly. This day closes the course by naming exactly what you carry — and what you owe it."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 1–49. All of them."},
    {"id": "intuition", "title": "The intuition first", "body": ["What you carry (checkable, not rhetorical — each is a thing you did):", {"ul": ["The loop: question -> gap -> hypothesis -> design -> evidence -> analysis -> communication -> correction — operated by hand across one cumulative project (the portfolio's chains are the proof).", "The instruments: search trails, reading matrices, ledger discipline, power arithmetic, dual-rate evaluation, kappa — the tools, used at least once each.", "The honesty rail: pre-commitment, flagged deviations, null results reported, synthetic labels — the habits that hold when nobody checks.", "The meta-skill: you now know how to learn a research method you do not yet know (Day 44's map pattern: find the map, find the bets, find the failure modes)."]}, "What you owe: the same things, in public — your next study's record must be the kind you benefited from reading (Day 34's report, Day 36's data, Day 37's stack). The field's trust machinery is every graduate paying it forward."]},
    {"id": "worked", "title": "Worked example (the repository's own close, honestly)", "body": "This course ends as its own final example: an open, static, framework-free environment — 50 lessons, six laboratories with executed and verified experiments, a validated knowledge graph, a portfolio system, and the honesty infrastructure (tests, audits, records) that the mission demanded. Its known limits are stated in its own audit trail: the source PDF never arrived, so all content is labeled mission-spec-original; Days 7-50 were built to the mission's specifications and remain unverified against that absent source. That last sentence is the course's final lesson demonstrated live: a completed thing that states plainly what it is not."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Graduating the course = researcher. The course made you capable of BECOMING one; the becoming happens in the next study (Day 49's package), run and reported.", "The skills are memorized and will fade. The instruments live in the repository (the Skills Registry) — fading is fine; retrieval is the design.", "This is the end. It is the start: the question you chose on Day 49 is waiting, and nobody is prompting you. That discomfort is the course's last gift — independence feels exactly like this."]},
    {"id": "practice", "title": "Hands-on · the close-out", "body": "Write the two-paragraph close-out: paragraph one, what you carry — the three chains you completed and the one you left owed, named honestly; paragraph two, what you owe — your next study's first commitment (Day 49's package, referenced, with its timestamp). Then export the portfolio (Day 48) one last time. The close-out + the export is the course's final deliverable."}
  ],
  {"criterion": "the course's integration, 3 of 4", "pass_score": 3, "key": ["b", "c", "d", "a"],
   "questions": [
     {"q": "The course's claim about your capability is grounded in…", "opts": ["attendance", "the portfolio's chains — things operated by hand", "the final quiz score", "the certificate"]},
     {"q": "'What you owe' means…", "opts": ["tuition", "the next study's record being the kind you benefited from reading", "citing the course", "joining an institution"]},
     {"q": "The repository's final honesty lesson is…", "opts": ["perfect polish", "a completed thing that states plainly what it is not — the missing PDF, labeled", "unlimited ambition", "the README's length"]},
     {"q": "Independence, on the day after the course, feels like…", "opts": ["freedom from rigor", "the unprompted question waiting — nobody prompting you", "a vacation", "a job title"]}
   ]},
  {"title": "the close-out", "desc": "Two paragraphs: what you carry (chains completed and owed, named honestly) and what you owe (Day 49's package, referenced) — plus the final portfolio export.",
   "prompt": "close-out", "feeds": "Beyond the course: the next study, unprompted."},
  [{"path": "skills/10_impact_amplifier/SKILL.md", "name": "Impact Amplifier", "use": "the follow-up agenda — what your work opens next"},
   {"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "use": "the pre-submission audit for the next study"}],
  [{"path": "website/pages/portfolio.html", "name": "The portfolio", "role": "your chains, exported", "type": "Course environment"},
   {"path": "website/pages/skills.html", "name": "Skills Registry", "role": "the instruments' permanent home", "type": "Course environment"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
