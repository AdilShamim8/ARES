#!/usr/bin/env python3
"""Lesson records for Group 5 — Design and Analysis (Days 21-24)."""
import json

GN = "Design and Analysis"

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "design-analysis",
            "group_name": GN, "difficulty": "beginner", "duration_minutes": mins, "objective": objective,
            "review_date": "2026-12-16", "version": "1.0.0", "content_status": "mission-spec-original",
            "prerequisites": [f"day-{day-1:02d}"], "next_title": nxt, "sections": sections,
            "assessment": assessment, "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(21, "Research designs", "match the question's shape to a design family that can answer it",
  "Sampling and recruitment", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "The design is the answer's manufacturing process: experimental vs observational, between- vs within-subjects, cross-sectional vs longitudinal — each pair changes what causal stories the data can support and what it cannot. A question answered by the wrong design is not answered at all; it is redescribed with noise. This day builds the design-choice map that Day 2's variable logic implied."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 20's proposal (its design sketch is the input); Day 2 (variables, confounders) and Day 3 (approach families)."},
    {"id": "intuition", "title": "The intuition first", "body": ["Three design axes, each a tradeoff:", {"ul": ["Assignment: experimental (you assign — causal claims stronger, reach narrower) vs observational (you observe — reach wider, confounders ride along, Lab 04 showed the ghost).", "Comparison structure: between-subjects (clean, no carryover; more noise, more n) vs within/paired (each unit its own control; carryover risk; matched designs like the contamination study).", "Time: cross-sectional (one slice; snapshot) vs longitudinal (change over time; attrition and practice effects join the design."]} , "The question's comparison clause (Day 17) usually fixes one axis outright — matched-question-words demand pairs — and the design search is over the remaining two."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The contamination sketch as design choices: assignment — the 'treatment' (response origin) can be bought, not assigned: an experimental simulation (inject known-AI responses into real surveys) rather than observation of naturally-occurring bots (which confounds origin with incentive). Structure — within-instrument pairs (same items, both origins) because the comparison is at item level; between-surveys replication for generality. Time — cross-sectional with a temporal replication at the end (does the effect grow as generation improves?). Each choice named, each alternative named with its cost: the design table is the deliverable."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Observational studies are failed experiments. They are a different instrument: reach and realism purchased with causal caution — the trade is priced, not inferior.", "Randomization fixes everything. It fixes assignment confounding; selection, attrition, and measurement artifacts are separate failure families (Day 5's audit exists for those).", "Design is the statistician's job at the end. Design is where the question is either answerable or not; statistics cannot rescue an unanswered-question design."]},
    {"id": "practice", "title": "Hands-on · the design table", "body": "For your proposal's sketch: choose each axis (assignment / structure / time), and write the one-sentence justification naming the alternative you rejected and its cost. Where an axis is fixed by your question's comparison clause, say so — that is a locked constraint, not a choice. The three-row design table is the deliverable."}
  ],
  {"criterion": "design-axis logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "Experimental designs buy stronger causal claims at the cost of…", "opts": ["randomization", "reach and realism", "statistics", "ethics only"]},
     {"q": "A matched/within-subjects comparison primarily controls…", "opts": ["history effects", "unit-level variation — each unit its own control", "attrition", "regression to the mean"]},
     {"q": "Observational data means confounders ride along — demonstrated where?", "opts": ["Lab 01", "Lab 03", "Lab 04 (the ghost effect)", "Day 7"]},
     {"q": "A cross-sectional design captures…", "opts": ["change over time", "one slice — a snapshot", "practice effects", "attrition"]}
   ]},
  {"title": "the design table", "desc": "Three axes chosen with justifications and named rejected alternatives.",
   "prompt": "design table", "feeds": "Day 22 decides who the units are and how they are recruited."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "the design selection matrix — this day's production form"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "which designs support which analyses"}],
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "design matrix", "type": "ARES skill"},
   {"path": "evaluators/RIGOR_RUBRIC.md", "name": "Rigor rubric", "role": "design-validity axes gate", "type": "ARES evaluator"}]),

L(22, "Sampling and recruitment", "choose a sampling frame that matches the population your question named",
  "Measurement and instruments", 40,
  [
    {"id": "why", "title": "Why this matters", "body": "Day 17 committed you to a bounded population; this day is whether your actual units can be that population. Sampling is where external validity is decided: a biased frame invalidates every downstream number no matter how sound the analysis (Day 5's discipline, now at the source). Recruitment is also where ethics and feasibility collide — who can be asked, at what cost, and who is systematically missing."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 21's design table."},
    {"id": "intuition", "title": "The intuition first", "body": ["The sampling ladder, rungs by claim strength:", {"ul": ["Probability sampling (random from a frame): the only rung that licenses 'population' claims — cost and frame availability permitting.", "Stratified: probability within strata — precision where heterogeneity would drown it.", "Convenience/panel: whoever is easy to reach — fine for existence proofs ('there exists an effect in this population'), not for population magnitudes.", "Purposive/theoretical (qualitative): units chosen for information, not representativeness — saturation (the interview skill's Guest 12/Hennink 16-24 logic) replaces n."]} , "Match rung to claim: the contamination study buys panel samples — it claims panel-world effects, not population ones, and its limitation section says so. The rung is honest when the claims section respects it."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "Frame audit on the contamination design: population = 'online-panel survey responses'; frame = two commercial panels' active rosters; coverage error = panels skew demographic and motivated; response-condition unknown (some responders may already be AI — a self-eating frame the study itself measures). The audit names each error and its direction: the frame over-recruits heavy responders, so effects estimated on it are panel-world quantities. That sentence goes into limitations verbatim — frame honesty is the sampling deliverable, not an afterthought."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Big samples fix sampling. A large biased frame is precisely-measured wrongness; the ladder rung, not the size, is the validity question.", "Random assignment = random sampling. Different operations: one supports internal claims, the other external; studies routinely have one and not the other.", "Everyone is online now. Coverage error is about systematic missingness from the frame, not the mean internet rate — the skew, not the size, is the danger."]},
    {"id": "practice", "title": "Hands-on · the frame audit", "body": "For your design: name the population, the frame you will actually reach, and each coverage/self-selection direction of error (who is missing, and which way that biases your estimate). Then write the claims sentence your rung licenses. The audit + claims sentence is the deliverable."}
  ],
  {"criterion": "sampling-frame logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "d", "b"],
   "questions": [
     {"q": "Population claims require which rung?", "opts": ["convenience", "probability sampling from a frame", "purposive", "any rung if n is large"]},
     {"q": "A large biased frame yields…", "opts": ["valid population estimates", "precisely-measured wrongness", "better saturation", "causal claims"]},
     {"q": "In qualitative designs, representativeness is replaced by…", "opts": ["n", "saturation — information-based stopping", "randomization", "stratification"]},
     {"q": "Random assignment and random sampling differ in that…", "opts": ["they are the same thing", "assignment supports internal, sampling external claims", "sampling is always cheaper", "assignment needs frames"]}
   ]},
  {"title": "frame audit + claims sentence", "desc": "Population, frame, error directions, and what your rung licenses you to claim.",
   "prompt": "frame audit", "feeds": "Day 23 chooses what you will measure."},
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "use": "sampling-plan construction"},
   {"path": "skills/11_interview_excellence/SKILL.md", "name": "Interview Excellence", "use": "purposive sampling and saturation logic for qualitative strands"}],
  [{"path": "skills/03_methodology_architect/SKILL.md", "name": "Methodology Architect", "role": "sampling plans", "type": "ARES skill"},
   {"path": "skills/11_interview_excellence/SKILL.md", "name": "Interview Excellence", "role": "saturation discipline", "type": "ARES skill"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
