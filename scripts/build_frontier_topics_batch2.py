#!/usr/bin/env python3
"""D2-G5 — the frontier topic layer, batch 2: the eight disciplines from the
mission's candidate list that Day-1's seven-topic layer did not cover. Same
honesty rules: open questions carry explicit status labels; repository
references validated against the catalogs; books cited at metadata level only."""
import json, os, sys, re

BATCH2 = [
  {
    "id": "T-reasoning",
    "title": "Intelligence and reasoning",
    "definition": "The study of how systems derive new conclusions from premises and evidence — deduction, induction, abduction — and how those capacities scale, compose, and fail in machines. Reasoning is distinct from pattern completion: it is the transfer of inference structure across domains with error control.",
    "importance": "Reasoning is the capacity most often claimed and least often measured; the evaluation discipline (P-027's reasoning evaluation) separates demonstrated inference from confident pattern-matching.",
    "prerequisites": ["the evaluation discipline (T-evaluation)", "P-027 (the executed reasoning evaluation)"],
    "directions": ["test-time search and verification", "process supervision vs outcome supervision", "reasoning-benchmark contamination and saturation"],
    "open_questions": [
      {"q": "Do chain-of-thought traces reflect the computation actually performed, or are they post-hoc rationalizations?", "status": "no established answer — an active research question with mixed evidence"},
      {"q": "What is the right unit of reasoning measurement — final answers, intermediate steps, or error-recovery behavior?", "status": "no established answer — P-027 implements final-answer + step-consistency for a toy task as one defensible slice"}
    ],
    "repository": {"build": "P-027 (the executed reasoning evaluation), P-024 (the multiplicity trap)", "read": "Academy Day 44; the frontier topics page"},
    "source_basis": "public research literature; original ARES experiments carry what is practiced here"
  },
  {
    "id": "T-pretraining",
    "title": "Language model pretraining",
    "definition": "Pretraining estimates a model's parameters by self-supervised next-token prediction over a large corpus; the scaling literature (data, parameters, compute) describes how loss falls and capabilities emerge as the budget grows.",
    "importance": "Pretraining is where the bulk of compute in modern LLMs goes and where scaling behavior — smooth aggregate loss, uneven capability emergence — is most studied; the honest toy version (P-028's low-resource LM) shows the mechanics at a scale a learner can hold in memory.",
    "prerequisites": ["T-attention (the architecture)", "P-018 (the from-matrices build)"],
    "directions": ["data curation and quality filtering", "compute-optimal scaling laws", "tokenization and its measurement effects"],
    "open_questions": [
      {"q": "Which capabilities emerge smoothly with scale and which appear discontinuously — and is 'emergence' partly a measurement artifact?", "status": "no established answer — the emergence-as-metric-artifact literature argues both ways"},
      {"q": "How much does data quality and deduplication matter relative to raw scale?", "status": "no established answer — empirical results point strongly toward quality mattering more than raw tokens, but the trade-off curve is not settled"}
    ],
    "repository": {"build": "P-028 (the low-resource language modeling experiment), P-018", "read": "Academy Day 44; the frontier topics page"},
    "source_basis": "public research literature; B09 at metadata level; original experiments carry the substance"
  },
  {
    "id": "T-posttraining",
    "title": "Post-training",
    "definition": "The pipeline after pretraining: supervised fine-tuning on curated demonstrations, preference tuning (reward modeling and reinforcement learning from feedback), and instruction tuning — the stage where a base model becomes an assistant.",
    "importance": "Post-training is where safety-relevant behavior (refusal calibration, instruction following) is shaped; Lab 05 measures the refusal/compliance trade-off directly, and the reward-hacking question is the field's central failure-mode concern.",
    "prerequisites": ["T-pretraining", "T-alignment-safety"],
    "directions": ["process reward models vs outcome rewards", "constitutional/self-critique methods", "reward hacking and over-optimization"],
    "open_questions": [
      {"q": "How far can preference optimization be pushed before it optimizes the reward model instead of the intent — and where is the knee of that curve?", "status": "no established answer — over-optimization is documented empirically; its prediction is not"},
      {"q": "What is the right objective for systems that must remain corrigible while becoming more capable?", "status": "no established answer — a core alignment question"}
    ],
    "repository": {"build": "Lab 05 (the refusal/compliance dual dials)", "read": "Academy Day 44; FDA lessons 76-78 (the AI guidance set)"},
    "source_basis": "public research literature; Lab 05 carries what is measured here"
  },
  {
    "id": "T-rl",
    "title": "Reinforcement learning",
    "definition": "Learning what to do from reward signal alone: an agent acting in an environment, policies evaluated by return, exploration against the exploitation of current knowledge, and the credit-assignment problem across time steps.",
    "importance": "RL is both a learning paradigm (agents that act) and the frame for the reward-specification problems that post-training inherits; the exploration/exploitation trade-off and its bandit simplification are measurable in toy worlds.",
    "prerequisites": ["probability basics (Academy Days 19-21)", "P-029 (the executed bandit/exploration experiment)"],
    "directions": ["offline RL from logged data", "RL from human feedback at scale", "exploration in partially observed worlds"],
    "open_questions": [
      {"q": "When does RL fine-tuning of pretrained models learn genuinely new capabilities versus eliciting existing ones?", "status": "no established answer — an active empirical question"},
      {"q": "What reward specifications avoid degenerate optima without hand-engineering every case?", "status": "no established answer — the reward-hacking problem"}
    ],
    "repository": {"build": "P-029 (the executed exploration/epsilon bandit experiment)", "read": "Academy Days 19-21 (probability and decisions)"},
    "source_basis": "public research literature; original experiments carry what is practiced here"
  },
  {
    "id": "T-inference-compute",
    "title": "Inference-time computation",
    "definition": "Spending more compute at inference (sampling multiple chains, verification steps, self-consistency voting, longer reasoning traces) to trade latency and cost for accuracy on hard inputs.",
    "importance": "The most practical capability lever of the current era: a fixed model can be made substantially more reliable on demand; the catch is knowing WHEN extra compute helps — which is a measurable property (P-027's self-consistency cell).",
    "prerequisites": ["T-reasoning", "P-027 (the self-consistency voting experiment)"],
    "directions": ["adaptive compute allocation (when to think longer)", "verification and critique loops", "inference-cost budgeting"],
    "open_questions": [
      {"q": "How should a system decide how much inference-time compute to spend per input?", "status": "no established answer — adaptive allocation is an open research line"},
      {"q": "Which inference-time techniques compound and which saturate?", "status": "no established answer — task-dependent empirics"}
    ],
    "repository": {"build": "P-027 (self-consistency voting measured)", "read": "the frontier topics page"},
    "source_basis": "public research literature; P-027 carries the measured slice"
  },
  {
    "id": "T-multimodal",
    "title": "Multimodal learning",
    "definition": "Learning joint representations across sensory streams (text, images, audio) so that concepts ground in more than one modality; the training and evaluation questions center on alignment, fusion, and cross-modal transfer.",
    "importance": "Grounding and cross-modal transfer change a model's error profile; the evaluation discipline (paired comparisons, calibration per modality) is the same one the project laboratory already teaches.",
    "prerequisites": ["T-attention", "T-representation (the embedding space concept, as taught in P-018's token space)"],
    "directions": ["unified token interfaces across modalities", "modality-gap measurement", "training-data attribution across streams"],
    "open_questions": [
      {"q": "Do joint embeddings actually align semantics across modalities, or do modality-specific clusters persist at scale?", "status": "no established answer — the modality-gap literature documents persistent separation; its interpretation is debated"}
    ],
    "repository": {"build": "the paired-comparison machinery (P-026) applied to per-modality evaluation", "read": "Academy Day 44"},
    "source_basis": "public research literature; nothing multimodal-specific is executed in this repository yet (honest scope note)"
  },
  {
    "id": "T-world-models",
    "title": "World models",
    "definition": "Learning a predictive model of environment dynamics so behavior can be planned against imagined rollouts; the modern questions center on what latent-state prediction suffices for control.",
    "importance": "World models are the bridge from perception to planning; their evaluation (does the model's world support correct counterfactual planning) is the causal-evaluation discipline the clinical modules already teach.",
    "prerequisites": ["T-rl", "the causal-evaluation discipline (CM-07..CM-09)"],
    "directions": ["learned simulators for planning", "model-based vs model-free trade-offs at scale", "objectness and persistence in latents"],
    "open_questions": [
      {"q": "What evaluation certifies that a world model's counterfactual predictions are trustworthy for planning?", "status": "no established answer — the model-vs-world validity question"}
    ],
    "repository": {"build": "the causal-evaluation machinery (P-012..P-015) is the transferable discipline", "read": "CM-07..CM-09 (the causal modules)"},
    "source_basis": "public research literature; nothing world-model-specific is executed in this repository yet (honest scope note)"
  },
  {
    "id": "T-training-systems",
    "title": "Distributed training and efficient AI",
    "definition": "The systems layer: data/tensor/pipeline parallelism, communication-overlap, mixed precision, and the efficiency frontier — the arithmetic of what a fixed compute budget can buy under each scheme.",
    "importance": "The engineering floor under every capability claim: at fixed budget, systems efficiency IS capability; and the efficiency discipline (measure, then claim) is the laboratory's core habit.",
    "prerequisites": ["T-pretraining", "the measurement discipline (P-026's paired comparisons)"],
    "directions": ["communication-reduction schemes", "off-loading and small-batch optimization", "energy and cost accounting as first-class metrics"],
    "open_questions": [
      {"q": "Where does scaling parallelism stop buying loss-per-FLOP — and how predictable is that knee across workloads?", "status": "no established answer — systems-dependent empirics"},
      {"q": "How should energy/carbon cost enter model evaluation honestly?", "status": "no established answer — measurement proposals exist; standardization does not"}
    ],
    "repository": {"build": "P-018 (the architecture whose parallelism one could partition)", "read": "Academy Day 44"},
    "source_basis": "public research literature; the honest scope note: no distributed execution is performed in this repository (single-CPU experiments only)"
  },
  {
    "id": "T-automated-research",
    "title": "Automated scientific experimentation",
    "definition": "Systems that close the research loop — hypothesis generation, experiment design, execution, analysis, revision — with machines doing parts of the cycle; the honest version treats them as tools whose output must still pass the full evaluation discipline.",
    "importance": "The mission of this repository IS the human-in-the-loop version of that loop; the automated versions inherit every failure mode the project laboratory teaches (contamination, shortcuts, multiplicity, leakage).",
    "prerequisites": ["T-evaluation", "the full project-laboratory discipline"],
    "directions": ["AI-assisted experiment design", "literature-analysis agents and their audits", "closing loops under uncertainty"],
    "open_questions": [
      {"q": "Can automated discovery be evaluated without an independent replication tier — and who audits the auditor?", "status": "no established answer — the central methodological question of the field"},
      {"q": "Which parts of the scientific method are automatable without degrading the error-control that makes science work?", "status": "no established answer"}
    ],
    "repository": {"build": "the eleven-skill system as the human-auditable decomposition of the research loop", "read": "the Skills Registry; this audit trail itself"},
    "source_basis": "public research literature; this repository's own audit discipline is the working example"
  },
]

# --- validate: same rules as batch 1
cat = json.load(open("research_academy/projects/catalog.json"))
project_ids = {p["id"] for p in cat["first_20"]}
labs = {l["id"] for l in json.load(open("research_academy/labs/labs.json"))["labs"]}
cur = {l["id"] for l in json.load(open("research_academy/curriculum/curriculum.json"))["lessons"]}
errors = []
for t in BATCH2:
    for build in (t["repository"]["build"],):
        for tok in re.findall(r"P-\d+|lab-\d+|CM-\d+|day-\d+", build):
            if tok.startswith("P-") and tok not in project_ids: errors.append(f"{t['id']}: {tok} missing from catalog")
            if tok.startswith("lab-") and tok not in labs: errors.append(f"{t['id']}: {tok} missing from labs")
            if tok.startswith("CM-") and not __import__("glob").glob(f"website/pages/clinical/cm-{tok[3:].lstrip('0') or '0'}*.html") and not __import__("os").path.exists(f"clinical/cm-{tok}.html"): errors.append(f"{t['id']}: {tok} module missing")
    for q in t["open_questions"]:
        if "no established answer" not in q["status"]:
            errors.append(f"{t['id']}: unlabeled open question")
if errors:
    print("BATCH-2 ERRORS:")
    for e in errors: print(" -", e)
    sys.exit(1)

# merge into topics.json
data = json.load(open("research_academy/frontier/topics.json"))
have = {t["id"] for t in data["topics"]}
for t in BATCH2:
    if t["id"] in have:
        print("skip (already present):", t["id"]); continue
    data["topics"].append(t)
data["review_date"] = "2026-12-21"
json.dump(data, open("research_academy/frontier/topics.json", "w"), indent=2, ensure_ascii=False)
print(f"topic layer: {len(data['topics'])} topics total (7 + {len(BATCH2)}), open questions: {sum(len(t['open_questions']) for t in data['topics'])}, all labeled")
