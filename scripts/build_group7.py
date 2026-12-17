#!/usr/bin/env python3
"""Lesson records for Group 7 — Publish and Revise (Days 31-37), part 1."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "publish-revise",
            "group_name": "Publish and Revise", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(31, "Cover letters and submission mechanics", "submit: the cover letter, the checklist, and the mechanics that prevent avoidable desk outcomes",
  "Understanding peer review", 35,
  [
    {"id": "why", "title": "Why this matters", "body": "A desk rejection is the cheapest possible rejection — no review, one editor's decision, often a scope or checklist mismatch you could have prevented. The cover letter is the one document written directly to the editor: it states fit, novelty, and integrity — in five sentences, not marketing prose. This day is the mechanical craft that keeps your paper out of the avoidable-rejection pile."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 30's complete manuscript skeleton. The Publish and Revise group opens here."},
    {"id": "intuition", "title": "The intuition first", "body": ["The cover letter's four sentences (plus the mechanics):", {"ul": ["What you submit: genre + title + core finding in one sentence (Day 30's sentence five).", "Why here: the fit argument — the venue's stated scope and audience (Day 8's worksheet), quoted back at them.", "Why it matters: the contribution's three legs in one sentence (Day 16).", "Integrity statements: originality, no concurrent submission, and any disclosures (Day 6's discipline)."]}, "Mechanics that end desk-rejections: the venue's submission checklist read literally (reference style, word limits, figure formats), the suggested reviewers with stated non-conflict reasons, and data-availability statements matching Day 5's discipline."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination cover letter, four sentences: 'We submit the research article ' + chr(34) + 'AI-generated responses change item-level conclusions in panel surveys' + chr(34) + ', reporting a 0.14-unit shift (95% CI [0.09, 0.19]) across standard instruments. (what) The study addresses the decision-relevance question your journal's survey-methods scope explicitly names. (why here — quote their scope sentence) No existing study measures conclusion-level contamination — a gap documented in our Day-16-style search trail, available in the supplement. (why it matters) All data are panel-purchased with agreements attached; no concurrent submission. (integrity)' Four sentences. No adjectives."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["The cover letter sells. It states. Editors read claims they can check in ninety seconds; marketing prose reads as inexperience.", "Checklists are bureaucratic. They are the editor's triage instrument; failing one means your paper never reaches the people who could say yes.", "Suggested reviewers are politics. They are fit information — name them with stated reasons and declared non-conflicts, and they help the editor do their actual job."]},
    {"id": "practice", "title": "Hands-on · the four-sentence letter", "body": "Write your cover letter's four sentences, with the venue's scope sentence quoted verbatim as the fit anchor. Then the mechanics pass: the venue's submission checklist, item by item, with the one you would have missed named. The letter + checked checklist is the deliverable."}
  ],
  {"criterion": "submission mechanics, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "A desk rejection is typically…", "opts": ["a full review outcome", "an editor's pre-review decision, often on scope/checklist", "a funding failure", "the reviewer's first vote"]},
     {"q": "The cover letter's job is to…", "opts": ["sell the paper", "state fit, novelty, and integrity in a few sentences", "summarize the literature", "list the references"]},
     {"q": "The fit argument is anchored by…", "opts": ["your enthusiasm", "the venue's own stated scope sentence, quoted", "the impact factor", "the editor's prior work"]},
     {"q": "A data-availability statement should…", "opts": ["be vague", "match the Day-5 reproducibility discipline", "omit for proprietary data silently", "promise future release"]}
   ]},
  {"title": "four-sentence cover letter + checked checklist", "desc": "The letter with quoted scope anchor, plus the venue checklist pass with the would-have-missed item named.",
   "prompt": "cover letter + checklist", "feeds": "Day 32 reads the review process from inside."},
  [{"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "use": "cover-letter and venue-fit discipline — the production form"},
   {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "the integrity statements"}],
  [{"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "role": "submission craft", "type": "ARES skill"},
   {"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "editors' perspectives on submissions", "type": "Library shelf"}]),

L(32, "Understanding peer review", "read the review process as a system: who decides what, and when",
  "Responding to reviewers", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Peer review is not a quality oracle — it is a social process with known failure modes (Day 9's review models) and known reading patterns. A researcher who knows the process — what the editor does with the reports, what a 'major revisions' decision actually means, what reviewers are asked to score — experiences the same reviews with less damage and uses them better. The system is legible; this day reads it."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 31's submission (the process starts where submission ends)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The decision pipeline:", {"ul": ["Editor-in-chief / managing editor: scope + checklist triage — the desk (Day 31).", "Associate editor: picks reviewers, weighs their reports, writes the decision letter — the person your response actually persuades.", "Reviewers (2-4): score against criteria — novelty, soundness, clarity, relevance — with wildly different investment levels.", "The decision vocabulary: accept (rare), minor revisions (numbers and prose — a win), major revisions (another full round, still alive), reject-and-resubmit (a new submission with history), reject (dead at this venue)."]}, "What reports are NOT: consensus statements. They are individual documents, often mutually contradictory — the editor knows this, and 'reviewers disagree' usually means the AE weighs the disagreement themselves."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "A major-revisions letter arrives on the contamination paper: Reviewer 1 (methodologist, invested) demands frame-bias quantification; Reviewer 2 (brief) doubts novelty; Reviewer 3 (careful) fixes a statistics error in your CI computation. Reading the system: R1's demand is a real improvement (Day 22's frame audit, deepened); R2's doubt is addressed by pointing at the Day-16 trail, not by new experiments; R3 is right and you fix it with thanks. The response letter's structure (Day 33) sorts these by type — not by reviewer."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Reviewers decide. The editor decides; reviewers inform — the AE reads the reports against each other and against the journal's needs.", "'Major revisions' is a polite rejection. It is an invitation with a cost: most major-revision papers that address reviews seriously are accepted at that venue.", "A hostile review is a personal judgment. Tone correlates with reviewer fatigue and anonymity model (Day 9), not with your worth; the content is all that transfers."]},
    {"id": "practice", "title": "Hands-on · annotate a decision letter", "body": "Take any decision letter you can access (or the mentorship shelf's examples): for each comment, tag it — methodological demand / novelty doubt / correctness fix / scope question / tone noise. Then rank: which tags drive the next revision, which get a pointed reply, which get an editor note. The tagged letter is the deliverable — Day 33's response is built from exactly these tags."}
  ],
  {"criterion": "review-system literacy, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "The decision is made by…", "opts": ["the reviewers by vote", "the editor, informed by the reports", "the impact factor", "the publisher"]},
     {"q": "'Major revisions' means…", "opts": ["a polite rejection", "an invitation with a cost — another full round, still alive", "minor copyedits", "a new journal"]},
     {"q": "Mutually contradictory reports usually…", "opts": ["mean rejection", "mean the AE weighs the disagreement themselves", "require new experiments", "prove reviewer incompetence"]},
     {"q": "A reviewer's tone mostly signals…", "opts": ["your paper's worth", "reviewer investment and the anonymity model", "the venue's ranking", "your career prospects"]}
   ]},
  {"title": "the tagged decision letter", "desc": "Every comment tagged by type and ranked for the response's structure.",
   "prompt": "tagged letter", "feeds": "Day 33 writes the response."},
  [{"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "use": "reviewer-response mastery"},
   {"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "use": "pre-empting review-type objections before submission"}],
  [{"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "reviewers' and editors' perspectives", "type": "Library shelf"},
   {"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "role": "response craft", "type": "ARES skill"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
