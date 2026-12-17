#!/usr/bin/env python3
"""Lesson records for Group 3 — Find and Read (Days 11-15)."""
import json, os

G = "find-read"; GN = "Find and Read"

def L(day, title, objective, prereq, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": G, "group_name": GN,
            "difficulty": "beginner", "duration_minutes": mins, "objective": objective,
            "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
            "prerequisites": prereq, "next_title": nxt, "sections": sections,
            "assessment": assessment, "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(11, "Search tools and databases", "build a real literature search: databases, operators, and a search you can defend",
  ["day-10"], "How to read a paper without drowning", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Day 10's three dials made other people's papers your raw material. This day is how you find them. The difference between a beginner and a researcher is not reading speed — it is retrieval quality: the papers that matter, found in an hour, with a query you can show someone else and defend."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 1–10. Your research question from Day 1 drives the search."},
    {"id": "intuition", "title": "The intuition first", "body": ["Different databases index different worlds, so the database choice is the first scope decision:", {"ul": ["Multidisciplinary abstracts: Scopus/Web-of-Science-style — broad coverage, subscription access, strong citation graph.", "Life-sciences: PubMed-style — free, MeSH-controlled vocabulary, clinical filters.", "Preprints: arXiv/bioRxiv-style — newest claims, no gate (Day 9's preprint dial).", "Scholar mirrors: Google-Scholar-style — broad and free, noisy, metrics you must treat skeptically.", "Domain databases: PsyINFO, ERIC, IEEE Xplore — controlled vocabularies your field actually uses."]} , "Search is iteration: keywords -> results -> their titles/MeSH terms -> better keywords. The library's tools shelf (Elicit, Consensus, Connected Papers, Inciteful, ResearchRabbit, Scite) accelerates exactly this loop — but the operator vocabulary (AND/OR, phrase quotes, field tags, filters) is what makes the loop yours."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Take the Day-1 question 'does AI-generated text inflate survey responses, compared to human-written, among online-panel participants?' Round 1 keyword search returns 2,000 hits. Round 2: phrases and field tags — the databases' subject headings for surveys and for AI-generated text, AND-joined, date-filtered — returns 120. Round 3: backward search (citations in the 30 most relevant) and forward search (who cites the 5 seminal ones) adds 40. Total ~160, coverage defensible. The deliverable is that audit trail: three rounds, each query recorded."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["One database is enough. Coverage overlap between the majors is surprisingly partial; systematic work searches at least two.", "More hits means better search. The opposite: precision is the metric. A defensible search prunes; it does not accumulate.", "The first page of results is the field. Ranking reflects popularity and recency, not relevance to YOUR question — which is why the citation-graph tools exist (forward/backward search), not just keyword search."]},
    {"id": "practice", "title": "Hands-on · the three-round search", "body": "Run your own three rounds for your Day-1 question: keywords, then controlled vocabulary + filters, then backward/forward on the most relevant. Record every query string and hit count. The audit trail is the deliverable — a search someone else could rerun and reproduce your 160 (or your number)."}
  ],
  {"criterion": "search mechanics and iteration logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "The first scope decision in a literature search is…", "opts": ["keyword choice", "database choice", "date filter", "citation tracking"]},
     {"q": "A search that returns 2,000 hits should next be…", "opts": ["narrowed with controlled vocabulary, phrases, and filters", "read in full, in order", "exported as the final corpus", "searched with fewer operators"]},
     {"q": "Backward search means…", "opts": ["searching newer papers first", "following citations OUT of the found papers to older ones", "citation tracking from newer papers IN", "removing irrelevant hits"]},
     {"q": "Why run the same query on a second database?", "opts": ["faster results", "coverage overlap between majors is partial", "the first may be wrong", "different PDFs of the same paper"]}
   ]},
  {"title": "a three-round search audit trail", "desc": "Every query string, hit count per round, and the final corpus size — reproducible by another person.",
   "prompt": "search audit trail", "feeds": "Day 12 teaches triaging what you found."},
  [{"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "systematic search protocol — the three-round discipline in production form"},
   {"path": "research_paper_writing/06_TOOLS/README.md", "name": "Tools shelf", "use": "the literature-AI stack profiles with verified pricing"}],
  [{"path": "research_paper_writing/06_TOOLS/README.md", "name": "Tools shelf", "role": "literature tool profiles", "type": "Library shelf"},
   {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "role": "search protocol", "type": "ARES skill"}]),

L(12, "How to read a paper without drowning", "triage papers by depth (skim / read / deep-read) and extract exactly what you need",
  ["day-11"], "Structured paper notes", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "A researcher reads hundreds of papers a year and cannot read them all fully — nor should they. Triage is a skill: deciding in 90 seconds whether a paper deserves a skim, a read, or a deep read, and extracting from each depth exactly what the next decision needs. Beginners drown not because they read slowly but because they read everything at full depth and retain nothing."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 11's search corpus — you need a pile of papers to triage."},
    {"id": "intuition", "title": "The intuition first", "body": ["Three depths, three jobs:", {"ul": ["Skim (2 minutes): title, abstract, figures+captions, conclusions. Job: decide if it enters the corpus and at what depth. Extract: the one-sentence claim.", "Read (20 minutes): plus introduction's contribution statement, methods design, results tables. Job: know what they did and found well enough to cite honestly. Extract: claim, design, key numbers.", "Deep read (2 hours): the full argument chain, statistics, limitations, supplement. Job: when you will build on, replicate, or contest it. Extract: everything, into a structured note."]}]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "A 160-paper corpus cannot be read. Triage: 90-second skims on all 160 -> 60 enter (claim sentences written). 20-minute reads on the 25 that touch the design space -> claim/design/numbers. Deep reads on the 5 you will build on -> structured notes. Total honest time: about two weeks part-time, not a year. The extraction discipline is what makes it survivable: at skim depth you may only write the claim sentence — never a judgement you cannot support."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Reading linearly, first word to last. Researchers read in passes: claims first, evidence second, methods only when needed.", "Highlighting is note-taking. A highlight is a bookmark; a note is an extraction in your own words with the page number. Only the second survives a month.", "You must understand everything in a paper. Deep-read only what your next decision needs; the rest is reference material."]},
    {"id": "practice", "title": "Hands-on · triage ten papers", "body": "From your Day-11 corpus, take ten: give each a 90-second skim and sort into skim/read/deep with the one-sentence claim written for all ten. Then do one 20-minute read and one deep read, filling the extraction template for each depth. The triaged pile + extractions is the deliverable."}
  ],
  {"criterion": "triage and extraction logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "The 90-second skim's job is to…", "opts": ["understand the statistics", "decide the depth and extract the claim sentence", "write the full note", "find the limitations"]},
     {"q": "A deep read is warranted when you will…", "opts": ["cite it once", "build on, replicate, or contest it", "disagree with the title", "review it for a journal"]},
     {"q": "The extraction at read depth includes…", "opts": ["full methods transcription", "claim, design, key numbers", "the supplement's tables", "the acknowledgments"]},
     {"q": "Highlighting fails as note-taking because…", "opts": ["it damages the PDF", "it is a bookmark, not an extraction in your own words", "it is too slow", "colors are arbitrary"]}
   ]},
  {"title": "triaged corpus + extraction notes", "desc": "Ten papers sorted by depth with claim sentences, plus one read-depth and one deep-read extraction.",
   "prompt": "triage + extractions", "feeds": "Day 13 turns extractions into structured notes."},
  [{"path": "research_paper_writing/02_VIDEO_COURSES/README.md", "name": "Video-course notes", "use": "channel-by-channel reading technique notes (introduction, methods, results)"},
   {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "reading-pass discipline"}],
  [{"path": "research_paper_writing/02_VIDEO_COURSES/README.md", "name": "Video-course shelf", "role": "reading-technique notes", "type": "Library shelf"},
   {"path": "research_paper_writing/07_SECTION_GUIDES/README.md", "name": "Section guides", "role": "what each paper section is FOR", "type": "Library shelf"}]),

L(13, "Structured paper notes", "capture papers in structured notes that synthesize instead of summarize",
  ["day-12"], "Reading matrices", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Six months into a project you will not remember why you saved a paper. A structured note is retrieval insurance: claim, method, evidence, limitation, relation to my question — each in its own field, each one sentence. Fifty structured notes become a research asset; fifty PDFs in a folder become archaeology."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 12's extractions — the raw material for the notes."},
    {"id": "intuition", "title": "The intuition first", "body": ["One note per paper, five fields, no prose:", {"ul": ["Claim: what the paper says it found, one sentence, their words.", "Method: design + sample + analysis in one sentence.", "Evidence: the key numbers with uncertainty, if stated.", "Limitation: what the authors admit + what you noticed.", "Relation: how it bears on MY question — supports, contradicts, extends, or measures."]}, "The Relation field is the synthesis seed: when ten notes all say 'measures X but not Y', you have found a gap without ever writing a summary paragraph."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Ten notes on the heuristic-evaluation corpus, Relation fields tallied: six 'measures detection accuracy on benchmarks', three 'measures human judgment', zero 'measures downstream survey contamination' — which is exactly the Day-4 gap. The gap surfaced from a column tally, not from reading harder. That is the punchline: structured notes make gaps visible mechanically."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Notes must be summaries. Summaries reproduce the paper; notes answer your question's needs — different documents entirely.", "More detail is better. The five fields at one sentence each are the constraint that forces synthesis; a two-page note is a filing failure.", "Notes are for others. They are for your future self, who has forgotten everything and is on a deadline."]},
    {"id": "practice", "title": "Hands-on · ten structured notes", "desc": "", "body": "Convert Day 12's ten extractions into five-field notes. Then tally the Relation field across all ten and write the one-sentence observation it produces. The notes + the tally sentence are the deliverable."}
  ],
  {"criterion": "structured-note discipline, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "The Relation field exists to…", "opts": ["cite properly", "connect the paper to YOUR question's needs", "record the journal", "summarize the abstract"]},
     {"q": "A gap surfaces from structured notes most directly via…", "opts": ["reading them twice", "tallying the Relation field across notes", "better highlighting", "longer summaries"]},
     {"q": "The one-sentence-per-field constraint forces…", "opts": ["synthesis over reproduction", "faster reading", "shorter papers", "fewer citations"]},
     {"q": "Structured notes primarily serve…", "opts": ["reviewers", "your future self on a deadline", "the library", "the authors"]}
   ]},
  {"title": "ten structured notes + relation tally", "desc": "Five-field notes for ten papers plus the one-sentence observation the tally produces.",
   "prompt": "structured notes + tally", "feeds": "Day 14 aggregates them into a reading matrix."},
  [{"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "the note schema and synthesis discipline"},
   {"path": "skills/09_citation_mastery/SKILL.md", "name": "Citation Mastery", "use": "provenance discipline for claims you extracted"}],
  [{"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "role": "note schema", "type": "ARES skill"},
   {"path": "research_paper_writing/03_BOOKS/README.md", "name": "Books shelf", "role": "writing-craft volumes incl. note practice", "type": "Library shelf"}]),
]

os.makedirs("research_academy/curriculum/lessons", exist_ok=True)
for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json")
