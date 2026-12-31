# ARES — AI Research Universe

<p align="center">
  <img src="https://img.shields.io/badge/Release-v4.5%20(year--end%202026)-0052CC?style=for-the-badge&logo=git&logoColor=white" alt="Release Version" />
  <img src="https://img.shields.io/badge/License-MIT-28A745?style=for-the-badge&logo=open-source-initiative&logoColor=white" alt="MIT License" />
  <img src="https://img.shields.io/badge/Website-adilshamim8.github.io%2FARES-1B4332?style=for-the-badge&logo=githubpages&logoColor=white" alt="Website" />
</p>

> **An open-source learning and research environment** for understanding scientific research, AI engineering, clinical research, real-world evidence and regulatory science through practical experiments — a 50-day Research Academy, a 100-lesson FDA library, a clinical knowledge system with live experiments, six verified laboratories, and a 100-project laboratory (first 41, 39 executed with recorded results). Learn by doing: every experiment is seeded, every number is recorded, every claim is labeled for what it is.

**[→ Open the website](https://adilshamim8.github.io/ARES/)** · **[→ Start Day 1](https://adilshamim8.github.io/ARES/website/pages/day-01.html)** · **[→ The FDA Academy](https://adilshamim8.github.io/ARES/website/pages/fda.html)** *(PRs #1–#3 merged 2026-12-17 → 12-21: the full platform is deployed and verified live — every page checked in a real browser, not just HTTP 200; see [Current status](#current-implementation-status))*

> **FDA & real-world-data library:** 100 beginner-first lessons with primary-source references and practice blocks. A scheduled [link checker](tools/check_links.py) checks repository links weekly.

## What is ARES?

ARES began as an AI-assisted research-writing system (the v1–v3 era below: 11 skills, 5 evaluators, workflows, templates) and has grown into a **learning and research environment** — the [AI Research Universe](https://adilshamim8.github.io/ARES/) — that teaches the research process itself:

| Environment | What it is | Where |
|:---|:---|:---|
| **Research Academy** | The complete 50-day curriculum, all interactive — each lesson with a criterion assessment and a cumulative-project deliverable | [`website/pages/academy.html`](website/pages/academy.html) |
| **FDA Academy** | The 100-lesson FDA & real-world-data library, now with practice blocks (retrieval questions + exercises + mastery criteria) | [`research_paper_writing/10_FDA_REGULATORY/`](research_paper_writing/10_FDA_REGULATORY/README.md) · [site page](website/pages/fda.html) |
| **Clinical Knowledge System** | 9 interactive modules across epidemiology, real-world evidence, biostatistics, causal inference — each with a live seeded experiment | [site page](website/pages/clinical.html) |
| **Research Laboratory** | 6 experiments with independent reference implementations reproducing every number | [`website/pages/labs/lab-index.html`](website/pages/labs/lab-index.html) |
| **Project Laboratory** | The 100-project catalog: 42 documented — 39 executed with recorded results (37 on synthetic data, 2 on real data; none yet on a real model), 3 learner-executed protocols; maturity per project in the generated registry | [site page](website/pages/projects.html) · [`projects/`](projects/) |
| **Research Portfolio** | Your cumulative project assembled from device-local deliverables, with export | [`website/pages/portfolio.html`](website/pages/portfolio.html) |
| **The original ARES** | 11 skills, 5 evaluators, 5 workflows, 7 templates, 5 examples, the 148-file writing library — preserved byte-for-byte | [`skills/`](skills/) · [`evaluators/`](evaluators/) · [the library](research_paper_writing/) |

## Who is it for, and what can I learn?

- **Complete beginners** — no research background, no medical knowledge, minimal programming: the Academy starts at "what is a question?" and builds to an independently designed study.
- **Clinical and FDA-curious** — the FDA library + clinical system teach the regulatory and methodological layers together (what the agency says, and the statistics it presupposes).
- **AI researchers and engineers** — methodology first, then ML experiments (data leakage executed, a small transformer built and trained), research-agent evaluation, and the evaluator discipline.

**Do you need programming experience?** No — all site learning runs in a browser. The executed projects' code (Python, CPU-friendly, seeded) is for when you want to *see* the numbers reproduced.

## Three entry paths

### Path A — Complete beginner

Start with scientific reasoning and the 50-day Research Academy: [Day 1 — What is scientific research?](website/pages/day-01.html). Do the deliverables — the course is one cumulative project, and your saved artifacts become the portfolio.

### Path B — Clinical and FDA researcher

Start with the existing FDA curriculum and its clinical prerequisites: [the FDA Academy](website/pages/fda.html) → the [Clinical Knowledge System](website/pages/clinical.html) (the methodological layer the FDA lessons presuppose) → the [dataset lessons](research_paper_writing/10_FDA_REGULATORY/README.md) with their access tiers.

### Path C — AI researcher and engineer

Start with research methodology, AI experiments and research-agent evaluation: [the Academy's method core](website/pages/academy.html) (Days 1–24) → [Lab 06 — the executed data-leakage experiment](website/pages/labs/lab-06.html) → [Project 018 — the small transformer](projects/project-018/README.md) → [Project 019 — the evaluation harness](projects/project-019/README.md).

## Why Does ARES Exist?

Generic LLM prompt collections produce shallow summaries, hallucinated citations, and boilerplate prose that elite reviewers reject in minutes. ARES takes the opposite approach:

1. **Epistemic Depth Over Summaries** — every skill forces causal depth, hypothesis falsifiability, boundary-condition stress-testing, and a strict anti-summary standard.
2. **Multi-Agent Adversarial Peer Review** — simulates a hostile editorial board (Methodologist, Domain Expert, Logician, Communicator, Impact Assessor) *before* real reviewers see your work.
3. **Rigorous Quantitative Evaluators** — four independent 0–100 engines with numeric go/no-go gates: Novelty (≥70), Rigor (≥75), Clarity (≥80), Impact (≥75).
4. **Empirical Dataset Provenance** — every example and protocol cites **verified real-world datasets, trials, and DOI registries** (see [provenance section](#how-the-real-world-datasets-are-collected--verified)). Fabricated identifiers are treated as critical flaws and removed.
5. **Universal Venue Alignment** — native formatting blueprints for the world's most demanding publishers, checked against their current author guides.

---

## The System Map (Visual Overview)

```text
                                    ┌─────────────────────────────┐
                                    │   YOUR RESEARCH IDEA /       │
   YOU                             │   EXISTING DRAFT             │
                                    └──────────────┬──────────────┘
                                                   │
                                                   ▼
                         ┌───────────────────────────────────────────┐
                         │      MASTER_PROMPT.md  (ARIA v3.3)        │
                         │   Install once — the 5-step cognitive     │
      STEP 1 — INSTALL ─▶ │   engine that runs before every response  │
                         └───────────────────┬───────────────────────┘
                                             │
              ┌──────────────────────────────┼──────────────────────────────┐
              │                              │                              │
              ▼                              ▼                              ▼
   ┌────────────────────┐        ┌────────────────────┐        ┌────────────────────┐
   │   SKILLS (01–10)   │        │    WORKFLOWS (4)    │        │   TEMPLATES (7)    │
   │  Execute on demand │        │ End-to-end pipelines│        │ Venue-exact format │
   │  ACTIVATE: X       │        │ 28-wk / 30-day /    │        │ Nature, Science,   │
   │                    │        │ Interdisc. / Repl. │        │ NeurIPS, IEEE, ACM,│
   │ 01 Ideation        │        │                     │        │ Springer, arXiv    │
   │ 02 Literature      │        │                     │        └────────────────────┘
   │ 03 Methodology     │        │                     │
   │ 04 Data            │        │                     │
   │ 05 Writing         │        │                     │
   │ 06 Quality         │        │                     │
   │ 07 Journal          │        │                     │
   │ 08 Ethics          │        │                     │
   │ 09 Citation        │        │                     │
   │ 10 Impact          │        │                     │
   └─────────┬──────────┘        └─────────┬──────────┘
             │                             │
             ▼                             ▼
   ┌─────────────────────────────────────────────────┐
   │         EVALUATORS (0–100, with gates)          │
   │  Novelty ≥70 · Rigor ≥75 · Clarity ≥80 · Impact ≥75
   └───────────────────────┬─────────────────────────┘
                           ▼
   ┌─────────────────────────────────────────────────┐
   │              SUBMISSION-READY PAPER               │
   │        (+ rebuttals, cover letters, policy       │
   │         briefs, and follow-up agenda)            │
   └─────────────────────────────────────────────────┘
```

---

## Beginner's Step-by-Step Guide

**Never used an AI assistant for research? Follow exactly these five steps.**

### Step 1 — Get the system (2 minutes)

```bash
# Clone the repository to your computer
git clone https://github.com/AdilShamim8/ARES.git
cd ARES
```

*(Or click the green **Code → Download ZIP** button on GitHub if you don't use git.)*

### Step 2 — Install ARIA (2 minutes)

Open [`MASTER_PROMPT.md`](MASTER_PROMPT.md) and copy **everything inside the boxed prompt block**. Then either:

- **Claude Projects (recommended):** Create a new project in Claude → paste the block into **Project Instructions** → add your domain papers to **Project Knowledge**. ARIA stays active in every chat inside the project.
- **Plain chat:** Paste the block as the **very first message** of a new conversation.

### Step 3 — State your topic (1 minute)

Tell the system what you are working on — be specific:

> *"I'm working on sample-efficient graph neural networks for drug-target affinity prediction, targeting Nature Machine Intelligence."*

No topic yet? Just say: *"Help me find a high-novelty research question in [field]."*

### Step 4 — Activate skills like switches

Type one command, get one structured deliverable:

```
ACTIVATE: IDEATION      →  gap analysis + novelty certificate (0–100)
ACTIVATE: LITERATURE    →  systematic review + citation cartography
ACTIVATE: METHODOLOGY   →  experimental design + pre-registration
ACTIVATE: DATA          →  statistical audit + publication figures
ACTIVATE: WRITING       →  section-by-section drafting engine
ACTIVATE: QUALITY       →  5-reviewer adversarial review + meta-review
ACTIVATE: JOURNAL       →  venue decision matrix + cover letter
ACTIVATE: ETHICS       →  integrity, IRB & compliance checklist
ACTIVATE: CITATION      →  balanced, hallucination-free bibliography
ACTIVATE: IMPACT        →  press release, policy brief, social threads
```

### Step 5 — Iterate until the gates are green

Run the evaluators, check the 0–100 scores, fix what the reviewers-in-simulation found, and repeat. A typical full paper follows this loop:

```
IDEATION → LITERATURE → METHODOLOGY → (run your study) → DATA
        → WRITING → QUALITY → JOURNAL → CITATION → submit
```

**That's it.** The rest of this README is a reference map of what each command produces.

---

## Repository Architecture

```
ARES/
├── README.md                              ← You are here — system overview & master index
├── MASTER_PROMPT.md                       ← ARIA master cognitive system prompt (install first)
├── SETUP.md                               ← Installation, best practices & verified journal data
├── ARES_MASTER_REPO.md                    ← Consolidated single-file reference manual
│
├── skills/                                ← 11 research mastery engines (10 research + interview excellence)
│   ├── 01_ideation/                       ← Breakthrough question & gap discovery
│   ├── 02_literature_command/             ← Systematic review & citation synthesis
│   ├── 03_methodology_architect/          ← Experimental design & threat modeling
│   ├── 04_data_intelligence/             ← Statistical analysis & visual grammar
│   ├── 05_writing_excellence/             ← Publication-grade scientific prose
│   ├── 06_quality_fortress/               ← Conference-grade review, 11-dim audit & VLM
│   ├── 07_journal_strategy/               ← Venue selection & cover letter strategy
│   ├── 08_ethics_compliance/              ← Research integrity, IRB & compliance
│   ├── 09_citation_mastery/              ← Citation cartography & balance
│   ├── 10_impact_amplifier/              ← Post-publication dissemination & policy
│   └── 11_interview_excellence/         ← Skill 11 (v3.3): qualitative & mixed methods
│
├── evaluators/                            ← 5 evaluator rubrics (4 quantitative + 1 qualitative)
│   ├── NOVELTY_SCORE_RUBRIC.md            ← 5-axis 0–100 novelty rubric   (gate: ≥70)
│   ├── RIGOR_RUBRIC.md                    ← 5-axis 0–100 rigor rubric     (gate: ≥75)
│   ├── CLARITY_ANALYZER.md                ← 6-axis 0–100 clarity rubric   (gate: ≥80)
│   ├── IMPACT_PREDICTOR.md                ← 5-axis 0–100 impact predictor (gate: ≥75)
│   └── QUALITATIVE_RIGOR_RUBRIC.md       ← (v3.3) gate ≥75 for qualitative strands
│
├── workflows/                             ← End-to-end execution pipelines
│   ├── FULL_PAPER_WORKFLOW.md             ← 28-week A-to-Z manuscript lifecycle
│   ├── RAPID_PUBLICATION.md               ← 30-day fast-track protocol
│   ├── INTERDISCIPLINARY.md               ← Cross-domain translation framework
│   ├── REPLICATION_STUDY.md               ← Pre-registered replication protocol
│   └── QUALITATIVE_INTERVIEW_STUDY.md     ← (v3.3) Interview study: 10 weeks, 10 gates
│
├── templates/                             ← Production manuscript templates by venue
│   ├── Nature_Family.md                   ← Nature & Nature Portfolio (2,500–4,300 words, 6–8 pages)
│   ├── Science.md                         ← Science (AAAS) research articles & reports
│   ├── NeurIPS_ICML_ICLR.md               ← Top-tier ML conference formats (9-page NeurIPS 2026)
│   ├── IEEE.md                            ← IEEE Transactions double-column specifications
│   ├── ACM.md                             ← ACM SIGCONF & TOCS format guidelines
│   ├── Springer.md                        ← Springer LNCS & journal standards
│   └── arXiv.md                           ← High-impact open preprint formatting
│
├── examples/                              ← Worked exemplar papers with real datasets
│   ├── computer_science.md                ← CS/AI: MENTOR LLM Reasoning (GSM8K, SVAMP, StrategyQA)
│   ├── biomedical.md                      ← Biomed: CRISPR HSC Off-Target (NCT03745287, BCL11A)
│   ├── social_science.md                  ← SocSci: Social Media Deliberation (N=1,500, DCI, DQI)
│   ├── interdisciplinary.md               ← Interdisc.: BioPhysiFold AI Drug Design (ChEMBL, PDB)
│   └── qualitative_interviews.md          ← (v3.3) Qualitative: Mothers Alone (UKDS SN 5072)
│
└── research_paper_writing/                ← Learning library: worldwide courses, videos, books,
    ├── 00_GETTING_STARTED/                ←   mentors & tools for research paper writing
    ├── 01_COURSES/                        ←   28 verified course profiles (Stanford, École
    ├── 02_VIDEO_COURSES/                  ←   Polytechnique, Nature, Elsevier, Wiley, CDC…)
    ├── 03_BOOKS/                          ←   10 canonical books (Gastel & Day, Schimel…)
    ├── 04_FREE_GUIDES/                    ←   9 free guides (Purdue OWL, Phrasebank…)
    ├── 05_MENTORSHIP/                     ←   5 mentorship programs (AuthorAID…)
    ├── 06_TOOLS/                          ←   14 software tools + comparison matrix
    ├── 07_SECTION_GUIDES/                 ←   14 manuscript-section guides
    ├── 08_LEARNING_PATHS/                 ←   8 career-stage learning paths
    ├── 09_SOURCE_VERIFICATION/            ←   audit trail: how every fact was verified
    └── 10_FDA_REGULATORY/                 ←   100 beginner-first FDA & real-world-data lessons
```

---

## The 11 Research Skills

Each skill directory contains an authoritative `SKILL.md` plus specialized modular prompts and actionable checklists:

| Skill | Module Name | Primary Objective | Activation Command | Key Deliverables |
|:---:|:---|:---|:---|:---|
| **01** | [Ideation Engine](skills/01_ideation/SKILL.md) | Formulate high-novelty, falsifiable research questions | `ACTIVATE: IDEATION` | Gap Analysis Matrix, Hypothesis Forge, Novelty Score |
| **02** | [Literature Command](skills/02_literature_command/SKILL.md) | Synthesize vast corpuses without descriptive summaries | `ACTIVATE: LITERATURE` | Systematic Review Protocol, Citation Cartography |
| **03** | [Methodology Architect](skills/03_methodology_architect/SKILL.md) | Build bulletproof experimental designs & pre-registrations | `ACTIVATE: METHODOLOGY` | Threat-to-Validity Matrix, Statistical Power Plan |
| **04** | [Data Intelligence](skills/04_data_intelligence/SKILL.md) | Extract deep statistical signal & design publication figures | `ACTIVATE: DATA` | Effect Size Architecture, Publication Figure Specs |
| **05** | [Writing Excellence](skills/05_writing_excellence/SKILL.md) | Draft prose that compels reviewers from line one | `ACTIVATE: WRITING` | Abstract Blueprint, Introduction Arc, Discussion Defense |
| **06** | [Quality Fortress](skills/06_quality_fortress/SKILL.md) | Conference-grade peer review, 11-dimension audit, VLM visual review & PeerRead 100-pool benchmark | `ACTIVATE: QUALITY` | 11-Dim Audit, VLM Figure Aesthetics, PeerRead Relative Rank (reported figure, audited in P-035), Meta-Review |
| **07** | [Journal Strategy](skills/07_journal_strategy/SKILL.md) | Optimize venue selection, editorial pitch & cover letters | `ACTIVATE: JOURNAL` | Venue Decision Matrix, Editor Cover Letter Blueprint |
| **08** | [Ethics & Compliance](skills/08_ethics_compliance/SKILL.md) | Guarantee integrity, transparency, IRB, and dual-use safety | `ACTIVATE: ETHICS` | Compliance Checklist, Data Management Plan (FAIR) |
| **09** | [Citation Mastery](skills/09_citation_mastery/SKILL.md) | Engineer comprehensive, balanced, and strategic citations | `ACTIVATE: CITATION` | Citation Balance Audit, Recency & Lineage Mapping |
| **10** | [Impact Amplifier](skills/10_impact_amplifier/SKILL.md) | Drive post-publication citations, policy translation & media | `ACTIVATE: IMPACT` | Science Communication Brief, Policy Translation Memo |
| **11** | [Interview Excellence](skills/11_interview_excellence/SKILL.md) | Qualitative & mixed-methods studies: guides, sampling & saturation, thematic analysis, COREQ/SRQR, trustworthiness | `ACTIVATE: INTERVIEW` | Interview Guide, Saturation Plan, Codebook, COREQ Table |

---

## Quantitative Evaluator Suite (0–100 Rubrics)

ARES ships a dedicated evaluation suite in [`evaluators/`](evaluators/) to audit manuscripts before submission — four quantitative rubrics plus the qualitative-rigor rubric for interview and mixed-methods work. Every evaluator computes a weighted score out of 100 with explicit go/no-go acceptance gates:

```
                  ┌───────────────────────────────┐
                  │    ARES EVALUATION SUITE      │
                  └───────────────┬───────────────┘
                                  │
         ┌────────────────┬───────┴────────┬────────────────┐
         ▼                ▼                ▼                ▼
  NOVELTY SCORE      RIGOR SCORE     CLARITY SCORE    IMPACT PREDICTION
   (Rubric ≥70)    (Rubric ≥75)    (Rubric ≥80)      (Rubric ≥75)
         │                │                │                │
         └────────────────┼────────────────┴────────────────┘
                                  │
                                  ▼
                     [PEER REVIEW SUBMISSION GATE]
```

### 1. [Novelty Score Rubric](evaluators/NOVELTY_SCORE_RUBRIC.md)
- **5 weighted dimensions**: Conceptual Novelty (25%), Methodological Novelty (25%), Empirical Novelty (20%), Translational Utility (15%), Interdisciplinary Synthesis (15%).
- **Gate for top-tier venues**: score **≥ 70/100**.

### 2. [Rigor Rubric](evaluators/RIGOR_RUBRIC.md)
- **5 weighted dimensions**: Internal & External Validity (25%), Statistical Power & Inference (25%), Reproducibility & Open Science (20%), Baseline Fairness (15%), Boundary Conditions (15%).
- **Mandatory submission threshold**: **≥ 75/100**.

### 3. [Clarity Analyzer](evaluators/CLARITY_ANALYZER.md)
- **6 dimensions**: Macro-Structure (20%), Sentence-Level Micro-Clarity (20%), Cognitive Load (15%), Visual Grammar (15%), Terminology Precision (15%), Abstract Calibration (15%).
- **Target standard**: **≥ 80/100**.

### 4. [Impact Predictor](evaluators/IMPACT_PREDICTOR.md)
- **5 dimensions**: Theoretical Influence (25%), Method & Tool Adoption (25%), Cross-Disciplinary Diffusion (20%), Translational & Policy Utility (15%), Field-Shaping Longevity (15%).
- **High-impact trajectory**: **≥ 75/100**.

### 5. [Qualitative Rigor Rubric](evaluators/QUALITATIVE_RIGOR_RUBRIC.md)
- **5 weighted dimensions**: Sampling & Saturation (25%), Instrument & Conduct (20%), Analytic Process & Audit Trail (25%), Trustworthiness Evidence (15%), Reporting & Provenance (15%).
- **Gate for qualitative/mixed strands**: **≥ 75/100** — anchors: Guest 2006, Hennink 2017, Malterud 2016, Braun & Clarke 2006/2021, Tong 2007 (COREQ), O'Brien 2014 (SRQR), Nowell 2017, Guba & Lincoln 1985.

---

## Conference-Grade Expert Paper Review (Skill 06)

[`skills/06_quality_fortress/`](skills/06_quality_fortress/) evaluates manuscripts at the level of senior area chairs and editorial boards. It accepts **LaTeX (`.tex`), PDF (`.pdf`), Word (`.docx`), and Markdown (`.md`)**, and runs a security scan, an 11-dimension technical audit with VLM figure inspection, and a PeerRead-calibrated competitiveness score:

```
                  ┌───────────────────────────────┐
                  │    MANUSCRIPT SUBMISSION      │
                  │   (.tex, .pdf, .docx, .md)    │
                  └───────────────┬───────────────┘
                                  │
         ┌────────────────────────┼────────────────────────┐
         ▼                        ▼                        ▼
  SECURITY SCAN            11-DIMENSION & VLM       EMPIRICAL DATASET
• Prompt-injection       • Logic & Claims         • PeerRead (14,784 drafts)
• Unicode Cf / zero-width• Cross-table consistency• PeerRead claim audited (P-035)
• Double-blind leaks     • VLM Figure Aesthetics  • AAAI 2026 calibration
• Metadata sanitation    • Math notation clashes  • NeurIPS 21-pt checklist
         │                        │                        │
         └────────────────────────┼────────────────────────┘
                                  ▼
                 ┌─────────────────────────────────┐
                 │  MULTI-AGENT CONSENSUS MATRIX   │
                 │   & RELATIVE RANK SCORE (R_comp)│
                 └─────────────────────────────────┘
```

### The 11-Dimension Audit Framework
**[A]** Logic & Argumentation · **[B]** Empirical Rigor & Cross-Table Consistency · **[C]** Writing Quality & Rhetorical Momentum · **[D]** Citation Cartography (zero hallucinated references) · **[E]** Mathematical & Notational Integrity · **[F]** Double-Blind & Anonymity Compliance · **[G]** Venue Formatting & Standards · **[H]** Academic Tone Purity & Anti-AI Smell · **[I]** Narrative Structure & Hierarchy · **[J]** Reviewer Red Flags & Puffery · **[K]** Visual & Figure Aesthetics (VLM multi-modal: ≥300 DPI, colorblind-safe palettes, 30-second caption rule).

### Multi-Platform Activation Triggers
`ACTIVATE: QUALITY` · `review my paper` · `审稿` · `@ai-review`

Full operational guide with before/after case studies: [`skills/06_quality_fortress/expert_paper_reviewer.md`](skills/06_quality_fortress/expert_paper_reviewer.md)

---

## Production Workflows

Five end-to-end pipelines in [`workflows/`](workflows/):

| Workflow | Timeline | Use When |
|:---|:---|:---|
| **[Full Paper Lifecycle](workflows/FULL_PAPER_WORKFLOW.md)** | 28 weeks, 8 phases | You have a topic and want the maximum-quality A-to-Z pipeline |
| **[Rapid Publication](workflows/RAPID_PUBLICATION.md)** | 30 days | A breakthrough result needs a priority claim without sacrificing rigor |
| **[Interdisciplinary Innovation](workflows/INTERDISCIPLINARY.md)** | Stage-gated | Your work bridges two fields and must satisfy reviewers from both |
| **[Replication & Extension](workflows/REPLICATION_STUDY.md)** | Stage-gated | You are replicating prior work and need pre-registration + equivalence testing |
| **[Qualitative Interview Study](workflows/QUALITATIVE_INTERVIEW_STUDY.md)** | 10 weeks, 10 gates | Your study collects interview or focus-group data — the full pipeline from guide to COREQ |

```
FULL PAPER (28 weeks):   Idea ──▶ Review ──▶ Design ──▶ Pre-reg ──▶ Draft ──▶ Audit ──▶ Submit
RAPID (30 days):         Day 1–3 triage ──▶ Day 4–10 core build ──▶ Day 11–20 draft ──▶ Day 21–30 polish
INTERDISCIPLINARY:       Bridge scan ──▶ Dual-audit ──▶ Shared vocabulary ──▶ Joint methods
REPLICATION:             Pre-register ──▶ Power analysis ──▶ Direct run ──▶ Equivalence test ──▶ Publish
```

---

## Walkthrough Examples & Real-World Provenance

Unlike synthetic tutorials that use dummy variables, ARES features complete, end-to-end exemplar manuscripts in [`examples/`](examples/) grounded in **real, verifiable datasets, clinical trials, and literature**:

| Domain | Exemplar | Research Question | Verified Real-World Data | Verified Primary Sources |
|:---|:---|:---|:---|:---|
| **Computer Science** | [`computer_science.md`](examples/computer_science.md) | *MENTOR: Metacognitive Self-Regulation for Enhanced LLM Reasoning* | **GSM8K** (arXiv:2111.03797), **SVAMP** (arXiv:2103.07191), **StrategyQA** (DOI: 10.1162/tacl_a_00370), **ProofWriter** (Findings ACL 2021), **BIG-bench Hard** (arXiv:2210.09261) | Kang et al. PeerRead (arXiv:1804.09635); Flavell (1979) DOI: 10.1037/0003-066X.34.10.906 |
| **Biomedical** | [`biomedical.md`](examples/biomedical.md) | *Disease-State-Dependent CRISPR Editing Landscapes in Sickle Cell HSCs* | **ClinicalTrials.gov NCT03745287** (CTX001 SCD trial), **GUIDE-seq** (DOI: 10.1038/nbt.3117), **BCL11A +58 erythroid enhancer** | Frangoul 2021 (DOI: 10.1056/NEJMoa2031054), Frangoul 2024 (DOI: 10.1056/NEJMoa2309676), Newby 2021 (DOI: 10.1038/s41586-021-03609-w), Cameron 2017 (DOI: 10.1038/nmeth.4284) |
| **Social Science** | [`social_science.md`](examples/social_science.md) | *Unraveling the Mechanisms: How Social Media Degrades Democratic Deliberation* | **1,124-paper PRISMA corpus**, **three-experiment pre-registration (N=1,500)**, **Discourse Quality Index** (Steenbergen et al. 2003) | Bail 2018 (DOI: 10.1073/pnas.1804840115), Vosoughi 2018 (DOI: 10.1126/science.aap9559), Steenbergen 2003 (DOI: 10.1057/palgrave.cep.6110002) |
| **Qualitative** | [`qualitative_interviews.md`](examples/qualitative_interviews.md) | *Mothers Alone: Secondary Analysis of a Real Interview Archive* | **UK Data Service SN 5072** (DOI: 10.5255/UKDA-SN-5072-1), **116 Marsden interviews** (count per the published secondary-analysis abstract), Timescapes-archive methods | Braun & Clarke 2006 (DOI: 10.1191/1478088706qp063oa), Malterud 2016 (DOI: 10.1177/1049732315617444), Tong 2007 (DOI: 10.1093/intqhc/mzm042) |
| **Interdisciplinary** | [`interdisciplinary.md`](examples/interdisciplinary.md) | *BioPhysiFold: Biophysically-Informed Foundation Models for Drug Discovery* | **ChEMBL Release 37** (2.92M compounds, live-verified Oct 2026), **ZINC20** (DOI: 10.1021/acs.jcim.0c00675), **PubChem** (DOI: 10.1093/nar/gkaa971), **PDBbind v2020** (DOI: 10.1021/acs.accounts.6b00491), **MoleculeNet** (DOI: 10.1039/c7sc02664a) | Stokes 2020 (DOI: 10.1016/j.cell.2020.01.021), Satorras 2022 (DOI: 10.1038/s41467-022-29939-5), Walters & Barzilay 2021 (DOI: 10.1021/acs.accounts.0c00699) |

---

## How the Real-World Datasets Are Collected & Verified

Every empirical number in ARES is traceable to a public dataset, registry, or published paper. This is **how each source was collected, and how you can re-verify every one of them today**:

### The review-calibration datasets (Quality Fortress)

| # | Dataset | What it contains | How it was collected | How to verify (last verified 30 Oct 2026) |
|:---:|:---|:---|:---|:---|
| 1 | **PeerRead** (Kang et al., NAACL 2018, arXiv:1804.09635) | 14,784 paper drafts with accept/reject decisions from ICLR 2017, NeurIPS 2013–2017, ACL 2017; 10.7K drafts include full expert textual reviews | Scraped from public conference proceedings and review archives by the Allen Institute for AI | `github.com/allenai/peerread` · `arxiv.org/abs/1804.09635` |
| 2 | **PeerRead ICLR 2017 claim audit** (P-035) | 427 real submissions with accept/reject decisions; a reviewer-score heuristic alone orders them at **97.8%** pairwise accuracy — the earlier **83.8%** engine figure is *reported, not reproduced* (no code, pools or split stored) and sits below that baseline | Fetched at run time, pinned to commit `9bb3775`, SHA-256 recorded in the manifest; bootstrap intervals over 1,000 pools | `projects/project-035/` (rerun reproduces the committed manifest) |
| 3 | **AAAI 2026 reviewer calibration** | Reviewer guidelines, score distributions, decision boundaries from the 40th AAAI conference (Singapore, January 20–27, 2026) | Reverse-engineered from published AAAI 2026 review forms and meta-review records | `aaai.org/conference/aaai/aaai-26/` |
| 4 | **OpenReview venue pools** | Public reviews for ICLR/NeurIPS/ICML/CoRL, 2020–2026 | Downloaded via the OpenReview API | `openreview.net` |
| 5 | **NeurIPS Reproducibility Checklist** (Pineau et al., JMLR 2021) | The standardized 21-point reproducibility audit (assumptions, proofs, compute, error bars, splits) | Published JMLR paper from the NeurIPS reproducibility program | Search "Improving Reproducibility in Machine Learning Research, Pineau, JMLR" |
| 6 | **S2ORC & SciCite** (Lo et al., ACL 2020; Cohan et al., NAACL 2019) | 81M+ full-text papers with classified citation intents (background / method / result) | Semantic Scholar corpus release + citation-intent crowdsourcing | `github.com/allenai/s2orc` · `github.com/allenai/scicite` |

### The exemplar-paper datasets (examples/)

| Dataset | Access point | Verified size / fact | Live check |
|:---|:---|:---|:---|
| GSM8K | `github.com/openai/grade-school-math` | 8,500 grade-school math problems | arXiv:2111.03797 |
| StrategyQA | `allenai.org/data/strategyqa` | 2,780 implicit multi-hop questions | DOI: 10.1162/tacl_a_00370 |
| CTX001 trial | `clinicaltrials.gov/study/NCT03745287` | Phase 1/2/3 CRISPR SCD trial (Vertex) — **completed** | ClinicalTrials.gov API |
| ChEMBL | `ebi.ac.uk/chembl` | Release 37 (May 2026): 2,921,148 distinct compounds, 24.5M activities | `ebi.ac.uk/chembl/api/data/status.json` |
| ZINC20 | `zinc20.docking.org` | Ultralarge purchasable chemical database (lead-like tranche MW 250–350) | DOI: 10.1021/acs.jcim.0c00675 |
| PubChem | `pubchem.ncbi.nlm.nih.gov` | 110M+ compounds; bioactive subsets used in the exemplar | DOI: 10.1093/nar/gkaa971 |
| PDBbind | `pdbbind.org.cn` (v2020 free tier) | v2020 = last freely accessible release; refined set of high-quality complexes | `pdbbind-plus.org.cn` |

### Verification policy

- **DOIs** are resolved against `doi.org` and Crossref; unregistered or mismatched DOIs are treated as *critical flaws* and corrected or removed (this release fixed six).
- **Trial IDs** are resolved against the ClinicalTrials.gov API.
- **Database versions and sizes** are confirmed against live vendor APIs (ChEMBL, PDBbind) — never from memory.
- **Journal metrics** are taken from the latest JCR release and publisher metric pages (see [`SETUP.md`](SETUP.md) for the verified table).
- **Illustrative placeholders** (e.g., a demo pre-registration DOI inside an example) are explicitly labeled `ILLUSTRATIVE` so they can never be mistaken for real registrations.

---

## The Research Paper Writing Learning Library

New in v3.5, the [FDA & real-world-data library](research_paper_writing/10_FDA_REGULATORY/README.md) adds the regulatory layer: 100 short lessons from *what the FDA is* through the RWD/RWE guidance set to verified datasets and learning resources, each with the primary source one click away.

ARES automates the production of papers; the [`research_paper_writing/`](research_paper_writing/) folder educates the person driving it — **beginner-first, built around two documents**: [`THE_WRITING_ROADMAP.md`](research_paper_writing/THE_WRITING_ROADMAP.md), the end-to-end manual for how to write every part of a paper (every rule taken from the verified courses, videos, and books, with sources named), and the [12-step program](research_paper_writing/00_GETTING_STARTED/00_START_HERE.md) — twelve steps across three phases (Foundations → Write the paper → Finish and submit), eight weeks part-time, each step with hands-on exercises, fill-in templates, and an exit test that gates the next step. Behind them sits a worldwide reference library of **148 files** — every course rating, module count, price, and subscriber figure read from the live web on **5 November 2026** and documented in a full verification audit trail ([`research_paper_writing/09_SOURCE_VERIFICATION/`](research_paper_writing/09_SOURCE_VERIFICATION/)).

| Folder | Files | Highlights |
|:---|:---:|:---|
| [`01_COURSES/`](research_paper_writing/01_COURSES/) | 28 | Stanford *Writing in the Sciences* (4.9★, 9,859 reviews), École Polytechnique project course, UC Irvine specialization, Nature Masterclasses, Elsevier/Wiley academies, CDC/TEPHINET, MIT OCW, AuthorAID/Rising Scholars |
| [`02_VIDEO_COURSES/`](research_paper_writing/02_VIDEO_COURSES/) | 20 | The **Ref-n-Write 9-video playlist** (the library's anchor, with one study-note file per video) + expert channels recommended by university writing centers, incl. the Gibbs interview-lecture series |
| [`03_BOOKS/`](research_paper_writing/03_BOOKS/) | 10 | Gastel & Day 9th ed., Schimel, Alley, Wallwork, Glasman-Deal, Heard, Williams & Bizup, Swales & Feak, Kvale & Brinkmann, Braun & Clarke |
| [`04_FREE_GUIDES/`](research_paper_writing/04_FREE_GUIDES/) | 9 | Purdue OWL, Duke Graduate School, Manchester Academic Phrasebank, IEEE Author Center, EQUATOR Network |
| [`05_MENTORSHIP/`](research_paper_writing/05_MENTORSHIP/) | 5 | AuthorAID (free, LMIC), Grad Coach, The Page Doctor, Nature editor workshops, Editage Insights |
| [`06_TOOLS/`](research_paper_writing/06_TOOLS/) | 32 | Ref-n-Write, Paperpal, SciSpace, Overleaf, Zotero + comparison matrix, the 2026 QDA shelf (NVivo, ATLAS.ti, MAXQDA, Quirkos, Dedoose, Delve, CoLoop), the Dec 2026 AI additions (Elicit, Consensus, Connected Papers, Inciteful, ResearchRabbit, Rayyan, Scite, Covidence, DistillerSR, Jenni, Writefull, Looppanel, Marvin, Powerdrill), and the pipeline layer (Otio, Scholarcy, Prolific, local Whisper) |
| [`07_SECTION_GUIDES/`](research_paper_writing/07_SECTION_GUIDES/) | 14 | One guide per manuscript section, each paired to its video + ARES skill, incl. interviews & qualitative methods |
| [`08_LEARNING_PATHS/`](research_paper_writing/08_LEARNING_PATHS/) | 8 | Undergraduate → PhD/ECR → specialist paths (ESL, clinical, engineering, qualitative) + 30-day sprint |

Start with [`research_paper_writing/README.md`](research_paper_writing/README.md) — its "ten fastest picks" gets you moving in under an hour.

---

## Publisher & Venue Templates

Structural blueprints in [`templates/`](templates/) reflecting the current editorial criteria of global publishers (limits checked against author guides, October 2026):

- [`Nature_Family.md`](templates/Nature_Family.md) — *Nature* Articles: ~2,500 words (6 pages) to ~4,300 words (8 pages), Methods ≤3,000 words, summary paragraph ≤200 words, modular display items.
- [`Science.md`](templates/Science.md) — *Science* (AAAS) Research Articles (~4,500 words) & Reports (~2,500 words), Methods excluded from Science word counts.
- [`NeurIPS_ICML_ICLR.md`](templates/NeurIPS_ICML_ICLR.md) — single-column 9-page main-text limit (NeurIPS 2026), proofs & error bars, Broader Impact / Ethics statements.
- [`IEEE.md`](templates/IEEE.md) — *IEEE Transactions* two-column format, formal math, complexity analysis.
- [`ACM.md`](templates/ACM.md) — ACM SIGCONF/TOCS formats, CCS concepts, artifact badges.
- [`Springer.md`](templates/Springer.md) — LNCS and Springer Nature monograph standards.
- [`arXiv.md`](templates/arXiv.md) — preprint architecture that maximizes citation velocity.

---

## Skill Combination & Activation Matrix

Combine skills sequentially to match your stage in the research lifecycle:

| Research Objective | Recommended Skill Pipeline | Target Outcome |
|:---|:---|:---|
| **Starting from scratch** | `IDEATION` → `LITERATURE` → `METHODOLOGY` | Bulletproof, high-novelty research design |
| **Data collected, ready to write** | `DATA` → `WRITING` → `QUALITY` | Transform raw results into an executive first draft |
| **Pre-submission audit** | `QUALITY` → `JOURNAL` → `CITATION` | 4-reviewer adversarial audit & formatted submission package |
| **Addressing reviewer rejections / R&R** | `QUALITY (Revision Mode)` → `JOURNAL` | Point-by-point rebuttal matrices and revised text |
| **Post-acceptance outreach** | `IMPACT` | Press releases, policy briefs, social threads |
| **Full paper pipeline** | All 11 skills in sequence (01 → 11) | Comprehensive manuscript for the target venue |

---

## ARIA Cognitive Architecture & Quality Floor

Every activation runs the **ARIA 5-Step Cognitive Architecture** before producing output:

```
[STEP 1: SUMMIT SCAN]      → Benchmark against the top 3 papers in the domain over the last 5 years.
[STEP 2: GAP ANALYSIS]     → Identify the critical delta between the current state and the benchmark.
[STEP 3: NON-OBVIOUS BRIDGE]→ Formulate non-trivial, cross-domain insights rather than incremental fixes.
[STEP 4: ADVERSARIAL TEST] → Subject every claim to harsh Reviewer-2 stress tests to preempt critiques.
[STEP 5: SYNTHESIS]        → Integrate multi-disciplinary lenses (physics, economics, ML, biology).
```

### The ARES Quality Floor
- **Evidence Integrity**: every empirical assertion cites reproducible data or is explicitly marked as an untested hypothesis.
- **Methodological Determinism**: experimental steps are precise enough for independent third-party replication.
- **Figure Storytelling**: every chart is fully interpretable by a domain specialist in under 30 seconds.
- **Anti-Summary Standard**: literature reviews synthesize conceptual tension — never produce chronological lists.

---

## Claude Desktop & Claude Projects Setup

### Option A: Claude Projects (recommended)
1. In Claude, navigate to **Projects** → create a new project (e.g., *"Research Excellence — [Your Project]"*).
2. Paste [`MASTER_PROMPT.md`](MASTER_PROMPT.md) into **Project Instructions**.
3. Upload your domain papers, preprints, and dataset documentation into **Project Knowledge**.
4. Start every chat with an activation trigger (e.g., `ACTIVATE: IDEATION`).

### Option B: Claude Desktop / Web
1. Start a new conversation.
2. Paste the ARIA master prompt from [`MASTER_PROMPT.md`](MASTER_PROMPT.md) as the first message.
3. Follow with your research objective and skill triggers.

For API deployments, memory optimization, troubleshooting, and the verified journal quick-reference: [`SETUP.md`](SETUP.md).

---

## Current implementation status

**Where things stand (2026-12-31, verified from the repository tree by `scripts/audit_counts.py` and `tests/test_registry.py`):**

- The 50-day Academy is **complete: all 50 lessons interactive** (honest label: `mission-spec-original` — the 50-day source PDF was never supplied to this repository; lessons are built to the mission specification, with a source-fidelity audit pending that PDF's arrival).
- The FDA library's **100 lessons each carry a practice block** (retrieval questions, exercise, mastery criterion) — added 2026-12-17, grounded in each lesson's own content.
- The clinical system's 9 modules are **interactive with live experiments**; every module's numbers were independently verified at construction.
- The project laboratory: **42 of the staged 100** — 39 executed and verified (results in `projects/*/results.json`, seeds fixed, one-command reproduction), 3 honest learner-executed protocols. The 2026-12-20 batch (P-021..026) is the ML-evaluation core (calibration, distribution shift, shortcut learning, multiple-testing correction, contamination detection, baseline comparison); the 2026-12-21 batch (P-027..034) adds reasoning evaluation, low-resource LM, bandit exploration, bootstrap coverage, ablation attribution, retrieval evaluation, evaluator agreement, and citation-verification economics.
- 6 laboratories, each with a reference implementation reproducing its numbers; CI runs the full stack on every push (HTML validation of all 75 site pages, 1,446 HTML + 1,200+ Markdown links locally, remote links with every verdict path force-tested, project-registry and count-consistency gates, curriculum consistency, graph validation, lab reference computations, evaluator regression, and a 78-check browser suite with axe WCAG audits).
- **Deployed site**: the full platform (PR #1 merged into `main` on 2026-12-17; verified serving live on 2026-12-20; the homepage front door rewritten to the platform identity, and the deployed site passing an axe-core WCAG 2A/AA audit with 0 violations after two contrast fixes).
- **Known limitations, stated**: the 50-day PDF absent (content honestly labeled); no O'Reilly full-text access in the development workspace (the book registry records honest access statuses); **two projects (P-035 on PeerRead ICLR 2017, P-041 on ClinicalTrials.gov; both pinned and hashed) have been executed on real data** (maturity level 5 of 7); the other 31 experiments run on synthetic data with declared assumptions (level 4), and **no project has yet been executed on a real model**; the PeerRead "83.8%" figure quoted by Skill 06 is a reported number with no reproduction artifacts in this repository and is labeled as such; Lighthouse performance is unmeasured.

**Counts (derived from the tree, not hand-maintained — rerun `python3 scripts/audit_counts.py`):** 503 Markdown documents · library 248 content files (148 writing + 100 FDA) · 11 skills (54 files, cross-linked in the integration registry) · 5 evaluators · 5 workflows · 7 templates · 5 examples · 50 lessons · 100 FDA lessons · 9 clinical modules · 6 labs · 75 site pages · 42 documented projects (39 executed, all synthetic; 3 protocols) · 16 frontier topics. The project numbers are enforced by `tests/test_registry.py`: README, homepage and projects pages must agree with the registry.

---

## Version History

| Version | Date | Highlights |
|:---:|:---|:---|
| **v4.4** | **December 21, 2026** | **Day-2 release hardening, merged as PR #3 (18 commits):** CI's link gate fixed for fda.gov's network-dependent 404s (Wayback corroboration); P-024's non-reproducible seed (`hash()`) found and fixed; experiments P-027…P-39 executed and recorded (reasoning evaluation, low-resource LM, bandits, bootstrap coverage, ablation attribution, retrieval evaluation, evaluator agreement, citation verification); frontier topics doubled to 16; device-local progress extended to the FDA, clinical and projects pages. | |
| **v4.3-live** | **December 17–20, 2026** | **The platform release: PR #1 merged into `main` (433 commits) and deployed — GitHub Pages built at the merge commit; the Academy, FDA Academy, Clinical Knowledge System, Project Laboratory, laboratories and portfolio all verified serving live (HTTP 200) on 2026-12-20.** Day-1 P0 follow-up (Dec 20): the CI red gate fixed (fda.gov's new domain-wide 401 bot-wall — evidence-recorded, 404s still fail); the deployed homepage's front door rewritten from the retired v3.5 identity to the platform (entry grid, three paths, corrected counts); all deployment-state claims in docs corrected to the verified truth. | |
| **v4.2-dev** | **December 16, 2026** | **Phase 2: completion, validation and release prep (development branch `research-universe` — NOT merged or deployed).** The curriculum is complete: **all 50 lessons interactive** across all eight groups — each with the 18-part architecture, criterion assessments, cumulative-project deliverables, and audit records — with the honest label `mission-spec-original` (the source PDF was never supplied; fidelity audit pending its arrival). The Laboratory grows to six executed-and-verified experiments: Lab 05, the capstone companion (false refusal 4.5% / unsafe compliance 4.0% with correct denominators, exact binomial tests, Clopper–Pearson intervals) and Lab 06, the executed data-leakage experiment (honest unit split vs leaking row split: kNN 0.528→0.647 = 11.9pp leakage delta; logistic 3.2pp — leakage severity is model-dependent; 30 seeds, record in `research_lab/results/`). The **Research Portfolio** assembles the five chains from device-local deliverables with export and the completion-vs-mastery distinction. The **accessibility audit ran and its findings were fixed** (axe-core WCAG 2A/AA passes: chips' ARIA, contrast 5.78:1/6.79:1, underlined nav links). The scheduled link-check failure was diagnosed (25 publisher bot-walls + one real truncated DOI) and fixed **without weakening tests** (404s still fail). CI runs the full stack: 23-page HTML validation, 1070+760 links (0 broken), academy consistency, frontier validation, six labs' reference computations, and the 63/63 full-course browser suite. 22 release screenshots (desktop + mobile). CHANGELOG.md opens. | |
| **v4.0-dev** | **December 15, 2026** | **The AI Research Universe release (development branch `research-universe` — NOT yet merged to `main` or deployed).** The repository gains its learning platform: the Research Academy with Foundations Days 1–6 as fully interactive lessons (question-to-evidence pipeline, scientific-method cycle + variable sorter, approach chooser, research-gap explorer, data-leakage sandbox with independently verified arithmetic, integrity scenarios), each with a criterion-referenced mastery assessment and a cumulative-project deliverable, local progress storage (export/import/reset, device-local), and the curriculum content model (`research_academy/curriculum/curriculum.json`) as single source of truth. Beyond the Academy, the full four-environment platform: the **Skills Registry** (the eleven skills as a journey — role, timing, outputs, gates — rendered from a verified registry JSON), the **Research Laboratory** (four seeded, reproducible experiments with independent reference implementations: sampling distributions with empirical-vs-theoretical SE and 51.5% power at d=0.5/n=30; optional stopping's 18.0% vs 3.9% false-positive inflation — 4.6× the nominal alpha; the measured power curve sitting on the textbook formula with the n=63 planner; confounding's ghost effect 0.509→0.070 and Simpson's reversal), the **Frontier** knowledge graph (19 nodes / 19 edges over real repository artifacts, referential-integrity + connectivity validated, an explorer with a clickable map), and eight honest **group guides** bridging Days 7–50 into the existing library without inventing lesson content. Platform hygiene: a tests-only CI workflow (four suites + lab reference checks; deployment pipeline untouched), CODE_OF_CONDUCT, SECURITY, an honest 404, a no-binary inline-SVG favicon on all 16 pages, and a persisted auto/light/dark theme toggle. Also added: the docs tree (product audit, preservation inventory, gap analysis, design-and-learning research, ADR-001), the test layer (link checker, academy consistency suite, frontier validator, two Playwright smoke suites — results recorded in `docs/tests/`), CONTRIBUTING.md, and the count-derivation script that ends hand-maintained numbers. Everything prior is preserved untouched (11 skills, 5 evaluators, 5 workflows, 7 templates, 5 examples, the 148-file library). Known limitation stated in the gap analysis: the 50-day source PDF has not been supplied, so Days 1–6 are built to the mission specification and labeled `mission-spec-original`; Days 7–50 are recorded reference-only. |
| **v3.5** | **December 11, 2026** | **The FDA & real-world-data release.** A new beginner-first library ([`research_paper_writing/10_FDA_REGULATORY/`](research_paper_writing/10_FDA_REGULATORY/README.md)): 100 lessons in three parts each — concept, *in your paper*, verified sources — covering the agency and its centers, the FD&C Act and 21 CFR (Parts 50, 56, 58, 312, 314, 601, 812; 42 CFR 11), the IND-to-approval pipeline, expedited programs, user fees, the full RWD/RWE guidance set (2018 framework through the December 2025 device-RWE final guidance and the 2026 ICH M14 notice), de-identification and data-access rules, 16 verified real-world datasets with their access tiers, the 2025-26 regulatory developments, and the learning resources (FDA's own explainers, verified courses and playlists). Every external fact verified against primary sources on 11 December 2026 (fda.gov pages confirmed via archived captures of the same URLs). The root README gains a pick-your-path table; the clinical learning path and the source-verification audit trail gain FDA entries; a link checker and this release's community files land with the wave. | 0a54feb (docs(readme): record v3.5 in the version history)
| **v3.4** | **December 10, 2026** | **The AI-tools release.** The tools shelf doubles: 14 new tool profiles with pricing read from the live web on 10 December 2026 — the literature-AI stack (Elicit, Consensus, Connected Papers, Inciteful, ResearchRabbit, Scite), the systematic-review ladder (Rayyan free → Covidence Cochrane-grade → DistillerSR regulatory), and the writing/voice tools (Jenni, Writefull). Skill 11 module 7 gains the AI-first interview-platform wave (Looppanel, Dovetail, Marvin, Condens, Powerdrill Bloom) with the academic-fit column and free-tier-first reading order. Paperpal and SciSpace profiles re-priced to their December 2026 tiers. The pipeline layer joins the same day: Otio (reading-queue workspace), Scholarcy (paper extraction), Prolific (participant recruitment — the interview study's selection stage, 33.3% academic fee), and local Whisper (privacy-first transcription). The comparison matrix grows from 6 to 24 rows; the tools README gains a layer-routing index; the citation skill adds rule 11 (check the supporting/contrasting split before submission); the literature skill's graph-tool table gains the three no-code mappers. Library grows to 148 content files; repo to 240+ Markdown documents. Audit fixes carried in the same wave: 25 defects (stale shelf counts in the two README views, the 125/141-file stale claims, the v3.2/v3.0 stat cells and version footers, the v3.1 ARIA badge mismatch). |
| **v3.3** | **December 9, 2026** | **The interview-excellence release.** Skill 11 (13 modules) covers the full qualitative pipeline — guide architecture, sampling & saturation with the verified numbers, conducting craft, focus groups, reflexive TA, design routing, AI-assisted analysis with 2026 tool pricing, COREQ/SRQR reporting, trustworthiness, real-archive data sharing, interview ethics, mixed-methods integration. Evaluator 5 (Qualitative Rigor, gate ≥75), workflow 5 (10-week interview pipeline), exemplar 5 (real archive: UKDS SN 5072, 116 Marsden interviews). AGENT_INSTALL_PROTOCOL.md gives any LLM agent a five-step install with discipline rules. The MIT LICENSE file actually lands (the badge finally matches the repo). Library grows to ~140 files: Amsterdam qualitative course, Gibbs interview lectures, Kvale & Brinkmann + Braun & Clarke books, EQUATOR profile, the 2026 QDA tool matrix (NVivo/ATLAS.ti/MAXQDA/Quirkos/Dedoose/Delve/CoLoop), section guide 14, learning path 08. Full library audit: 27 defects fixed (stale counts, two wrong skill paths, label/href mismatches, missing verification footers, the missing video-shelf README). |
| **v3.0** | **October 30, 2026** | **Repository renamed CRES → ARES** (AI Research Excellence System) to match the new GitHub home. All 40+ files rebranded; empirical provenance re-verified against live registries on the release date — 6 unregistered/mismatched DOIs corrected, clinical trial ID fixed (NCT03745287), ChEMBL updated to Release 37, PeerRead identifier corrected to arXiv:1804.09635, unverifiable "Poldrack" attribution replaced with the verified AgentReview framework (Jin et al., 2024), journal metrics refreshed to the 2025 JCR release, Nature word-limit guidance aligned with the current author guide, and skill cross-references repaired. New beginner-first README with system maps and dataset-verification guide. |
| v2.4 | September 2026 | VLM multimodal figure review, multi-format manuscript intake (LaTeX/PDF/DOCX/MD), PeerRead 100-pool benchmark (83.8% — a reported figure, audited and unreproduced; see P-035), conference-grade Quality Fortress upgrade. |
| v2.0 | Earlier 2026 | Ten-skill modular architecture, 4 quantitative evaluators, 4 production workflows, 7 venue templates. |

*All facts, datasets, and metrics in this release were re-verified against primary sources on October 30, 2026 — not from cached knowledge.*

---

## Author & Community

<div align="center">

### ✦ Connect With Me

<p>
  <a href="https://www.adilshamim.me">
    <img src="https://img.shields.io/badge/Portfolio-111111?style=for-the-badge&logo=About.me&logoColor=white" />
  </a>
  <a href="https://linkedin.com/in/adilshamim8">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
  <a href="https://adilshamim8.medium.com">
    <img src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white" />
  </a>
  <a href="https://adilshamim.substack.com">
    <img src="https://img.shields.io/badge/Substack-FF6719?style=for-the-badge&logo=substack&logoColor=white" />
  </a>
</p>

<p>
  <a href="https://github.com/AdilShamim8">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
  </a>
  <a href="https://www.kaggle.com/adilshamim8">
    <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" />
  </a>
  <a href="https://leetcode.com/u/AdilShamim8">
    <img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=111111" />
  </a>
  <a href="https://twitter.com/adil_shamim8">
    <img src="https://img.shields.io/badge/X-111111?style=for-the-badge&logo=x&logoColor=white" />
  </a>
</p>

<sub>Building • Learning • Researching • Sharing</sub>

</div>

---

## Citation

If ARES enhances your research, methodology design, or publication workflow, please cite:

```bibtex
@software{shamim2026ares,
  author       = {Shamim, Adil},
  title        = {AI Research Excellence System (ARES): An Advanced AI Framework for High-Impact Scientific Publishing},
  year         = {2026},
  month        = {October},
  publisher    = {GitHub},
  version      = {3.0},
  url          = {https://github.com/AdilShamim8/ARES}
}
```

---

<div align="center">

⭐ **If this repository helped you, consider giving it a star!** ⭐

<sub>ARES v4.5 • Engineered for researchers who refuse to settle for "good enough." • Current as of December 31, 2026</sub>

</div>
