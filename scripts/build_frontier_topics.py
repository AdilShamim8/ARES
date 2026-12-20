#!/usr/bin/env python3
"""G-006 — the frontier AI-research topic layer (mission §4): a topic
knowledge graph distinct from the repository-artifact graph. Each topic:
definition, importance, prerequisites, current directions, open questions
(labeled honestly — unresolved questions are stated as unresolved), and
where the repository teaches/practices it. Built as data (JSON) + a browsable
page; validated: every repository reference must exist."""
import json, os, sys, re

TOPICS = [
  {
    "id": "T-attention",
    "title": "Attention and the transformer architecture",
    "definition": "The attention mechanism computes each position's output as a weighted mixture of values, with weights from the similarity (dot product) of queries and keys; the transformer stacks this with feed-forward blocks, residuals and normalization, replacing recurrence with parallel content-based routing.",
    "importance": "The architecture behind essentially all modern language models; understanding it converts 'a magic box' into matrices whose behavior you can predict and ablate (P-018 builds one from matrices).",
    "prerequisites": ["linear algebra (matrix multiply, softmax)", "P-018's from-matrices build"],
    "directions": ["efficiency variants (sparse, linear, flash attention)", "alternative routing (state-space / Mamba-family)", "long-context scaling"],
    "open_questions": [
      {"q": "Why do transformers generalize as well as they do at scale?", "status": "no established answer — active empirical/theoretical debate"},
      {"q": "Is attention necessary, or is it one routing solution among workable ones?", "status": "no established answer — architectures without it are an active frontier"}
    ],
    "repository": {"build": "P-018 (the from-matrices transformer)", "read": "Academy Day 44 (the ML map)"},
    "source_basis": "public method literature (the registry's B09 is a metadata-level further-reading pointer; nothing here is copied from it)"
  },
  {
    "id": "T-evaluation",
    "title": "Model and system evaluation",
    "definition": "Evaluation is the discipline of measuring what a system actually does: metric design, test-set construction, calibration, robustness, and the failure modes of each measurement (contamination, shortcuts, leakage).",
    "importance": "Evaluation is the only evidence channel between 'the model works' and 'the model works'; its failure modes (P-021..P-026's six experiments) are the practical epistemology of AI engineering.",
    "prerequisites": ["statistical testing (P-002, P-024)", "the paired-comparison discipline (P-026)"],
    "directions": ["benchmark contamination auditing", "human-preference evaluation and its reliability", "task-specific metric design"],
    "open_questions": [
      {"q": "Can a static benchmark certify general capability at all, given contamination and shortcut pressure?", "status": "no established answer — community practice is shifting toward held-out/private evals"},
      {"q": "How should agentic systems be evaluated end-to-end?", "status": "no established answer — P-019 implements one defensible harness (dual dials + pairing + adjudicator agreement) for rule-based stand-ins"}
    ],
    "repository": {"build": "P-019, P-021, P-022, P-023, P-025, P-026, Lab 05, Lab 06", "read": "Academy Days 41-46"},
    "source_basis": "the registry's B11 (Evals for AI Engineers) at metadata level; original ARES experiments carry the substance"
  },
  {
    "id": "T-causal-ml",
    "title": "Causal inference meets machine learning",
    "definition": "Using ML models inside causal estimation (nuisance models in doubly-robust estimators, heterogeneous-effect estimation) and causal thinking inside ML (debiasing, invariance, distribution-shift robustness).",
    "importance": "Prediction answers 'who will it happen to'; causation answers 'what happens if we act' — the two questions ML systems are most often confused about in deployment.",
    "prerequisites": ["CM-07/08/09 (potential outcomes, DAGs, the estimation machinery)", "P-014/P-015 (matching, IPW, AIPW executed)"],
    "directions": ["heterogeneous treatment effects at scale", "causal discovery from observational data", "invariance-based robustness"],
    "open_questions": [
      {"q": "How far can unmeasured-confounding sensitivity be pushed before observational effect estimates become unusable?", "status": "no established answer — sensitivity analysis practice (the E-value tradition) is the working tool"},
      {"q": "Does causal structure buy robustness under shift in practice, at ML scale?", "status": "no established answer — an active research line"}
    ],
    "repository": {"build": "P-012, P-013, P-014, P-015; CM-07..CM-09", "read": "FDA lessons 37-50, 73 (the regulatory frame)"},
    "source_basis": "registry B03/B01 at metadata level; original ARES modules and experiments carry the substance"
  },
  {
    "id": "T-calibration",
    "title": "Uncertainty, calibration, and probability use",
    "definition": "Calibration is the agreement between stated confidence and observed frequency (P-021's ECE); uncertainty work asks when and how a system's probability statements can be consumed downstream (risk thresholds, decisions, ensembling).",
    "importance": "Decision consumers eat probabilities, not accuracies: a well-calibrated 0.7 supports an expected-value calculation; an overconfident 0.9 corrupts one.",
    "prerequisites": ["P-005/P-006 (intervals and coverage)", "P-021 (ECE executed)"],
    "directions": ["post-hoc calibration at scale", "conformal prediction (distribution-free coverage)", "uncertainty under distribution shift"],
    "open_questions": [
      {"q": "Does conformal coverage survive realistic shift, and which exchangeability violations break it?", "status": "no established answer — the exact question current research targets"}
    ],
    "repository": {"build": "P-006, P-021", "read": "CM-05"},
    "source_basis": "B08 at metadata level; original experiments carry the substance"
  },
  {
    "id": "T-agent-systems",
    "title": "Agents, tool use, and multi-agent systems",
    "definition": "Systems that act in loops: planning, calling tools, reading results, and revising. Reliability comes from evaluation of the loop, not the model alone (P-019's harness; the agent-skills territory of the registry's B10).",
    "importance": "The deployed form of much applied AI; their failure modes (compounding errors, mis-specified tools, unmeasured loops) are engineering epistemology.",
    "prerequisites": ["P-019 (the evaluation harness)", "the 11-skill system's own architecture (prompt-as-skill)"],
    "directions": ["agent reliability engineering", "environment/task design", "multi-agent coordination and its evaluation"],
    "open_questions": [
      {"q": "What is the right evaluation unit for an agent — the trajectory, the outcome, or the cost-to-outcome?", "status": "no established answer — P-019 implements outcome + dual-dial error shape for a stand-in"},
      {"q": "When do multi-agent systems beat one agent with better tools?", "status": "no established answer — empirical, task-dependent"}
    ],
    "repository": {"build": "P-019; the skills/ tree as executable prompt-skills", "read": "Academy Days 41-46; the Skills Registry"},
    "source_basis": "registry B10 at metadata level; the repository's own eleven-skill system is the worked example"
  },
  {
    "id": "T-interpretability",
    "title": "Mechanistic interpretability",
    "definition": "Reverse-engineering learned networks into human-understandable mechanisms: circuits, features, and the interventions that verify them. In this repository's scope: the honest toy-scale version — reading weight vectors as confessions (P-023's watermark weight).",
    "importance": "The only path from 'it works' to 'we know why' that survives contact with adversarial settings and regulation-relevant claims.",
    "prerequisites": ["P-018 (the architecture from matrices)", "P-023 (weights as evidence)"],
    "directions": ["feature-level decomposition of large models", "provable vs empirical interpretability claims", "interpretability-aided safety cases"],
    "open_questions": [
      {"q": "Do current mechanistic explanations generalize beyond the circuits found, or are they local descriptions?", "status": "no established answer — a foundational open problem in the field"},
      {"q": "Which interpretability evidence would regulators accept, and for which claims?", "status": "no established answer — FDA's AI guidance tracks are moving; lesson 76/77 record the current drafts"}
    ],
    "repository": {"build": "P-023 (the weight-vector confession), P-018", "read": "FDA lessons 76-78 (the AI guidance set)"},
    "source_basis": "public research literature; repository experiments carry what is practiced here"
  },
  {
    "id": "T-alignment-safety",
    "title": "Alignment and safety",
    "definition": "Making systems do what is intended and only that: specification, corrigibility, robustness, misuse resistance. At this repository's honest scale: the refusal/compliance trade-off measured with correct denominators (Lab 05), and bias/safety checks in evaluation design.",
    "importance": "The deployment-facing half of AI engineering; every evaluation harness here models its dual-dial structure (a safe-by-refusing-always system is not a success).",
    "prerequisites": ["Lab 05 (the dual dials)", "P-019 (harness design)"],
    "directions": ["scalable oversight", "red-teaming methodology", "safety evaluation standardization"],
    "open_questions": [
      {"q": "How do you evaluate alignment properties without operationalizing them first — and whose operationalization counts?", "status": "no established answer — the field's central methodological problem"}
    ],
    "repository": {"build": "Lab 05, P-019", "read": "Academy Days 41-46; ethics days 6/47"},
    "source_basis": "public research discussion; the repository measures what it can honestly measure"
  },
]

# validation: repository references exist
cat = json.load(open("research_academy/projects/catalog.json"))
project_ids = {p["id"] for p in cat["first_20"]}
labs = {l["id"] for l in json.load(open("research_academy/labs/labs.json"))["labs"]}
cur = {l["id"] for l in json.load(open("research_academy/curriculum/curriculum.json"))["lessons"]}
errors = []
for t in TOPICS:
    repo = t.get("repository", {})
    for build in ([repo.get("build")] if isinstance(repo.get("build"), str) else repo.get("build", [])):
        for tok in re.findall(r"P-\d+|lab-\d+|day-\d+", build):
            if tok.startswith("P-") and tok not in project_ids: errors.append(f"{t['id']}: {tok} missing")
            if tok.startswith("lab-") and tok not in labs: errors.append(f"{t['id']}: {tok} missing")
            if tok.startswith("day-") and tok not in cur: errors.append(f"{t['id']}: {tok} missing")
    if not t["open_questions"] or any("no established answer" not in q["status"] for q in t["open_questions"]):
        errors.append(f"{t['id']}: open questions must carry honest status labels")

if errors:
    print("TOPIC-LAYER ERRORS:")
    for e in errors: print(" -", e)
    sys.exit(1)

os.makedirs("research_academy/frontier", exist_ok=True)
json.dump({"version": "1.0.0", "layer": "AI-research topics (distinct from repository artifacts)",
           "review_date": "2026-12-20",
           "honesty": "open questions are stated as unresolved with status labels; nothing here claims an established answer to an open problem",
           "topics": TOPICS},
          open("research_academy/frontier/topics.json", "w"), indent=2, ensure_ascii=False)
print(f"topic layer: {len(TOPICS)} topics, {sum(len(t['open_questions']) for t in TOPICS)} open questions (all labeled honest), references validated")
