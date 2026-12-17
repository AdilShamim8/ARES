# Gap Analysis — From ARES v3.4 to AI Research Universe

**Audit date:** 15 December 2026 · **Branch:** `research-universe`
**Input constraints:** the mission document specifies the target product. The 51-page PDF (`Research_Academy_50_Day_Notes_Clean_Edition.pdf`) and the original product specification are **not present in the workspace** — the gap analysis below covers what the mission document itself specifies, and every item that depends on the PDF's actual content is marked `PDF-DEPENDENT` and deferred until it is supplied.

## 1. Reference-material availability

| Required input | Status | Consequence |
|---|---|---|
| Mission document | Available (uploaded) | Drives scope |
| 50-day PDF | **Missing from workspace** | Days 1–6 lesson bodies cannot be source-faithful to the PDF; the mission's own §2 rule forbids inventing its contents. Days 1–6 topics, curriculum groups, and deliverables ARE specified in the mission document, so the six lessons can be built as original implementations of those specifications, clearly labeled as not sourced from the PDF |
| Product specification | **Missing from workspace** | Product identity limited to mission document's description |

## 2. Gap register (P0 = blocks the first working release)

| # | Gap | Evidence | Priority | Planned disposition |
|---|---|---|---|---|
| 1 | No interactive curriculum at all — the site is one static marketing page | `index.html` only; no lesson pages, no lesson data | P0 | `research_academy/` + `website/` pages for Days 1–6 |
| 2 | No content metadata model | nothing machine-readable describes lessons/skills | P0 | `research_academy/curriculum/` JSON (single source of truth) + generator |
| 3 | No local progress storage | zero JS on the site | P0 | `localStorage` progress module with export/import/reset |
| 4 | No tests, no automation | `tests/`, `scripts/` did not exist; count drift fixed by hand ≥3 times in history | P0 | `tests/test_links.py`, metadata validation, count assertions vs `scripts/audit_counts.py` |
| 5 | No CONTRIBUTING.md | Missing file | P1 | Write one tied to the audit-trail convention |
| 6 | No skills registry page for learners | README lists skills for agents, not for the learning journey | P1 | Registry generated from curriculum metadata |
| 7 | No research laboratory | No executable experiment anywhere | P1 (mission Milestone 4) | Defer: `research_lab/` after the vertical slice, per mission "do not attempt everything" |
| 8 | No knowledge graph | — | P2 | Defer to Milestone 5 |
| 9 | No accessibility/performance record | No prior testing evidence | P1 | Manual + scripted checks recorded in `docs/tests/` |
| 10 | PDF-dependent lesson bodies | Missing source | P0-blocker for source fidelity | Build Days 1–6 to the mission spec; mark each lesson `content_status: mission-spec-original` until the PDF arrives |

## 3. What is NOT a gap

- Skill content, evaluator rubrics, workflows, templates, examples: complete and preserved (see PRESERVATION_INVENTORY).
- Internal consistency: the December v3.4 wave left counts, links, and version strings coherent (verified this session: 568 links, 0 broken).
- Deployment: Pages pipeline green; base path `/ARES/` works.

## 4. Sequencing decision (from this analysis)

1. Content model + generators + tests first (they make everything after them checkable).
2. Days 1–6 as one vertical slice — six interactive lessons, progress, assessment, deliverables, each wired to the real skills/evaluators/workflows by path.
3. CONTRIBUTING + docs/tests records with actual results.
4. Laboratory and Frontier deferred to their own milestones — the mission forbids claiming them via placeholders, and this document will not let the README claim them either.

## 5. Definition-of-done check for the first release (mission §21, verbatim capabilities)

A new learner must be able to: open the site → understand purpose → start Day 1 without confusion → complete six lessons with interaction → pass assessments → produce the six connected deliverables → find the real ARES skills → resume progress after closing the browser → see sources and limitations. The vertical-slice work in this development cycle targets exactly these ten capabilities, no others.
