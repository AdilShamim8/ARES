# Product Audit — ARES Repository Baseline

**Audit date:** 15 December 2026 · **Branch:** `research-universe` (from `main` @ `0d71944`) · **Auditor:** AI Research Universe founding team
**Count source:** `scripts/audit_counts.py` (walks the tree; content-only convention: `.md` files minus per-shelf `README.md`)

## 1. Baseline state

- Git: branch `main` at `0d71944`, clean tree, **zero uncommitted changes**. 395 commits, Pages deployment green (run #384), live site `adilshamim8.github.io/ARES/`.
- Architecture: single `index.html` marketing/documentation page (~940 lines, hand-built HTML/CSS, no build step, no JS framework) + 240 Markdown assets across 11 directories.
- No `CONTRIBUTING.md`, no `docs/`, no `tests/`, no `scripts/`, no `.github/workflows/` (Pages uses the default static pipeline), no `tools/` directory.

## 2. Verified inventory (from the tree, not the README)

| Asset class | Count | Location | State |
|---|---|---|---|
| Research skills | 11 dirs, 54 `.md` | `skills/01…11_*/SKILL.md` + modules | Each has an activation command (`ACTIVATE: NAME`), versions 2.0.0 (01–03) and 1.0 (11) |
| Evaluators | 5 | `evaluators/` | 4 quantitative rubrics + `QUALITATIVE_RIGOR_RUBRIC.md` |
| Workflows | 5 | `workflows/` | Full Paper / Rapid / Interdisciplinary / Replication / Qualitative Interview |
| Venue templates | 7 | `templates/` | IEEE, ACM, Science, Nature Family, Springer, NeurIPS/ICML/ICLR, arXiv |
| Worked examples | 5 | `examples/` | CS, biomedical, social science, interdisciplinary, qualitative |
| Learning library | **148 content files** | `research_paper_writing/` (10 shelves + `THE_WRITING_ROADMAP.md` root file) | Heavily cross-linked; 09_SOURCE_VERIFICATION carries the URL audit trail |
| Root docs | 5 | `README.md`, `MASTER_PROMPT.md`, `SETUP.md`, `AGENT_INSTALL_PROTOCOL.md`, `ARES_MASTER_REPO.md` | Consistent v3.4 claims after the last audit wave |
| Site | 1 page | `index.html` | 11 skill cards, 5 evaluator rungs, 5 workflow rows, 5 exemplar rows, version ladder to v3.4 |

## 3. Asset-class distinction (as the mission requires)

The repository mixes five genuinely different things, and the audit must not conflate them:

| Class | Examples | Execution requirement | Notes |
|---|---|---|---|
| **Documented prompt / skill** | `skills/*/SKILL.md` + modules | None (a human or LLM agent reads them; activation is conversational: `ACTIVATE: IDEATION`) | No software executes these; they are contracts |
| **Automated evaluation rubric** | `evaluators/*.md` | None (weighted 0–100 checklists; a reviewer or LLM applies them) | Advisory assessments, not objective guarantees |
| **Workflow document** | `workflows/*.md` | None (stage-gated playbooks) | Timelines and gates are editorial |
| **Venue template** | `templates/*.md` | A LaTeX/Word toolchain chosen by the author | Templates are structural, not executable |
| **Educational resource** | `research_paper_writing/**` | None (Markdown) | The only quasi-executable content is the tools comparison matrix |

There is **no executable software in the repository** — no `tools/`, no CI workflows beyond Pages' default static build, no tests. Everything "works" by being read.

## 4. Known defects (found this audit)

1. `CONTRIBUTING.md` is referenced by GitHub convention but absent — the mission explicitly lists it as a first-read file.
2. No `docs/` tree: audit and architecture records have no home; decisions live in scattered commit messages.
3. No `tests/`, no `scripts/`: every prior consistency fix (counts, links, version strings) was done by hand — the same class of defect (stale numbers) has been fixed at least three times in git history (v3.0, v3.3, v3.4 waves). This recurrence is direct evidence that checks must be automated.
4. Site `index.html` is a single 940-line file with duplicated facts (skill list, evaluator list, shelf counts appear in the ledger, cards, and ladder). Any count change touches 3+ places.
5. No accessibility or performance testing has ever been recorded for the site (it predates this mission's Stage L).

## 5. Compatibility requirements established

- GitHub Pages serves `index.html` at `/ARES/` — every new page must respect the base path.
- `AGENT_INSTALL_PROTOCOL.md`, activation commands, and the `ACTIVATE: X` contract must keep working verbatim for existing LLM-agent users.
- Deep links into `research_paper_writing/` are shared externally (the verification trail is cited in the README); paths must not move.
- LICENSE (MIT) and repo ownership/remote are untouched.
