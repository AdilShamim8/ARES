#!/usr/bin/env python3
"""Days 44-47 — Research Practice group (post-capstone)."""
import json

def L(day, title, objective, nxt, mins, sections, assessment, deliverable, skills, refs):
    return {"day": day, "id": f"day-{day:02d}", "title": title, "group": "research-practice",
            "group_name": "Research Practice", "difficulty": "beginner", "duration_minutes": mins,
            "objective": objective, "review_date": "2026-12-16", "version": "1.0.0",
            "content_status": "mission-spec-original", "prerequisites": [f"day-{day-1:02d}"],
            "next_title": nxt, "sections": sections, "assessment": assessment,
            "deliverable": deliverable, "skills": skills, "refs": refs}

lessons = [
L(44, "Machine learning basics for research", "hold the researcher's map of ML: what is learned, what generalizes, what leaks",
  "Data leakage in practice (Lab 06 companion)", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Modern research increasingly involves learned models — as instruments (Day 23), as subjects (Day 41's capstone), or as analysis tools. The researcher does not need to train them; the researcher needs the map: what 'learning' is (fitting parameters to a loss on data), what 'generalization' means (performing on data you did not fit), and what invalidates it (leakage — the Day 5 sandbox, now at full depth with Lab 06). This day is the map."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 5 (leakage's taxonomy); Day 23 (models as instruments). ML-specific math is kept to what the map needs."},
    {"id": "intuition", "title": "The intuition first", "body": ["The map's three provinces:", {"ul": ["Learning = fitting: choose a model family, a loss, and an optimizer; parameters are set to minimize the loss on training data. Every 'AI' claim rides on this mechanical sentence.", "Generalization = the bet that low training loss predicts low loss on new data — the split (train/validation/test) is the bet's referee; the bet fails when train and new-data differ systematically (distribution shift) or when the test leaks (below).", "Leakage = any path by which test information reaches training: duplicated records, group structure (same patient in both splits), target-derived features, or time-order violations (fitting on the future). Each path produces high scores that mean nothing — Day 5 showed the mechanism; Lab 06 executes it with a real (CPU) experiment."]} , "A researcher with this map can read any ML paper's evaluation section and see its bets — which is the actual literacy required, not the ability to build models."]},
    {"id": "worked", "title": "Worked example (hypothetical, labeled as such)", "body": "The map applied to a hypothetical detection model (survey-response origin): family = logistic classifier; loss = cross-entropy; what generalizes = origin classification on NEW respondents, not on held-out rows of the SAME respondents — and the two differ exactly when rows share respondents across splits (the group-structure leak). The question the map forces: 'what unit does a new observation represent?' — answered before trusting any accuracy number."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["High test accuracy = validated model. Only if the split honored the unit of observation, the time order, and the group structure — accuracy is conditional on split validity, the whole Day-5 lesson.", "More parameters = better learning. Parameters fit; generalization is governed by data and split validity — a big model overfits a small dataset faster.", "Leakage is rare and exotic. Duplicated rows and group overlaps are the most common evaluation bugs in applied ML; they are quiet, high-scoring, and everywhere."]},
    {"id": "practice", "title": "Hands-on · the evaluation-section read", "body": "Take any ML paper (your Day-11 corpus or any). Read its evaluation section with the map: what family/loss (stated?), what split discipline (unit honored? time order?), what generalization claim follows. Write the one-sentence verdict: sound bet / conditional bet (named condition) / invalid bet (named leak). The verdict is the deliverable."}
  ],
  {"criterion": "ML-map literacy, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"],
   "questions": [
     {"q": "Learning, mechanically, is…", "opts": ["intelligence emerging", "fitting parameters to a loss on data", "data cleaning", "hardware acceleration"]},
     {"q": "The generalization bet fails when…", "opts": ["the loss is high", "train and new data differ systematically, or the test leaks", "the model is small", "the venue is minor"]},
     {"q": "The group-structure leak is…", "opts": ["rare in practice", "the same unit (patient/respondent) appearing in both splits — among the most common evaluation bugs", "a hardware fault", "a statistics error only"]},
     {"q": "The map's forced question for any accuracy number is…", "opts": ["how many parameters?", "what unit does a new observation represent — and was the split honored?", "which GPU?", "which venue?"]}
   ]},
  {"title": "the evaluation-section verdict", "desc": "One ML paper read with the map; the one-sentence verdict with its named condition or leak.",
   "prompt": "evaluation verdict", "feeds": "Day 45: leakage executed."},
  [{"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "results audits incl. ML evaluations"},
   {"path": "website/pages/labs/lab-06.html", "name": "Lab 06 (companion)", "use": "the executed leakage experiment"}],
  [{"path": "website/pages/labs/lab-06.html", "name": "Lab 06", "role": "executed leakage experiment", "type": "Laboratory"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "role": "evaluation audit", "type": "ARES skill"}]),

L(45, "Data leakage in practice (Lab 06 companion)", "run the executed leakage experiment and read its real results",
  "Interpreting model behavior, mistakes and all", 45,
  [
    {"id": "why", "title": "Why this matters", "body": "Day 5 let you feel leakage in a sandbox; this day makes you run it for real: an executed, seeded, CPU-friendly experiment — the same synthetic dataset under two split disciplines, the honest split and the leaking split — with actual computed accuracies, actual CIs, and actual conclusions recorded. The mission's rule: execute the experiment before publishing numerical findings; this day and its Laboratory companion (Lab 06) do exactly that, and the numbers are what they are."},
    {"id": "prereq", "title": "Prerequisites", "body": "Day 44 (the map); Day 5 (the taxonomy). The experiment's design follows directly."},
    {"id": "intuition", "title": "The intuition first", "body": ["The experiment's skeleton (Lab 06 executes it):", {"ul": ["Synthetic dataset with group structure: records generated in units (e.g., respondents each producing multiple rows) with a stated signal and noise level — declared synthetic, seeded.", "Condition A (honest): split by unit — no unit's rows cross splits; the test measures new-unit performance, what the claim wants.", "Condition B (leaking): split rows at random — units straddle the splits; the model memorizes unit idiosyncrasies that persist into the test rows.", "Metric with uncertainty: accuracy (or loss) with intervals over seeds; the delta A-vs-B is the leakage effect — the experiment's finding."]} , "Expected direction, stated as a hypothesis BEFORE running (Day 18's discipline): B > A, because the leaked structure is real information the model is free to use — and the experiment measures by how much, under these declared conditions."]},
    {"id": "worked", "title": "Worked example (the actual experiment, results as executed)", "body": "Lab 06 runs exactly this design on CPU (NumPy logistic classifier, no frameworks). Its recorded results — accuracies, intervals, the leakage delta, seed lists, runtimes — are the worked example, and this page links them rather than restating numbers that belong to the record. The finding's shape: the honest split's accuracy measures new-unit generalization; the leaking split's accuracy is systematically higher; the gap IS the leakage effect under these conditions — an educational measurement of a synthetic world, labeled as such, never a benchmark claim about real datasets."},
    {"id": "miscon", "title": "Common misconceptions", "body": ["Leakage is hypothetical until it happens to you. It is the default failure of careless splits — the experiment shows the effect exists by construction in any data with unit structure.", "A big leakage delta proves the model is bad. It proves the split answered a different question; the model is fine, the evaluation is wrong.", "Running it once is enough. Multi-seed intervals are the standard; a single split is one draw (Lab 01's lesson, applied to experiment design)."]},
    {"id": "practice", "title": "Hands-on · read the record, then vary it", "body": "Read Lab 06's recorded results end-to-end (design, seeds, numbers, limitations). Then vary one parameter in the live lab (unit size, signal strength, or noise) and record your own observation in a two-sentence note: what you varied, what moved. The note is the deliverable — evidence you operated the experiment, not just read it."}
  ],
  {"criterion": "executed-experiment literacy, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"],
   "questions": [
     {"q": "In Condition B (random row split with unit structure), the accuracy is systematically higher because…", "opts": ["the model is better tuned", "unit idiosyncrasies persist across splits — real leaked information", "the data is cleaner", "the metric changes"]},
     {"q": "The hypothesis for the experiment is stated…", "opts": ["after seeing results", "before running — Day 18's discipline", "by the venue", "in the discussion only"]},
     {"q": "A single split's result is…", "opts": ["sufficient", "one draw — multi-seed intervals are the standard", "always wrong", "the benchmark"]},
     {"q": "The experiment's finding is best described as…", "opts": ["a real-world benchmark", "an educational measurement of a declared synthetic world", "proof about production models", "a venue claim"]}
   ]},
  {"title": "the variation note", "desc": "One parameter varied in Lab 06, the observed movement, two sentences.",
   "prompt": "variation note", "feeds": "Day 46: interpreting behavior."},
  [{"path": "website/pages/labs/lab-06.html", "name": "Lab 06", "use": "the executed experiment you operate"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "use": "results audits for ML experiments"}],
  [{"path": "website/pages/labs/lab-06.html", "name": "Lab 06", "role": "executed leakage experiment with recorded results", "type": "Laboratory"},
   {"path": "skills/04_data_intelligence/SKILL.md", "name": "Data Intelligence", "role": "audit discipline", "type": "ARES skill"}]),
]

for rec in lessons:
    json.dump(rec, open(f"research_academy/curriculum/lessons/day-{rec['day']:02d}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", f"day-{rec['day']:02d}.json")
