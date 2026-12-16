#!/usr/bin/env python3
"""Writes lesson JSON records for Days 9-10 (Paper Types and Venues group close).
Python dict literals -> json.dump, so no heredoc quoting bugs."""
import json, os

lessons = []

lessons.append({
  "day": 9, "id": "day-09", "title": "Journals, conferences, and their review models",
  "group": "paper-types-venues", "group_name": "Paper Types and Venues",
  "difficulty": "beginner", "duration_minutes": 45,
  "objective": "read a venue's review model and predict how your paper will be judged",
  "review_date": "2026-12-16", "version": "1.0.0",
  "content_status": "mission-spec-original",
  "prerequisites": ["day-08"], "next_title": "Preprints, open access, and the publishing contract",
  "sections": [
    {"id": "why", "title": "Why this matters", "body": "Review is not a single thing. Single- vs double-blind, open review, editorial-only screening, no gate at all — each model checks your paper differently, weights different failure modes, and produces different reviewer behavior. Knowing the model lets you predict what will actually be contested before you submit, which revisions are worth making, and how to interpret the inevitable."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 8 (the venue bundle). Your three-venue worksheet is the input."},
    {"id": "intuition", "title": "The intuition first", "body": ["A review model is an answer to two design questions: who sees the author's identity, and whether the exchange is public. From those two answers most consequences follow:", {"ul": ["Single-blind (reviewer anonymous): the traditional journal model — reviewers speak freely, but status bias leaks in.", "Double-blind: author identity hidden from reviewers; method fields fight identity bias, at the cost of authors having to write anonymized self-citations.", "Open review (reports published with names): reviewers become accountable and kinder, reports become citable artifacts — but some decline to review at all.", "Editorial-only / registered: the gate moves to the plan (Day 7's registered report) — acceptance before results, which kills publication bias at that venue.", "Preprint + community: no gate; the check happens after publication, in citations and replications. Speed maximal, filtering minimal."]}]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Continue Day 8's heuristic example. Under double-blind, the reviewers judge the evaluation section hardest — they cannot discount (or credit) the authors' identity, so the benchmark tables carry everything. Under open review at a methods venue, you would get a public report whose objections future readers can weigh. Under a registered-report venue, the whole question 'does the heuristic beat baseline X on data Y' would have been accepted in advance — your job is only to report it honestly, whatever the direction. Same paper, three different drafts: knowing the model changes what you write."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Reviewers are neutral judges. They are busy researchers with incentives and moods; double-blind exists precisely because identity leaks, and open review exists precisely because anonymity misbehaves.", "More reviewer rounds = better paper. Each round adds noise as well as signal; at some point you are polishing to the reviewers' taste, not the science.", "A preprint is a publication. It is a timestamped claim with no gatekeeping; venues treat it variously — check each venue's policy before assuming."]},
    {"id": "practice", "title": "Hands-on · read two venues' review pages", "body": "From your Day-8 shortlist, open two venues' own review-policy pages. For each, record: blind model, number of rounds typical, reviewer count, whether reports are published, and the venue's stated scope sentence. Then write one prediction: 'under this model, the part of my paper most likely to be contested is …, because …'. The prediction is the deliverable — you will check it against the actual reviews later."}
  ],
  "assessment": {
    "criterion": "review-model mechanics, 3 of 4",
    "pass_score": 3, "key": ["b", "a", "d", "c"],
    "questions": [
      {"q": "Double-blind review primarily exists to…", "opts": ["protect reviewers from authors", "suppress identity bias in judgment", "make review faster", "hide funding sources"]},
      {"q": "In a registered report, acceptance happens…", "opts": ["before data collection, on the plan", "after two full review rounds", "only post-publication", "by community citation"]},
      {"q": "A reviewer's report becomes a citable public artifact under…", "opts": ["single-blind", "double-blind", "editorial screening", "open review"]},
      {"q": "A preprint's gatekeeping is…", "opts": ["the same as a journal's", "stricter, being first", "none — the check is post-publication", "editorial-only"]}
    ]
  },
  "deliverable": {
    "title": "review-model map + contestation prediction",
    "desc": "For two venues: model facts from their own pages, plus your written prediction of what will be contested and why.",
    "prompt": "review-model map and prediction",
    "feeds": "Day 10 completes the publishing-contract picture."
  },
  "skills": [
    {"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "use": "reviewer-behavior guidance and cover-letter calibration to the model"},
    {"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "use": "pre-empting the contestations this lesson teaches you to predict"}
  ],
  "refs": [
    {"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "editors' and reviewers' perspectives on review", "type": "Library shelf"},
    {"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy skill", "role": "venue matrix", "type": "ARES skill"}
  ]
})

lessons.append({
  "day": 10, "id": "day-10", "title": "Preprints, open access, and the publishing contract",
  "group": "paper-types-venues", "group_name": "Paper Types and Venues",
  "difficulty": "beginner", "duration_minutes": 40,
  "objective": "decide your access model and rights before submission — not after acceptance",
  "review_date": "2026-12-16", "version": "1.0.0",
  "content_status": "mission-spec-original",
  "prerequisites": ["day-09"], "next_title": "Search tools and databases (Find and Read)",
  "sections": [
    {"id": "why", "title": "Why this matters", "body": "The contract you sign at submission decides who can read your work, who can build on it, and what you may do with your own figures and text — for decades. It is negotiable almost only before acceptance. Yet most researchers sign it unread. This is the one day where an hour of reading genuinely outperforms a month of writing."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 7–9. This closes the Paper Types and Venues group."},
    {"id": "intuition", "title": "The intuition first", "body": ["Three independent dials, often confused as one:", {"ul": ["Peer-review gate: does a version exist that passed formal review? (preprints: no; journals: yes)", "Reader access: can anyone read the version of record? (toll access: no; open access: yes — gold/green/hybrid differ in who pays which layer)", "Re-use rights: what may others do with it? (the license: CC-BY allows remix; all-rights-reserved does not, regardless of access)"]}, "A paper can sit anywhere on each dial independently: a green-OA preprint of a paywalled article, an OA article under a restrictive license, a diamond venue where neither author nor reader pays."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The heuristic example, third draft. Options: (a) submit to a toll-access journal with a 24-month embargo and green deposit allowed — the preprint is citable from day one, but the version of record sits behind the wall for two years; (b) a hybrid journal with an APC — version of record open immediately, license CC-BY at extra negotiation; (c) a diamond OA venue — nobody pays, but a narrower audience. For a niche method, audience (c) fits; for the citation half-life of the result, (a)'s preprint does most of the work anyway. The worksheet makes the trade explicit: speed of access, breadth, cost, rights."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Open access means peer-reviewed. Access and gatekeeping are independent dials — a preprint is open and unrefereed.", "You lose copyright by publishing OA. You retain copyright under most OA licenses; you grant specific permissions, not ownership.", "The APC is the only cost. Green OA costs zero; diamond costs zero; hybrid APCs are often avoidable by checking institutional agreements before submitting."]},
    {"id": "practice", "title": "Hands-on · the access plan", "body": "For your contribution: decide the preprint plan (when, where, what license), the target's access model from its own pages, and your self-archiving rights under its policy. Write the three-dial position as one sentence: gate / access / rights. That sentence plus the preprint plan is the deliverable."}
  ],
  "assessment": {
    "criterion": "the three-dial separation, 3 of 4",
    "pass_score": 3, "key": ["c", "b", "b", "d"],
    "questions": [
      {"q": "A preprint differs from the version of record mainly by…", "opts": ["price", "the peer-review gate", "author rights", "file format"]},
      {"q": "Green open access means…", "opts": ["the author pays an APC", "depositing an accepted version in an open repository, often after an embargo", "the publisher pays everything", "CC-BY licensing only"]},
      {"q": "CC-BY primarily governs…", "opts": ["who reviewed it", "re-use permissions others get", "where it is indexed", "the embargo length"]},
      {"q": "Under a typical all-rights-reserved toll-access article, another researcher may NOT…", "opts": ["read it via a library", "quote a short passage with citation", "remix a figure into a new CC-BY work without permission", "cite it"]}
    ]
  },
  "deliverable": {
    "title": "access plan (preprint + target + self-archive rights)",
    "desc": "One sentence: gate/access/rights position, plus the preprint plan.",
    "prompt": "three-dial access plan",
    "feeds": "Group 3 (Find and Read) starts: others' papers become your raw material."
  },
  "skills": [
    {"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "use": "venue terms; the access dials are part of its matrix"},
    {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "licensing and disclosure discipline for the plan"}
  ],
  "refs": [
    {"path": "research_paper_writing/06_TOOLS/README.md", "name": "Tools shelf", "role": "reference managers and submission tooling profiles", "type": "Library shelf"},
    {"path": "research_paper_writing/00_GETTING_STARTED/README.md", "name": "Getting-started shelf", "role": "publication-process onboarding materials", "type": "Library shelf"}
  ]
})

os.makedirs("research_academy/curriculum/lessons", exist_ok=True)
for rec in lessons:
    p = f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json"
    json.dump(rec, open(p, "w"), indent=2, ensure_ascii=False)
    print("wrote", p)
