#!/usr/bin/env python3
"""Days 36-37 — Publish and Revise group close."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "publish-revise",
            "group_name": "Publish and Revise", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(36, "Research data management and sharing", "steward your data: FAIR storage, licensing, and a sharing plan others can follow",
  "Open science and reproducibility", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Your data outlives your paper: it is what replicators, meta-analysts, and your future self inherit — or do not, when it dies on a laptop. Data management is decided at design time (Day 5's discipline), not at submission; and sharing is a contract — what you release, under what license, with what documentation — that either makes your study reproducible or decorative. The FAIR discipline (findable, accessible, interoperable, reusable) is the field's agreed minimum."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 23's instruments (what the data mean); Day 35's record discipline (what the record owes)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The data-sharing plan's four lines:", {"ul": ["Storage: where the data live after the laptop — repository with a persistent identifier, not a personal site; institutional or disciplinary repositories with access controls where consent requires them (Day 6).", "Documentation: a README a stranger could execute — variables, instruments (the Day-23 dossier), collection procedures (Day 27's methods), cleaning decisions, and the analysis code with seeds (the Laboratory's discipline).", "License: what others may do — an explicit open license for reuse, or a documented access-gated path where the data are sensitive; 'available on request' is a known failure mode.", "Timing: at publication (the norm) or embargoed with a stated end date — silent embargo is a Day-35-style record gap."]} , "FAIR is checkable: a dataset with a persistent identifier, a README, a license, and a code path is FAIR; each missing line is a named check failure, not vibes."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination study's data plan: purchased panel data — license permits deposit of derived tables, not raw responses (the license's actual terms, read); deposited: the paired item-level table, the labeling adjudication with kappa, the analysis script with its seed; README documents the exclusion flow (Day 27's flow table); access: open for derived tables, none for raw (purchase terms). Each line follows from a constraint already stated in the paper — the plan is the methods' promises, kept."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Data sharing means dumping raw files. Dumped raw data is the opposite of reusable — undocumented data is write-only; the README and code ARE the sharing.", "'Available upon request' is a plan. It is a plan for the data to vanish — the known failure mode the field has stopped accepting, and reviewers increasingly check it.", "Sensitive data cannot be shared. It can be FAIR: access-gated repositories with documented processes exist precisely for consent-bound data — FAIR's accessible means retrievable by stated terms, not open by default."]},
    {"id": "practice", "title": "Hands-on · the data plan", "body": "Write your study's four lines: repository choice (with its identifier type), the README's table of contents, the license decision with its constraint source, and the timing statement. Then the FAIR check: mark each of the four letters satisfied-or-not by your plan. The checked plan is the deliverable."}
  ],
  {"criterion": "data stewardship logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "FAIR's 'accessible' means…", "opts": ["open to everyone", "retrievable by stated, documented terms — access gates allowed", "free of charge", "in one repository only"]},
     {"q": "'Available upon request' is…", "opts": ["a plan", "a known vanishing failure mode", "required by venues", "the FAIR standard"]},
     {"q": "The documentation core of a shareable dataset is…", "opts": ["the license alone", "a README a stranger could execute + analysis code with seeds", "the paper itself", "the abstract"]},
     {"q": "Consent-bound data is best handled by…", "opts": ["dumping it anyway", "access-gated repositories with documented processes", "never sharing anything", "emailing requesters files"]}
   ]},
  {"title": "the checked data plan", "desc": "Four lines (storage/documentation/license/timing) with the FAIR check marked per letter.",
   "prompt": "data plan", "feeds": "Day 37 completes open-science practice."},
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "FAIR data-management plans — the production form"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "data provenance discipline"}],
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "role": "FAIR data management", "type": "ARES skill"},
   {"path": "research_paper_writing/09_SOURCE_VERIFICATION/README.md", "name": "Source-verification shelf", "role": "provenance discipline", "type": "Library shelf"}]),

L(37, "Open science and reproducibility", "practice the open-science stack: pre-registration, materials, code, and what reproducibility actually means",
  "Research careers and communities (Research Practice group)", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Reproducibility is the claim the whole course has been orbiting: analysis reproducible (same data + code -> same numbers — the Laboratory's discipline), results replicable (new data -> same direction — Day 5's distinction), and methods repeatable by a stranger (Day 27's test). Open science is the practice stack that makes the claim checkable rather than asserted: pre-registration, materials sharing, code release, and transparent correction. This day assembles the stack the 36 previous days each touched."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 5 (validity/honesty), 27 (stranger-test methods), 33-35 (the record), 36 (the data plan). This closes the Publish and Revise group."},
    {"id": "intuition", "title": "The intuition first", "body": ["The stack's four layers, and what each makes checkable:", {"ul": ["Pre-registration: the analysis plan timestamped before data — Day 18's clauses, externalized so deviations are visible (Day 28's flagged deviations are only provable against this layer).", "Materials: instruments, stimuli, guides — the Day-23 dossier, deposited.", "Code: the analysis with seeds — the Laboratory's reference-implementation discipline (scripts/lab_check_*.js) is exactly this layer, in production.", "Correction transparency: Day 35's protocol, public."]} , "What the stack does NOT promise: reproducible-but-wrong is possible (a seeded, documented analysis of a confounded design — Lab 04's ghost, beautifully reproducible). The stack makes validity checkable; it is not validity itself."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination paper's open-science block, as its final paragraph: 'Analysis pre-registered (timestamped plan, [repository]); deviations from plan are flagged in Results (one: added attrition analysis, labeled post-hoc). Materials: instrument battery and adjudication guide deposited ([repository]). Analysis code with seeds released ([repository]). Correction protocol stated.' Four layers, four links, one sentence each — the paper's claims become checkable claims. That paragraph is what separates 'trust me' science from open science; it costs a day's work at design time (Day 18) and nothing at submission time."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Open science guarantees good science. It guarantees checkable science — Lab 04's ghost effect would be perfectly reproducible; the design, not the documentation, decides validity.", "Pre-registration forbids exploration. It labels it — the two-register rule (Day 5/18): exploratory results are hypotheses for the next study, and the label is the honesty mechanism.", "Releasing code 'later' after cleaning it up. Later is never; the messy-with-seeds version is the reproducible one — cleaned-up code and released code drift apart within weeks (the Laboratory's own generator/reference sync discipline exists because of exactly this)."]},
    {"id": "practice", "title": "Hands-on · the stack audit", "body": "Audit your project against the four layers: for each, write present/absent/owed and what completing it would take. Then write your paper's open-science paragraph (the worked example's shape) with real repositories named or TODO-marked honestly. The audit + paragraph is the deliverable — the Publish and Revise group closes with the record you would leave behind you."}
  ],
  {"criterion": "open-science stack logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "Analysis-reproducible vs results-replicable differ in that replication uses…", "opts": ["the same data", "new data, checking the direction", "the same code", "the same seeds"]},
     {"q": "Reproducible-but-wrong is…", "opts": ["impossible", "possible — a documented analysis of a confounded design", "the reviewer's problem", "rare and harmless"]},
     {"q": "Pre-registration's relationship to exploration is…", "opts": ["forbids it", "labels it — the two-register rule", "replaces it", "delays it to publication"]},
     {"q": "The Laboratory's reference-implementation discipline is the stack's…", "opts": ["pre-registration layer", "code layer, in production", "correction layer", "materials layer"]}
   ]},
  {"title": "stack audit + open-science paragraph", "desc": "Four layers audited present/absent/owed, plus the paper's final open-science paragraph.",
   "prompt": "stack audit", "feeds": "The Research Practice group (Day 38) opens: the researcher's life."},
  [{"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "use": "the open-science stack's integrity core"},
   {"path": "skills/10_impact_amplifier/SKILL.md", "name": "Impact Amplifier", "use": "communicating open work without overclaim"}],
  [{"path": "website/pages/labs/lab-02.html", "name": "Lab 02", "role": "why pre-commitment exists — the 4.6x lesson", "type": "Laboratory"},
   {"path": "skills/08_ethics_compliance/SKILL.md", "name": "Ethics & Compliance", "role": "open science integrity", "type": "ARES skill"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
