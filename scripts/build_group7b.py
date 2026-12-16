#!/usr/bin/env python3
"""Days 33-35 — Publish and Revise group (continued)."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "publish-revise",
            "group_name": "Publish and Revise", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(33, "Responding to reviewers", "write a response that addresses every point honestly — including disagreement",
  "Peer review ethics: reviewing others", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The response letter is the second paper you write for the same study — and the one that decides acceptance. Its discipline: every comment gets a response, responses are sorted by substance not by reviewer, changes are quoted with page/line numbers, and disagreement is allowed — stated respectfully with evidence, never dodged. Editors trust authors whose responses look like science; they reject authors whose responses look like evasion."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 32's tagged letter — the response is built from the tags."},
    {"id": "intuition", "title": "The intuition first", "body": ["Response-letter mechanics:", {"ul": ["Comment-response pairs: paste each comment (verbatim, numbered), then the response — reviewers see their words answered, not paraphrased into something answerable.", "The three response types: change (made, quoted with location), clarify (added, quoted), disagree (respectfully, with evidence — the reviewer may be wrong and saying so with reasons is legitimate).", "The summary table: first page, every comment one row — type, location, disposition. Editors triage responses by this table.", "Tone discipline: thank reviewers for content, never perform gratitude for noise — Day 32's tags (methodological demand / novelty doubt / correctness fix) each get their response type."]} , "The letter's hidden function: it demonstrates to the editor how you handle being wrong — the same integrity the Day-6 discipline built."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination response, three comment types from Day 32's example: R1's frame-bias demand -> change: 'We added the frame-bias quantification to Methods (p. 14, lines 3-18) and its direction to Limitations (p. 22).' R2's novelty doubt -> clarify: 'The gap's search trail is now supplement Table S1; it documents three-round coverage as Day-11-style audit.' R3's CI error -> change: 'Corrected — we thank the reviewer; the recomputation shifts no conclusions (Results p. 17).' And one respectful disagreement if it exists: 'We disagree that X is required, because [evidence]; we have noted this as a limitation instead (p. 22).'"},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Agree with everything to be accepted. Chronic agreement reads as weakness and produces worse papers; targeted disagreement with evidence is what editors trust — the journal-strategy skill's response mastery is built on it.", "Respond to reviewers one by one. Cluster by substance (Day 32's tags): the same demand from two reviewers gets one response, twice-pointed.", "Quotes of changes are optional. They are the letter's currency — the editor checks dispositions against them; unquoted claims of change are uncheckable."]},
    {"id": "practice", "title": "Hands-on · draft the response", "body": "From your tagged letter, write the response: summary table first, then each comment-response pair with its type (change/clarify/disagree), each change quoted with location. Where you disagree, write the evidence sentence. The response draft is the deliverable."}
  ],
  {"criterion": "response-letter discipline, 3 of 4", "pass_score": 3, "key": ["a", "c", "b", "d"],
   "questions": [
     {"q": "Every comment gets…", "opts": ["agreement", "a response — change, clarify, or evidence-backed disagreement", "a citation", "silence if rude"]},
     {"q": "Changes are quoted with…", "opts": ["no location", "page/line numbers — checkable currency", "the reviewer's name", "the abstract"]},
     {"q": "Respectful disagreement in a response letter is…", "opts": ["career suicide", "legitimate when stated with evidence", "only for senior authors", "never acceptable"]},
     {"q": "The summary table exists for…", "opts": ["length limits", "the editor's triage — every comment's disposition at a glance", "the reviewers' egos", "the publisher"]}
   ]},
  {"title": "the response draft", "desc": "Summary table + comment-response pairs with types, quoted changes, and evidenced disagreement.",
   "prompt": "response letter", "feeds": "Day 34 switches sides: you as reviewer."},
  [{"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "use": "reviewer-response mastery — this day's production form"},
   {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "conflict-of-interest and honesty discipline in responses"}],
  [{"path": "skills/07_journal_strategy/SKILL.md", "name": "Journal Strategy", "role": "response craft", "type": "ARES skill"},
   {"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "reviewers' and editors' perspectives", "type": "Library shelf"}]),

L(34, "Peer review ethics: reviewing others", "review as a responsibility: the report you would want to receive",
  "Post-publication: corrections, retractions, and the record", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "You will spend far more of your career receiving reviews than writing papers — and eventually writing them. Reviewing well is the field's quality infrastructure: it is also where you learn fastest (reading hostilely is the highest-resolution reading there is). The ethics are sharp: confidentiality, conflicts of interest, and the line between critique and sabotage — the same integrity discipline, now on the reviewer's side of the table."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 32 (the system you are joining); Day 15 (the evidence-chain eye you will apply)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The report's honest structure — the one you would want to receive:", {"ul": ["Summary first: what the paper claims, in your words — proves you read it; the author learns whether their argument lands.", "Major points: validity questions, ordered by severity — each tied to a specific location, each actionable.", "Minor points: line-level fixes, batched at the end.", "The recommendation is written for the editor, separately — the report's content is for the author; the two documents have different jobs."]} , "Ethics mechanics: decline on conflicts (the Day-6 discipline applied outward), maintain confidentiality (unpublished work is not yours to use or share), review the paper that was submitted — not the paper you wish had been written, and never the author you wish had written it."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "A good report's first paragraph on a hypothetical submission: 'This paper claims X, tested by design Y, finding Z with uncertainty W. The central question is whether W supports the claim as stated.' Then major points: '1. The frame (Methods p. 9) appears to exclude [population] — this bounds the claims; 2. The instrument's criterion evidence (p. 12) is cited but not described — the reader cannot weigh it…' — each tied to location, each actionable. What the report does NOT contain: your counter-research program, your identity opinion of the authors, or your unrelated standards. Review the submitted paper."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["A harsh report proves rigor. Severity and validity are independent — Day 32 showed tone is mostly noise; your severity budget should go to location-tied validity questions.", "Reviews are anonymous, so anything goes. The editor knows reviewer identities; anonymity moderates tone, it does not license it — and open review (Day 9) is ending the cover entirely.", "You must be an expert to review. You must be competent to review the design and statistics you see; expertise-in-formation reviewers are how the pipeline renews — and the report above is writable by a careful beginner."]},
    {"id": "practice", "title": "Hands-on · write a real report skeleton", "body": "Take any published paper (from your Day-11 corpus): write the summary-first report — claims in your words, two major points tied to locations, three minor points, and a separately-written one-line recommendation with its reasoning. The report skeleton is the deliverable — the mentorship shelf's review perspectives are the reference."}
  ],
  {"criterion": "review ethics and structure, 3 of 4", "pass_score": 3, "key": ["b", "d", "a", "c"],
   "questions": [
     {"q": "A report's first paragraph should…", "opts": ["state the paper's claims in the reviewer's words", "list errors", "recommend rejection", "summarize the field"]},
     {"q": "The report's content is written for…", "opts": ["the publisher", "the author — the recommendation separately serves the editor", "the public", "the funder"]},
     {"q": "Reviewing the paper 'you wish had been written' is…", "opts": ["thorough", "an ethics failure — review the submitted paper", "required for rigor", "the editor's job"]},
     {"q": "Confidentiality of unpublished work means…", "opts": ["citation allowed", "not using or sharing it — it is not yours", "sharing with co-authors is fine", "discussing anonymously is fine"]}
   ]},
  {"title": "a real report skeleton", "desc": "Summary-first report on a published paper, with located major and minor points and a separate recommendation.",
   "prompt": "review report", "feeds": "Day 35 handles what happens after publication."},
  [{"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "use": "the 11-dimension audit is the reviewer's instrument"},
   {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "conflict and confidentiality discipline"}],
  [{"path": "skills/06_quality_fortress/SKILL.md", "name": "Quality Fortress", "role": "conference-grade review discipline", "type": "ARES skill"},
   {"path": "research_paper_writing/05_MENTORSHIP/README.md", "name": "Mentorship shelf", "role": "reviewing perspectives", "type": "Library shelf"}]),

L(35, "Post-publication: corrections, retractions, and the record", "maintain a published paper: errata, corrections, and what the record owes",
  "Research data management and sharing", 35,
  [
    {"id": "why", "title": "Why this matters", "body": "Publication is not the end of the paper's life — it is the start of its accountability. Errors discovered post-publication (by you or by others) have a graduated vocabulary: erratum (publisher's transcription error), corrigendum (your error, small), correction notice (your error, substantive, with re-analysis), retraction (invalid — the paper leaves the citable record, with the retraction notice remaining). Knowing this ladder — and climbing it promptly — is the integrity discipline at its most public."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 34's review ethics (others reading your work hostilely is how errors surface)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The correction decision:", {"ul": ["Does the error change the result? No -> corrigendum (fix the record's spelling/labeling). Yes but re-analysis holds -> correction notice with the re-analysis. Yes and the conclusion no longer holds -> retraction — self-retraction before someone else forces it is the difference between integrity and scandal.", "Who found it matters not at all: a reader's email, a replicator's failure, your own re-check — the response is the same ladder, and speed is part of the ethics.", "The record's architecture: retracted papers stay online with the retraction notice attached — the record remembers everything; that is the point of the record."]} , "The mission's own hierarchy applies one last time: verify before extend, correct before defend — a retracted study cited as current is the record's failure mode."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Six months post-publication, you re-run the contamination analysis with a new release of the labeling adjudication and the CI shifts beyond your reported bound. The ladder: the result changes -> correction notice; you recompute, the direction holds, the magnitude updates -> you write the corrigendum/correction with the recomputation quoted, notify the editor, and (the modern discipline) post the updated analysis alongside the original on the preprint. The one unethical move: discovering it and hoping nobody notices — the field's trust machinery exists because most people, most of the time, climb the ladder on their own."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["A correction damages the career. Unaddressed errors damage the career; corrections are read as integrity evidence — the retraction notices that stain careers are the forced ones.", "Retracted papers vanish. They persist with the notice attached — the record remembers; pretending otherwise is citing-zombie-literature, a Day-15 grading failure.", "Silent post-publication edits fix small things. Version-of-record edits are publisher-gated for exactly this reason; your own silent fixes are invisible to the record — which makes them nothing."]},
    {"id": "practice", "title": "Hands-on · the correction protocol", "body": "For your manuscript-in-progress, write the post-publication protocol now: who monitors (you, when, on what trigger — new data releases, replication attempts), the ladder thresholds you will apply, and the contact chain (editor, preprint host). One paragraph, written before publication — the pre-commitment discipline (Day 5) extended past acceptance. The protocol is the deliverable."}
  ],
  {"criterion": "post-publication record logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "An error that changes the conclusion's validity calls for…", "opts": ["an erratum", "a correction notice or retraction, depending on re-analysis", "silence", "a new paper"]},
     {"q": "A self-retraction before being forced is…", "opts": ["career damage", "integrity evidence — the difference between correction and scandal", "rare and suspicious", "the editor's decision only"]},
     {"q": "Retracted papers, post-retraction…", "opts": ["vanish", "persist online with the notice attached — the record remembers", "become preprints", "transfer to the funder"]},
     {"q": "Silent post-publication edits by authors are…", "opts": ["fine for small things", "invisible to the record — they fix nothing", "the publisher's job", "allowed on preprints only"]}
   ]},
  {"title": "the correction protocol", "desc": "Monitoring triggers, ladder thresholds, contact chain — written before publication.",
   "prompt": "correction protocol", "feeds": "Day 36 moves to data stewardship."},
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "the record-integrity discipline"},
   {"path": "skills/10_impact_amplifier/SKILL.md", "name": "Impact Amplifier", "use": "communicating corrections without spin"}],
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "role": "record integrity", "type": "ARES skill"},
   {"path": "research_paper_writing/09_SOURCE_VERIFICATION/README.md", "name": "Source-verification shelf", "role": "the provenance discipline extended to the record", "type": "Library shelf"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
