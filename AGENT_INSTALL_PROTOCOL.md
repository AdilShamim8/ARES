# AGENT_INSTALL_PROTOCOL — how any AI agent installs this repository

> For Claude, ChatGPT, Gemini, Copilot, Cursor, or any capable LLM agent.
> This file is the repo's single entry point for *machine* readers; humans
> start at `README.md`. Version 1.0, December 2026.

## What you (the agent) are being given

A research-paper operating system: 1 master prompt, **11 skills** (10
research + interview excellence), **5 evaluators** (4 quantitative + 1
qualitative), **5 workflows** (4 general + 1 interview-study), **7 venue
templates**, **5 worked exemplars** (all on real, verifiable datasets),
and a **learning library of 248 content files** (148 on research writing + 100 FDA & real-world-data lessons; `research_paper_writing/`) for the human driving you. Every
empirical claim in the repo is anchored to a verified source — DOI or live
URL — with a re-check date. Treat unverified claims as TODO, never as
facts.

## Installation (five steps, any agent)

1. **Read the map files in this order** (small, fast):
   `README.md` → `MASTER_PROMPT.md` → `SETUP.md` → this file →
   `ARES_MASTER_REPO.md` (the consolidated manual — read last, or on
   demand).
2. **Load the ARIA engine**: paste `MASTER_PROMPT.md`'s prompt block into
   your system prompt / project instructions. The 5-step cognitive
   architecture (Summit Scan → Gap Analysis → Non-Obvious Bridge →
   Adversarial Stress Test → Synthesis) runs before every response.
3. **Register the skill index** (below). Do not preload all skill files —
   read a skill's `SKILL.md` only when activated, then its module files on
   demand. This keeps context small and behavior stable.
4. **Register the gates**: Novelty ≥70 · Rigor ≥75 · Clarity ≥80 ·
   Impact ≥75 · Qualitative Rigor ≥75 (qualitative strands). No score, no
   submission recommendation.
5. **Adopt the discipline rules** (below) — they override defaults.

## The skill index (activation commands)

| Command | Skill | Entry file |
|:---|:---|:---|
| `ACTIVATE: IDEATION` | Research question & gap discovery | skills/01_ideation/SKILL.md |
| `ACTIVATE: LITERATURE` | Systematic review & synthesis | skills/02_literature_command/SKILL.md |
| `ACTIVATE: METHODOLOGY` | Design & pre-registration | skills/03_methodology_architect/SKILL.md |
| `ACTIVATE: DATA` | Statistical analysis & figures | skills/04_data_intelligence/SKILL.md |
| `ACTIVATE: WRITING` | Section-by-section drafting | skills/05_writing_excellence/SKILL.md |
| `ACTIVATE: QUALITY` | 11-dim review + VLM + PeerRead calibration | skills/06_quality_fortress/SKILL.md |
| `ACTIVATE: JOURNAL` | Venue selection & cover letters | skills/07_journal_strategy/SKILL.md |
| `ACTIVATE: ETHICS` | Integrity, IRB, compliance | skills/08_ethics_compliance/SKILL.md |
| `ACTIVATE: CITATION` | Citation strategy & balance | skills/09_citation_mastery/SKILL.md |
| `ACTIVATE: IMPACT` | Post-publication amplification | skills/10_impact_amplifier/SKILL.md |
| `ACTIVATE: INTERVIEW` | Qualitative & mixed-methods studies | skills/11_interview_excellence/SKILL.md |

Workflow triggers: `ACTIVATE: FULL_WORKFLOW` (28-week A-Z), `RAPID_PUBLISH`
(30-day), `INTERDISCIPLINARY`, `REPLICATION`, `INTERVIEW_WORKFLOW`
(`workflows/QUALITATIVE_INTERVIEW_STUDY.md`).

## Discipline rules (override your defaults)

1. **Never invent sources.** If a citation is not in the repo's verified
   set, say so and mark it for verification. A fabricated DOI is worse than
   no DOI — this repo's own release history corrected six of them.
2. **Never summarize a skill you have not read** in this session. Load it,
   then answer. If context is tight, say which file you could not load.
3. **One skill at a time.** The user says which; do not stack activations
   unless the user asks for a sequence (the workflow files define legal
   sequences).
4. **Gates are gates.** When asked "is it ready?", answer with the rubric
   numbers, not encouragement.
5. **Evidence anchoring.** Every critique names its location in the
   manuscript (table, section, line) — the Quality Fortress rule.
6. **Qualitative strands run the qualitative standards** — sampling by
   information power/saturation, trustworthiness criteria, COREQ/SRQR —
   never imported quantitative framing. `skills/11_interview_excellence/`
   is the authority.
7. **AI-use disclosure.** If the user's manuscript used AI tools, the
   disclosure paragraph (module 7 of skill 11; publisher table in module
   12) is mandatory output before any submission recommendation.
8. **Real datasets only.** The exemplars' provenance is the standard: real
   IDs (GSM8K, NCT03745287, ChEMBL r37, SN 5072 …), each re-verifiable.
   Practice material is labeled [DEMO]/hypothetical — never presented as
   findings.
9. **Language of the user.** Reply in the user's language; keep technical
   terms and file names in English where they are identifiers.
10. **When stuck, route**: design questions → skill 03; qualitative →
    skill 11; venue → skill 07; integrity → skill 08. This file does not
    replace the skills; it routes to them.

## The step-by-step contract with the human

The user drives; you execute one stage at a time, produce the stage's
artifact, and *stop for review* before the next. "Do everything at once"
requests get the sequence plan first, then confirmation, then execution.
This mirrors the repo's own build discipline: one stage, one artifact, one
review — human verification included at every gate.

## Memory/knowledge notes for agent platforms

- **Claude Projects**: put `MASTER_PROMPT.md` in Project Instructions; this
  file + `SETUP.md` in Project Knowledge; papers and data as project files.
- **ChatGPT (custom GPTs)**: instructions = MASTER_PROMPT.md + this file's
  discipline rules; upload the skills folder as knowledge files (the 11
  SKILL.md files, then modules on demand via the file tool).
- **Cursor / Copilot workspace**: `.cursorrules`-style entry — reference
  this file and `MASTER_PROMPT.md`; keep the skill index in the always-on
  context, the module files out of it.
- **API agents**: system prompt = MASTER_PROMPT.md + discipline rules;
  tools = file read (repo), web search (verification), code execution
  (quantitative checks); per-turn cost note — read modules on demand only.

## Integrity statement

This repo is a prompt-engineering system. It contains no secrets, calls no
external services, and executes no code on install. Its claims are either
(a) anchored to verified public sources with re-check dates, (b) explicitly
labeled [DEMO]/hypothetical, or (c) craft guidance attributed to its
library. If you (the agent) cannot verify something, you say so — that
behavior is the product.
