# Preservation Inventory — 2026-12-17 (post-merge)

**Rule (mission §2):** preserve all working functionality, skills, evaluators, workflows, templates, examples, FDA lessons, research-writing resources and installation protocols. This inventory records what exists on the merged branch and the mechanism that keeps it preserved. *(Supersedes the 15-Dec version; that one predates the FDA wave and is preserved in git history.)*

## A. Assets and preservation state

| Asset class | Count (derived 2026-12-17) | Location | Preservation mechanism |
|---|---|---|---|
| FDA lessons | 100 (+ README index) | `research_paper_writing/10_FDA_REGULATORY/` | merged from `main` intact; numbering contiguity grep-verified; index links repaired during merge |
| Core learning library | 148 content files | `research_paper_writing/` (shelves 00–09) | unchanged since v3.4; byte-identical through the merge |
| Skills | 11 dirs / 54 md files | `skills/` | count gate in `tests/test_academy.py` |
| Evaluators | 5 | `evaluators/` | count gate |
| Workflows | 5 | `workflows/` | count gate |
| Templates | 7 | `templates/` | count gate |
| Examples | 5 | `examples/` | count gate |
| Installation protocol | 1 | `AGENT_INSTALL_PROTOCOL.md` | mission-named; merged cleanly |
| Research Academy | 50 lessons / 8 groups | `research_academy/` + `website/pages/day-*.html` | curriculum consistency suite (records ↔ pages ↔ metadata) |
| Laboratory | 6 labs | `website/pages/labs/` + reference scripts | reference computations re-run green post-merge; lab 06 deterministic re-executed |
| Frontier graph | 19 nodes / 19 edges | `research_academy/frontier/graph.json` | `tests/test_frontier.py` |
| Portfolio | 1 environment | `website/pages/portfolio.html` | browser smoke (chains render, export) |
| Site pages | 55 + index | `website/pages/`, `index.html` | HTML validator + link checker (1071+1165, 0 broken) |
| Community files | CoC, CONTRIBUTING, SECURITY | root | Phase-2 versions kept in merge |
| Verification audit trail | 09_SOURCE_VERIFICATION shelf | `research_paper_writing/09_SOURCE_VERIFICATION/` | includes the FDA wave appendix (main's addition) |

## B. The library count invariant, updated honestly

The Phase-2 invariant `library_total == 148` **correctly failed after the merge**: the FDA wave legitimately grew the library to **248** content files. The gate was updated to the new derived truth (still enforced, still tree-derived) — exactly the designed behavior: counts follow the tree, drift fails CI.

## C. What the merge deliberately kept from each side

- From `main`: the FDA library (all 100), the v3.5 site identity (`index.html` title/meta), the FDA shelf wiring (README, library index, clinical path, glossary), the weekly link-check workflow, the source-verification appendix, the community files.
- From this branch: the 50-day platform, the six labs, the portfolio, the 403-tolerant link checker (supersedes main's copy), the full-stack CI, the docs/audits tree, the accessibility fixes, the Phase-2 CoC/CONTRIBUTING (superset versions).

## D. Standing risks

1. **The deployed site (`main`) does not yet contain the platform** — the PR is the vehicle for that; no merge without owner approval.
2. **The FDA index's numbering shifts** (pre-wave numbers in its README) were fixed during the merge; the lesson files themselves were never renumbered.
3. **Book content** — none is preserved because none exists yet; the registry (Milestone 1) will record access status honestly.
