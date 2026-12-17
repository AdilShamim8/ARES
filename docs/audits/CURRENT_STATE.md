# Current State — 2026-12-17 (Phase 0 of the expansion mission)

**Branch:** `research-universe` @ `0c1c5c2` — now a superset of `origin/main` (merged + rebased; tests green).
**Compiler of this audit:** verified from the working tree and git history, not from prior audit findings — per the mission's own instruction ("verify the latest repository state rather than assuming previous audit findings remain current").

## A. What changed since the previous mission

The previous mission's audit (Phase 2, 2026-12-16) recorded "no FDA library exists." **That finding is now obsolete:** between 2026-12-11 and the repo's v3.5 release, `main` received a 301-commit wave creating `research_paper_writing/10_FDA_REGULATORY/` — 100 lessons + README. The divergence this created (my 70 platform commits vs main's 319) was resolved by merging `origin/main` into this branch with documented precedence, then rebasing onto the remote tip (`415cdad`, a CI fix). Both worlds now coexist on one tested tree.

## B. Feature inventory with states

| Feature | State | Evidence |
|---|---|---|
| 100-lesson FDA library | **Verified & working** | 100 contiguous lessons `01`–`100` in `research_paper_writing/10_FDA_REGULATORY/`; every lesson carries the 3-part schema (`## In your paper`, `## Sources & where to verify`, verification footer — 100/100 by grep); sources verified 11 Dec 2026 |
| FDA lesson numbering | **Verified** | contiguous 1–100, no gaps; index ranges in README corrected during merge (18→19, 38→37, 67 dataset card) |
| 50-day Research Academy | **Verified & working** | 50/50 interactive lessons; `curriculum.json` + 50 pages + 50 assessment/assignment records; browser smoke 63/63, 0 console errors |
| Research Laboratory | **Verified & working** | 6 labs, each with an independent reference implementation reproducing its numbers (`scripts/lab_check_lab*.js`, `lab06_experiment.py`) |
| Research Portfolio | **Verified & working** | 5 chains, export/import/reset, device-local |
| Skills (11) / evaluators (5) / workflows (5) / templates (7) / examples (5) | **Preserved** | byte-identical to pre-wave state; count gates in `tests/test_academy.py` |
| Learning library | **Preserved + grown** | 248 content files (148 core + 100 FDA); invariant updated from 148 |
| Link checking | **Verified & working** | 1165 Markdown + 1071 HTML links, 0 broken; `tools/check_links.py` (403-tolerant, 404s still fail) |
| Tests / CI | **Verified & working** | Full stack green on the merged tree; workflow runs everything on push/PR |
| 50-day PDF | **Blocked** | never supplied to the workspace; all Academy content honestly labeled `mission-spec-original` |
| FDA lessons: exercises, visualizations, mastery criteria | **Missing** | only 9/100 lessons mention exercises; 3/100 mention quizzes — the enhancement targets of the new mission §7 |
| Source registry (books B01–B11) | **Missing** | to be built in Milestone 1 with honest access statuses |
| Projects catalog (100 target, first 20) | **Missing** | to be built in Milestone 5 |
| Book library pages | **Missing** | mission §4–5; no book records exist yet |

## C. The platform's live identity (from main, preserved)

`index.html` still announces v3.5 with the FDA release — correct for the deployed site; the development platform (Academy etc.) lives under `website/pages/` linked from the README's pick-your-path table. The merge kept main's title/meta and our favicon.

## D. Counts (derived, 2026-12-17, from `scripts/audit_counts.py`)

- Library content files: **248** (148 core + 100 FDA lessons) · skills: 11 dirs / 54 files · evaluators: 5 · workflows: 5 · templates: 7 · examples: 5
- Academy: 50 lessons / 8 groups · labs: 6 · site pages: 55 (+ index) · total Markdown: 461
