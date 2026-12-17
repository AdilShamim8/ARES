#!/usr/bin/env python3
"""Days 29-30 — Write the Paper group close."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "write-paper",
            "group_name": "Write the Paper", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(29, "The discussion's contract", "interpret honestly: what it means, what it limits, what it opens",
  "The seven-sentence abstract", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The Discussion is where the paper finally gets to interpret — and where most papers lose their honesty: meaning creeps beyond evidence, limitations become a formulaic paragraph nobody reads, and the future-work section becomes a wish list. The discussion's contract: every interpretive claim traceable to a ledger row (Day 28), every limitation bound to a design choice (Days 21-24), every implication defensible in scope (Day 16's three legs, applied to your own claims)."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 28's swept ledger — interpretation interprets the ledger, nothing else."},
    {"id": "intuition", "title": "The intuition first", "body": ["Four moves, in order:", {"ul": ["Answer the question: did the hypothesis hold, at what magnitude, with what uncertainty — one paragraph mirroring the ledger's core row.", "Locate it: how it fits the settled/contested map from Day 19 — does it confirm a cluster, adjudicate a disagreement, or fill the gap exactly as proposed?", "Limit it: design-choice to limitation mapping — frame errors (Day 22), instrument ceilings (Day 23), power boundaries (Day 24), each named with its direction, not as boilerplate.", "Open it: what this evidence licenses next — the same three-leg test applied forward (matters/answerable/open) — a research agenda, not a wish list."]} , "The four moves are the funnel reversed: the paper ends where the next paper's introduction begins."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination discussion in four sentences (moves in order): 'AI-generated responses shifted item means by 0.14 units [0.09, 0.19] — the hypothesis held, with the effect's size bounded' / 'This adjudicates the contested detection-benchmark disagreement at the level that matters — conclusions — and fills the proposed gap' / 'Limits: panel frames over-recruit motivated responders (frame direction stated); kappa bounded label purity; the design detects item-level, not respondent-level, effects' / 'Next: whether conclusion-level contamination generalizes beyond panels — matters (methodologists act), answerable (field designs), open (Day-11 trail)'. Four sentences, four contracts."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Interpretation is where you finally get to speculate. The uncertainty hierarchy (Day 15's grade discipline) applies to your own prose: established / finding / interpretation / speculation, each labeled by its language.", "Limitations are the obligatory humility paragraph. A limitation unconnected to a design choice is a decoration; connected ones are the reader's map of where not to over-trust you.", "The discussion restates the introduction backwards. It answers the introduction — the four moves are new content (magnitude, location, bounds, openings), not a recap."]},
    {"id": "practice", "title": "Hands-on · the four-move draft", "body": "Write your Discussion's four moves, each traceable: the answer's numbers must exist in your ledger; the location must name the Day-19 station; each limitation must name its design choice and direction; each next-step must pass the three-leg test. The four-move draft is the deliverable."}
  ],
  {"criterion": "discussion-contract logic, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "Every interpretive claim must trace to…", "opts": ["a citation", "a ledger row (Day 28)", "the abstract", "the reviewer's expectations"]},
     {"q": "A real limitation names…", "opts": ["a design choice and its bias direction", "a generic apology", "the funding", "future technology"]},
     {"q": "The four moves are…", "opts": ["intro, methods, results, refs", "answer, locate, limit, open", "why, how, what, who", "stakes, settled, contested, gap"]},
     {"q": "The 'open it' move is a…", "opts": ["wish list", "research agenda — next studies passing the three-leg test", "funding pitch", "restatement of results"]}
   ]},
  {"title": "four-move discussion draft", "desc": "Answer/locate/limit/open — each sentence traceable to ledger, map, design choice, or three-leg test.",
   "prompt": "discussion draft", "feeds": "Day 30 compresses everything into the abstract."},
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "discussion-defense discipline"},
   {"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "use": "the pre-submission audit that checks this contract"}],
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "role": "discussion discipline", "type": "ARES skill"},
   {"path": "evaluators/CLARITY_ANALYZER.md", "name": "Clarity analyzer", "role": "clarity gate for the manuscript", "type": "ARES evaluator"}]),

L(30, "The seven-sentence abstract", "compress the whole paper into the document most people will actually read",
  "Submitting and peer review (Publish and Revise group)", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "For most of your eventual readers, the abstract IS the paper: indexing services show it alone, decisions are made on it, and meta-analyses extract from it. It is written last (Day 25's rule) because it compresses a finished argument, and it is the hardest text you will write — every word multiplies. The discipline: the abstract makes exactly the claims the ledger supports, at one-30th the size."},
    {"id": "prereq", "title": "Prerequisites", "body": "The finished drafts of Days 26-29 — the abstract compresses them."},
    {"id": "intuition", "title": "The intuition first", "body": ["Seven sentences, each with one job:", {"ul": ["1 Stakes: the real-world thing at risk (Day 26's station one).", "2 Gap: what is missing, compressed (Day 16's legs in one clause).", "3 Question/hypothesis: the Day-17/18 sentences, trimmed.", "4 Design: what you did, in one procedural sentence (Day 27's block one).", "5 Core finding: the ledger's central row, with uncertainty.", "6 Magnitude/limits: what bounds the finding's meaning (Day 29's limit move).", "7 Implication: what it opens, scoped (Day 29's open move)."]}, "No citation, no 'we believe', no claim the ledger does not carry — the abstract is read as the paper's guarantee, because it is."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination abstract, seven sentences (hypothetical, labeled as such): 'Survey-panel decisions steer policy and market research. (stakes) No study measures whether AI-generated responses change the conclusions surveys produce. (gap) We tested whether matched AI-generated and human responses change item-level conclusions on standard instruments. (question) Paired design: two commercial panels; adjudicated labels with quantified agreement; pre-registered analysis. (design) Item means shifted 0.14 units (95% CI [0.09, 0.19]), changing the direction of 12% of item-level conclusions. (finding) Effects are bounded by panel-frame coverage and label purity. (limits) Screening guidance should weigh conclusion-level, not just detection-level, contamination. (implication)' Seven sentences, one guarantee."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["The abstract is a teaser — withhold the result. A withheld result forces readers to fetch the paper to learn the one number that matters; disclosure is the norm and the ethical default.", "Adjectives strengthen abstracts. 'Groundbreaking' and 'comprehensive' are unverifiable claims the ledger cannot back — Day 15's certainty-language applies at maximum pressure here.", "Write it first as a plan. As a plan it is a promise; written last it is a record of what was found — the entire Day 5 discipline compressed into sequencing."]},
    {"id": "practice", "title": "Hands-on · the compression pass", "body": "Write your seven sentences, one per job. Then the honesty sweep: strike every word the ledger does not carry (adjectives, intensifiers, implications beyond Day 29's scoped one). Then the independence test: someone reading only the abstract should be able to state your question, design, and finding with uncertainty. The swept abstract is the deliverable — and with it, the Write the Paper group closes with a complete manuscript skeleton."}
  ],
  {"criterion": "abstract discipline, 3 of 4", "pass_score": 3, "key": ["b", "d", "a", "c"],
   "questions": [
     {"q": "The abstract is written last because…", "opts": ["venues require it", "it compresses a finished argument", "it is unimportant", "reviewers read it late"]},
     {"q": "'Groundbreaking' in an abstract is…", "opts": ["confident writing", "an unverifiable claim the ledger cannot back", "required for acceptance", "a hedge"]},
     {"q": "Sentence five carries…", "opts": ["the gap", "the core finding with uncertainty", "the limitations", "the citation list"]},
     {"q": "The independence test checks…", "opts": ["plagiarism", "whether an abstract-only reader can state question, design, finding", "funding conflicts", "word count"]}
   ]},
  {"title": "the swept abstract", "desc": "Seven one-job sentences passing the honesty sweep and the independence test.",
   "prompt": "seven-sentence abstract", "feeds": "The Publish and Revise group (Day 31) opens: submission, review, and the response."},
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "the seven-sentence abstract is its core discipline"},
   {"path": "skills/09_citation_mastery/SKILL.md", "name": "Citation Mastery", "use": "final reference sweep before submission"}],
  [{"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "role": "abstract discipline", "type": "ARES skill"},
   {"path": "research_paper_writing/THE_WRITING_ROADMAP.md", "name": "THE_WRITING_ROADMAP", "role": "abstract conventions with sources", "type": "Educational reference"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
