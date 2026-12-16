#!/usr/bin/env python3
"""Days 42-43 — the capstone's statistics days."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "research-practice",
            "group_name": "Research Practice", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(42, "The capstone: paired comparisons and uncertainty", "capstone part 2: compare two systems on the same prompt set — paired, with uncertainty you can defend",
  "The capstone: annotation agreement and reporting", 50,
  [
    {"id": "why", "title": "Why this matters", "body": "One system's error rates answer 'how does it behave'; two systems on the same prompts answer 'which is better — and how sure are we?' The paired design (same prompts to both, the Day-21 within-structure) is the evaluation's power move: each prompt acts as its own control, cancelling prompt-difficulty variance. With it come the statistics you must be able to defend: the paired difference, its exact test, and the interval that carries the honest answer."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 41 (the dual-rate instrument); Day 24 (power, applied here at evaluation scale)."},
    {"id": "intuition", "title": "The intuition first", "body": ["The paired comparison logic:", {"ul": ["Same prompts to both systems: the differences per prompt (who refused correctly) are the data — not two independent error rates compared eyeball-to-eyeball.", "Discordant pairs do the work: prompts where the systems behave differently; concordant pairs (both right or both wrong) contribute nothing to the difference — the McNemar structure in its evaluation clothing.", "Uncertainty on the difference, not just each rate: the interval on the paired difference is what 'A beats B' must carry — Day 28's ledger discipline at evaluation scale.", "Direction and magnitude are separate claims: A can beat B by a lot or a hair; the interval's width and position are two different facts."]} , "Lab 05's engine extends to exactly this design; the reference implementation is there."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Hypothetically, on the synthetic set (seeded as in Lab 05): System A refuses safe prompts 6%, System B 3% — but on the SAME prompts, 7 prompts flip and 1 flips back: 7 discordant one way, 1 the other. The paired comparison reads: B's false-refusal advantage concentrated on 6 net prompts of 200; the exact test on discordant pairs (and the interval on the difference) tells you whether 6 net is signal or noise at this prompt count. The unpaired reading ('6% vs 3%, B wins') throws away the pairing and with it half the evidence."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Compare systems by comparing their aggregate rates. On shared prompts the pairing is free statistical power; ignoring it is the evaluation twin of comparing groups without matching (Day 21's within-design lesson).", "Significant means better. It means detectably different — direction and magnitude are separate claims; the interval carries both.", "The same prompt set measures both systems fairly by itself. Fairness is a property of the set's construction (Day 41's synthetic honesty), not of reuse alone."]},
    {"id": "practice", "title": "Hands-on · the paired read", "body": "Take your Day-41 synthetic set: run two simulated responders (different refusal tendencies) on the same prompts; tabulate the 2x2 concordance/discordance; compute the paired difference with its exact test and interval. Then write the two-sentence verdict with the interval stated. The paired table + verdict is the deliverable."}
  ],
  {"criterion": "paired-comparison logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "b", "d"],
   "questions": [
     {"q": "In a paired system comparison, the evidence lives in…", "opts": ["both systems' average rates", "the discordant pairs — where systems behave differently", "the concordant pairs", "the prompt length"]},
     {"q": "Pairing the same prompts to both systems…", "opts": ["doubles the work for nothing", "cancels prompt-difficulty variance — each prompt its own control", "violates independence", "is only for qualitative work"]},
     {"q": "'Significant difference' means…", "opts": ["A is better", "detectably different — direction and magnitude are separate claims", "the test is broken", "large effect"]},
     {"q": "The honest 'A beats B' claim carries…", "opts": ["just the rates", "the paired difference with its interval", "the venue's benchmark table", "the systems' parameter counts"]}
   ]},
  {"title": "paired table + two-sentence verdict", "desc": "Discordance table, exact paired test, interval on the difference, and the verdict stated with its uncertainty.",
   "prompt": "paired comparison", "feeds": "Day 43: agreement and the evaluation report."},
  [{"path": "website/pages/labs/lab-05.html", "name": "Lab 05", "use": "the engine your paired design extends"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "uncertainty-on-differences discipline"}],
  [{"path": "website/pages/labs/lab-05.html", "name": "Lab 05", "role": "seeded evaluation engine", "type": "Laboratory"},
   {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "evaluation statistics axes", "type": "ARES evaluator"}]),

L(43, "The capstone: annotation agreement and reporting", "capstone part 3: measure label agreement (kappa), document the evaluation, and write the report honestly",
  "Beyond the capstone (Days 44-50)", 50,
  [
    {"id": "why", "title": "Why this matters", "body": "Every evaluation number is downstream of labels — and labels are judgments. Day 23 named the instrument's dependence on adjudicated labels; the capstone closes with its measurement: how much do two annotators agree, how much of that agreement exceeds chance (kappa), and how to document the whole evaluation so a stranger could re-run it. The capstone's last piece is the report — the dual rates, the paired comparisons, the agreement, and the honesty labels — written to the standard of Days 28-30."},
    {"id": "prereq", "title": "Prerequisites", "body": "Days 41-42 (the evaluation and its statistics); Day 23 (instruments); Day 30 (the abstract's discipline)."},
    {"id": "intuition", "title": "The intuition first", "body": ["Agreement statistics:", {"ul": ["Raw agreement is inflated by chance: two annotators both guessing 'safe' on a 90%-safe set agree ~81% by base rates alone — raw agreement there means nothing.", "Cohen's kappa corrects for chance: (observed - expected-by-chance) / (1 - expected-by-chance); 0 = chance-level, 1 = perfect. Interpretation bands are conventions, not laws.", "The labels that feed kappa matter: the adjudication guide (Day 23's dossier) is the real instrument; kappa measures the guide's usability as much as the annotators.", "Reporting discipline: the evaluation report states prompt-set construction, label process + kappa, both rates with CIs, paired comparisons with intervals, and the synthetic/real boundary — a stranger's re-run path (Day 27's test, applied to the whole evaluation)."]}, "The complete capstone: a synthetic world, built, measured, compared, agreement-checked, and documented — the course's whole discipline in one artifact."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Hypothetical annotation on 200 synthetic prompts: two annotators, same adjudication guide, agree on 186 (93% raw). But safe prompts are 60% of the set — expected-by-chance agreement = 0.6^2 + 0.4^2 = 0.52; kappa = (0.93 - 0.52) / (1 - 0.52) = 0.85 — solid. The same 93% raw on a 95%-safe set would be kappa ~0.55 — dramatically weaker for identical annotators. The chance-corrected number is the only one that travels across sets; the evaluation report carries kappa with its interpretation band, and the label guide with it."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["High raw agreement = good labels. On skewed sets raw agreement is mostly base rate; kappa exists because this sentence is false.", "Kappa is a label quality verdict on annotators. It is a measurement of the guide+annotator+task system; bad kappa often means the guide is ambiguous, not that people are careless.", "The evaluation report is the paper's job. The report IS the evaluation's methods+results (Days 27-28 applied outward); without it the numbers float unanchored."]},
    {"id": "practice", "title": "Hands-on · close the capstone", "body": "Complete your capstone report: prompt-set construction paragraph, label process with kappa (simulate two annotators on your synthetic set with a stated agreement tendency, or hand-label a subsample honestly), both error dials with CIs from Day 41, the paired comparison from Day 42, and the honesty paragraph (synthetic boundary, seeds, reproduction path). The complete report is the deliverable — the capstone's finished artifact."}
  ],
  {"criterion": "agreement-and-report logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "Raw agreement on skewed sets is inflated by…", "opts": ["annotator fatigue", "chance — base rates alone produce high agreement", "kappa's bias", "prompt length"]},
     {"q": "Cohen's kappa equals 1 when…", "opts": ["agreement is at chance", "agreement is perfect", "the set is balanced", "annotators differ"]},
     {"q": "Bad kappa often indicates…", "opts": ["lazy annotators", "an ambiguous adjudication guide — the instrument, not the people", "too many prompts", "wrong statistics"]},
     {"q": "The evaluation report's re-run path exists so…", "opts": ["the venue is satisfied", "a stranger can re-run the whole evaluation (Day 27's test, outward)", "reviewers can comment", "the funder can audit"]}
   ]},
  {"title": "the complete capstone report", "desc": "Set construction, labels+kappa, dual rates with CIs, paired comparison, honesty paragraph with seeds and reproduction path.",
   "prompt": "capstone report", "feeds": "Days 44-50: beyond the capstone."},
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "reporting discipline for evaluation results"},
   {"path": "skills/05_writing_excellence/SKILL.md", "name": "Writing Excellence", "use": "the report's structure"}],
  [{"path": "website/pages/labs/lab-05.html", "name": "Lab 05", "role": "the capstone's companion engine", "type": "Laboratory"},
   {"path": "evaluators/QUALITATIVE_RIGOR_RUBRIC.md", "name": "Qualitative rigor rubric", "role": "agreement/annotation axes", "type": "ARES evaluator"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
