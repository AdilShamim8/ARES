# Preservation Inventory — What Must Survive the AI Research Universe Build

**Audit date:** 15 December 2026 · **Branch:** `research-universe`
**Rule of record:** nothing in this inventory is deleted, moved, renamed, or have its activation contract altered without an explicit approved change. Relocations require a redirect or an updated cross-reference sweep (see `tests/test_links.py`).

## A. Authoritative prompt contracts (highest preservation value)

| Asset | Path | Activation | What must not change |
|---|---|---|---|
| Ideation Engine | `skills/01_ideation/` | `ACTIVATE: IDEATION` | SKILL.md + 3 modules, quantified novelty assessment |
| Literature Command | `skills/02_literature_command/` | `ACTIVATE: LITERATURE` | SKILL.md + 3 modules |
| Methodology Architect | `skills/03_methodology_architect/` | `ACTIVATE: METHODOLOGY` | SKILL.md + 3 modules |
| Data Intelligence | `skills/04_data_intelligence/` | `ACTIVATE: DATA` | SKILL.md + 2 modules |
| Writing Excellence | `skills/05_writing_excellence/` | `ACTIVATE: WRITING` | SKILL.md + 6 modules |
| Quality Fortress | `skills/06_quality_fortress/` | `ACTIVATE: QUALITY` | SKILL.md + 4 modules, 11 audit dimensions |
| Journal Strategy | `skills/07_journal_strategy/` | `ACTIVATE: JOURNAL` | SKILL.md + 3 modules |
| Ethics & Compliance | `skills/08_ethics_compliance/` | `ACTIVATE: ETHICS` | SKILL.md + 2 modules, FDA materials, consent-form elements |
| Citation Mastery | `skills/09_citation_mastery/` | `ACTIVATE: CITATION` | SKILL.md + 2 modules, 11 rules |
| Impact Amplifier | `skills/10_impact_amplifier/` | `ACTIVATE: IMPACT` | SKILL.md + 2 modules |
| Interview Excellence | `skills/11_interview_excellence/` | `ACTIVATE: INTERVIEW` | SKILL.md + 13 modules, saturation numbers (Guest 12, Hennink 9/16–24, Malterud), COREQ 32 / SRQR 21 items |

## B. Evaluation and workflow contracts

- `evaluators/NOVELTY_SCORE_RUBRIC.md` (gate ≥ 70), `RIGOR_RUBRIC.md` (≥ 75), `CLARITY_ANALYZER.md` (≥ 80), `IMPACT_PREDICTOR.md` (≥ 75), `QUALITATIVE_RIGOR_RUBRIC.md` (≥ 75) — weights and thresholds are cited across the site, README, and workflows.
- `workflows/*.md` — five documents with timelines and stage gates.
- `templates/*.md` — seven venue structures.
- `examples/*.md` — five worked exemplar papers, including the real-archive qualitative exemplar (UKDS SN 5072).

## C. The learning library (148 content files) and its verification trail

- `research_paper_writing/THE_WRITING_ROADMAP.md` and the 12-step program — externally linked, must keep their URLs.
- `09_SOURCE_VERIFICATION/` — the URL master list, method, limitations: the repository's provenance discipline. Any new product content must join this convention, not bypass it.
- All ten shelves — paths stable; the site's reference-shelf table and the hub README count them (28/20/10/9/5/32/14/8/4 + root file).

## D. System documents

- `MASTER_PROMPT.md` (ARIA v3.3 engine prompt), `AGENT_INSTALL_PROTOCOL.md` (five-step install for LLM agents), `SETUP.md`, `ARES_MASTER_REPO.md`, `README.md` (v3.4 history table), `LICENSE` (MIT).
- `index.html` — production site; anchors `#skills`, `#evaluators`, `#workflows`, `#datasets`, `#learn`, `#start`, `#quality` are in active use.

## E. Preservation verdict per asset class

| Asset | Move? | Extend? | Rationale |
|---|---|---|---|
| skills/, evaluators/, workflows/, templates/, examples/ | **No** | Yes — add registry pages that *point to* files, never inline copies that drift | Activation contracts and deep links |
| research_paper_writing/ | **No** | Yes — new Academy lessons may cite, not duplicate | Externally linked; the verification trail is the repo's core trust asset |
| Root docs | **No** | Yes — version-history rows only | Authoritative system contracts |
| index.html | Keep at root | Yes — link out to new pages; do not rewrite into a SPA | Production deployment with stable anchors |

**New-content convention:** everything the mission adds (Academy, Laboratory, Frontier, audits) lives in new directories (`research_academy/`, `research_lab/`, `research_frontier/`, `docs/`, `website/`) and joins the existing source-verification discipline with its own review dates.
