#!/usr/bin/env python3
"""Lesson records for Days 14-15 (Find and Read group close)."""
import json, os

GN = "Find and Read"

lessons = [{
  "day": 14, "id": "day-14", "title": "Reading matrices: seeing the field as a table",
  "group": "find-read", "group_name": GN, "difficulty": "beginner", "duration_minutes": 40,
  "objective": "aggregate structured notes into a matrix that shows what is known and what is missing",
  "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
  "prerequisites": ["day-13"], "next_title": "Reading critically: what to believe and why",
  "sections": [
    {"id": "why", "title": "Why this matters", "body": "Fifty structured notes are a pile; a reading matrix is a picture. The matrix — studies as rows, dimensions as columns (population, method, measure, finding) — is the tool that turns 'I read a lot' into 'here is the design space and its empty cells'. Reviewers ask for exactly this table; the gap argument (Day 16, next group) is built on it."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 13's structured notes — the matrix's raw material."},
    {"id": "intuition", "title": "The intuition first", "body": ["Columns come from your question's anatomy, not the papers':", {"ul": ["population: who/what was studied", "comparison: what was contrasted", "measure: what was the outcome metric", "method: how was it studied (design)", "finding: the direction and size", "certainty: what the authors vouch for"]}, "Once notes sit in the matrix, three patterns pop mechanically: clusters (cells with many studies — settled zones), scattered designs (same question, incompatible measures — the comparison problem), and empty cells (dimensions nobody combined — candidate gaps). Empty cells are only candidate gaps: some are empty because they are impossible or pointless, which Day 16 will test."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The heuristic corpus in a matrix: 6 rows measure detection accuracy x benchmark datasets; 3 rows measure human-vs-AI judgment; the column 'downstream survey contamination' is empty across all 9 — but so is 'replication of any row'. Two empties, different worth: the first is the Day-4 candidate gap; the second is a methodological hole someone should fill regardless. The matrix does not judge the cells' worth; it just refuses to let you not see them."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["A matrix is busywork before writing. It IS the review's skeleton — writing the review is mostly narrating the matrix's patterns.", "Every column must be filled from the abstract. Abstracts routinely omit the measure or the sample — filling those cells requires the read-depth extraction from Day 12, and an honest 'unstated' cell is a finding about reporting quality.", "Empty cells equal novelty. They are candidates; Day 16's gap test (does a reason exist for the emptiness?) sorts the possible from the pointless."]},
    {"id": "practice", "title": "Hands-on · build your matrix", "body": "Turn your Day-13 notes into a matrix with the six columns above (add one question-specific column). Mark each cell filled/stated-empty/unstated. Then write three sentences: one per pattern (cluster, comparison problem, empty cells). The matrix + three sentences is the deliverable."}
  ],
  "assessment": {"criterion": "matrix reading, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
    "questions": [
      {"q": "Matrix columns come from…", "opts": ["each paper's section headings", "your question's anatomy (population, comparison, measure…)", "the database's fields", "the venue's template"]},
      {"q": "An empty matrix cell is…", "opts": ["a proven gap", "a candidate gap until a reason-for-emptiness test", "an error in the matrix", "proof of novelty"]},
      {"q": "Scattered designs across the same question usually signal…", "opts": ["bad searching", "the comparison problem — incompatible measures", "too few papers", "a mature literature"]},
      {"q": "An honest 'unstated' cell represents…", "opts": ["your failure to read", "a finding about the paper's reporting quality", "a typo", "an irrelevant study"]}
    ]},
  "deliverable": {"title": "reading matrix + three pattern sentences", "desc": "The six-plus-one-column matrix over your notes, with cluster/comparison/empty pattern sentences.",
    "prompt": "matrix + patterns", "feeds": "Day 15 adds the critical eye before the gap group."},
  "skills": [
    {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "the synthesis table and consensus mapping"},
    {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "effect-size architecture for the finding column"}
  ],
  "refs": [
    {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "role": "matrix discipline", "type": "ARES skill"},
    {"path": "research_paper_writing/07_SECTION_GUIDES/README.md", "name": "Section guides", "role": "how review sections are built", "type": "Library shelf"}
  ]
},
{
  "day": 15, "id": "day-15", "title": "Reading critically: what to believe and why",
  "group": "find-read", "group_name": GN, "difficulty": "beginner", "duration_minutes": 45,
  "objective": "grade a paper's credibility by its evidence chain, not its venue",
  "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
  "prerequisites": ["day-14"], "next_title": "Turning literature into research questions (Literature and Questions)",
  "sections": [
    {"id": "why", "title": "Why this matters", "body": "Everything before this day was finding and organizing claims. This day is deciding which of them to believe — the reader's half of the scientific method. The mission's hierarchy applies to reading too: verify before extend. A paper in a glittering venue with a broken evidence chain is a rumor; an unglamorous paper with a sound chain is a brick you can build on."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 11–14. This closes the Find and Read group."},
    {"id": "intuition", "title": "The intuition first", "body": ["Interrogate any claim through five questions, in order:", {"ul": ["What was compared? (the actual contrast — not the headline's implication)", "What was the sample? (n, recruitment, and who is missing from it)", "What was measured, and was the measure validated? (the instrument and its history)", "What analysis — and was it pre-committed? (Day 5's honesty rules, applied as a reader)", "What does the certainty language claim? ('suggests', 'shows', 'demonstrates' are different contracts)"]}, "The output is a credibility grade you can defend in a sentence: strong / conditional / weak, plus the one link in the chain that decided it. Venue prestige appears nowhere in the five questions — deliberately."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Grade two rows of the matrix example: Paper A (large benchmark, pre-registered analysis, states its own limitations with uncertainty) — strong, because the chain has no missing links even though the venue is modest. Paper B (glamorous venue, n unstated, 'demonstrates' in the abstract for an in-vitro effect) — weak, decided by the certainty-language breach: 'demonstrates' is a contract the evidence does not sign. Same matrix, very different building material."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Good venue = good paper. Venue gates average quality upward; individual papers still carry their own chains.", "A critique must find something. An honest grade of 'strong, no reservations' is a legitimate result — inventing objections is false skepticism, the reader-side version of fabricated findings.", "Sample size is the credibility question. It is one link; a clean small-n design with a pre-committed analysis often outscores a sloppy large-n one."]},
    {"id": "practice", "title": "Hands-on · grade three papers", "body": "From your matrix, pick three papers spanning your credibility intuition (one you trust, one you doubt, one in between). Run the five questions on each, write the grade + the deciding link. Compare your after-grade with your before-intuition — where they differ, the five questions just taught you something. The three graded chains are the deliverable."}
  ],
  "assessment": {"criterion": "credibility grading by evidence chain, 3 of 4", "pass_score": 3, "key": ["b", "d", "a", "c"],
    "questions": [
      {"q": "Credibility grading here is driven by…", "opts": ["venue prestige", "the evidence chain's five questions", "citation count", "author fame"]},
      {"q": "'Demonstrates' in an abstract for an in-vitro effect is…", "opts": ["fine if the venue is good", "a certainty-language breach — a contract the evidence does not sign", "always wrong wording", "required by journals"]},
      {"q": "A clean small-n pre-committed design vs a sloppy large-n one — graded by the chain, the…", "opts": ["large-n wins automatically", "clean small-n can outscore it", "both fail always", "n is irrelevant entirely"]},
      {"q": "The five questions deliberately exclude…", "opts": ["the sample", "the analysis", "venue prestige", "the measure"]}
    ]},
  "deliverable": {"title": "three credibility chains with grades", "desc": "Five-question chains and strong/conditional/weak grades for three papers, each with its deciding link.",
    "prompt": "three graded chains", "feeds": "The Literature and Questions group (Day 16) starts: gap-finding from your graded matrix."},
  "skills": [
    {"path": "skills/09_citation_mastery/SKILL.md", "name": "Citation Mastery", "use": "claim-to-evidence mapping and balance audits — the reader-side of this day"},
    {"path": "skills/02_literature_command/SKILL.md", "name": "Literature Command", "use": "consensus mapping from graded claims"}
  ],
  "refs": [
    {"path": "skills/09_citation_mastery/SKILL.md", "name": "Citation Mastery", "role": "claim-evidence discipline", "type": "ARES skill"},
    {"path": "research_paper_writing/09_SOURCE_VERIFICATION/README.md", "name": "Source-verification shelf", "role": "the provenance discipline this day teaches", "type": "Library shelf"}
  ]
}]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json")
