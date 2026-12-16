#!/usr/bin/env python3
"""Days 38-40 — Research Practice group (opening)."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "research-practice",
            "group_name": "Research Practice", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(38, "Research careers and communities", "understand the researcher's world: roles, communities, and how work gets recognized",
  "Working with advisors and collaborators", 35,
  [
    {"id": "why", "title": "Why this matters", "body": "Research is a social career: you will succeed or stall mostly on skills you already carry (question-craft, evidence discipline) — but partly on communities you join, roles you understand, and credit that flows in patterns you learn to read. This day is the map of that world: academia, industry labs, and the open-source-research middle — plus what each values and what recognition actually measures."},
    {"id": "prereq", "title": "Prerequisites", "body": "The whole course to here; this group is the practice of the life, not more technique."},
    {"id": "intuition", "title": "The intuition first", "body": ["Three worlds, three currencies:", {"ul": ["Academia: the tenure-and-teaching world — currencies: peer-reviewed papers, grants, teaching; cadence: years; risk: long horizons with thin safety nets.", "Industry/government labs: research with a mission — currencies: impact, patents, systems; cadence: quarters; risk: priorities shift with business.", "Open/independent research: the FOSS-adjacent middle this repository itself models — currencies: working artifacts, reproducible releases, community trust; cadence: releases; risk: no institution catches you."]} , "Recognition in all three: citations, invitations, and replication — and the Day-34 lesson applies everywhere: the record is the career. Community norms differ, integrity discipline travels intact."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "A career-shaped decision, hypothetically: the contamination study's author weighs three post-graduation paths. Academia: the paper becomes a grant's pilot section (long horizon, teaching rewards). A mission lab: the study becomes a screening tool shipped inside a product (quarters, impact currency). The open middle: the study becomes a maintained dataset + benchmark release (release cadence, trust currency). Same study, three shapes — the question is which cadence and risk profile fits the researcher, not which world is 'better.'"},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Research careers are a pyramid with one path. Three worlds with different currencies and risk profiles; switching is normal and the skills transfer (the course itself is world-portable).", "Recognition = citations. Citations are one signal; invitations to review, replications of your work, and use of your tools are recognition the citation database never sees.", "Solo brilliance is the model. The lone-genius myth again (Day 1's misconception, at career scale): modern research is collaborative by construction — the next day's subject."]},
    {"id": "practice", "title": "Hands-on · the world map", "body": "For each of the three worlds, write: which of your skills from this course is most valued there, which is least, and one community you could actually join this year (a mailing list, a reading group, an open project — name it specifically). The three-row world map is the deliverable."}
  ],
  {"criterion": "research-world literacy, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "The three research worlds' currencies most closely match…", "opts": ["money, power, fame", "papers+grants / mission impact / working artifacts+trust", "teaching, patents, books", "citations only in all three"]},
     {"q": "Recognition the citation database misses includes…", "opts": ["grants", "review invitations, replications, tool adoption", "textbooks", "salaries"]},
     {"q": "Switching research worlds mid-career is…", "opts": ["rare and damaging", "normal — the skills transfer", "impossible after tenure", "only for industry"]},
     {"q": "The lone-genius model of research is…", "opts": ["accurate for physics", "a myth at career scale — modern research is collaborative", "the open-source model", "required for novelty"]}
   ]},
  {"title": "the three-row world map", "desc": "Per world: most/least valued of your skills, and one joinable community named.",
   "prompt": "world map", "feeds": "Day 39: the people you will work with."},
  [{"path": "skills/11_interview_excellence/SKILL.md", "name": "Interview Excellence", "use": "fieldwork and collaboration communication"},
   {"path": "skills/10_impact_amplifier/SKILL.md", "name": "Impact Amplifier", "use": "communicating across the three worlds"}],
  [{"path": "research_paper_writing/00_GETTING_STARTED/README.md", "name": "Getting-started shelf", "role": "onboarding-to-practice materials", "type": "Library shelf"},
   {"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "the researcher's craft life", "type": "Library shelf"}]),

L(39, "Working with advisors and collaborators", "work with people: advisor relations, collaboration contracts, and credit",
  "Research project management", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Almost all failure and joy in research careers is interpersonal: the advisor who reads or does not read, the collaborator who carries or coasts, the credit that flows fairly or does not. None of this is soft — it is the same design discipline as the course itself: explicit contracts, pre-stated expectations, and honest correction. The one-lab rule applies: a collaboration is a study whose methods section is human."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 38's world map."},
    {"id": "intuition", "title": "The intuition first", "body": ["Three contracts, stated early:", {"ul": ["Advisor-advisee: what each owes — feedback cadence, authorship expectations, independence milestones. State it in week one, not year three; the mismatch you discover late costs years.", "Collaborator: contribution-to-credit mapping — who does what, who is on what author list position, decided BEFORE the work, revisited when reality diverges (CRediT-style contribution taxonomies exist for exactly this).", "The lab: data + code ownership, reuse rights, and what leaves when you do (Day 36's data plan, at lab scale)."]}, "The discipline is identical to Day 18's: contracts pre-stated before the data, deviations flagged when they happen — authorship disputes are almost always un-stated contracts discovered post-hoc."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination author's collaboration contract, hypothetically: 'Advisor: weekly 30-minute feedback, manuscript comments within two weeks, authorship = senior position. Author: design ownership, data stewardship, writing, first authorship. External collaborator (panel company): data access, no authorship (agreed contribution threshold not met — acknowledged section). Data: derived tables open per Day 36's plan; raw stays with company.' Six lines, written before collection, zero disputes because nothing was discovered."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Authorship disputes mean bad people. They almost always mean unstated contracts discovered post-hoc — the pre-commitment cure (Day 18's discipline) works here identically.", "Advisors owe constant availability. They owe what the contract says; negotiating cadence explicitly is professional, not demanding.", "Credit conversations are awkward, so have them later. Later is when leverage has already been spent; week-one awkwardness is the cheap kind."]},
    {"id": "practice", "title": "Hands-on · write one contract", "body": "Pick your most likely collaboration (advisor, peer, or external). Write the contract's six lines: feedback cadence, contribution-to-credit mapping, data/code ownership and exit terms. Then the confrontation test: which dispute that could happen later does this line prevent? The contract is the deliverable."}
  ],
  {"criterion": "collaboration-contract logic, 3 of 4", "pass_score": 3, "key": ["b", "a", "d", "c"],
   "questions": [
     {"q": "Authorship disputes are usually…", "opts": ["bad people", "unstated contracts discovered post-hoc", "venue problems", "unavoidable"]},
     {"q": "Contribution-to-credit mapping is decided…", "opts": ["after the work, by memory", "before the work, revisited on divergence", "by the venue", "by seniority alone"]},
     {"q": "The advisor contract states…", "opts": ["eternal availability", "what each owes — cadence, expectations, milestones", "salary", "the thesis topic only"]},
     {"q": "The lab contract's data lines cover…", "opts": ["citations", "ownership, reuse rights, exit terms", "the abstract", "teaching load"]}
   ]},
  {"title": "one six-line collaboration contract", "desc": "Feedback cadence, credit mapping, ownership/exit — with the dispute it prevents named.",
   "prompt": "collaboration contract", "feeds": "Day 40: managing the project itself."},
  [{"path": "skills/11_interview_excellence/SKILL.md", "name": "Interview Excellence", "use": "interpersonal communication discipline"},
   {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "credit and authorship ethics"}],
  [{"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "advisor/collaborator craft", "type": "Library shelf"},
   {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "role": "credit ethics", "type": "ARES skill"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
