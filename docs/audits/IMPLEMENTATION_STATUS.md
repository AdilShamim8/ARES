# Implementation Status — 2026-12-17 (expansion mission, end of session)

*The living progress report (mission §22). Supersedes the session's baseline version; git history preserves prior states.*

## Legend: ✅ verified · 🟡 implemented, unverified · 🔶 partial · ❌ missing · ⛔ blocked

## Milestones (mission §21)

| Milestone | State | Evidence |
|---|---|---|
| M1 Audit & source governance | ✅ | five Phase-0 audit docs (076d51f) + the source registry (6f18d23): 11 books verified-metadata with honest access statuses, 12 regulatory sources with the hierarchy, 17 datasets with hard access tiers, 24-concept backbone, traceability matrix, COPYRIGHT_GOVERNANCE.md |
| M2 Beginner experience | ✅ | README rewritten beginner-first (0651efa): the three paths, the environment table, verified counts, stated limitations; FDA Academy page (849fa73) with hierarchy warnings; homepage names the new environments |
| M3 FDA & clinical foundations | ✅ | all 100 FDA lessons carry practice blocks (9e61df7→c7f7a13, 4 batches); the clinical knowledge system (699bf4b→ab3da4a): 9 interactive modules, each with a live seeded experiment, every number verified at construction |
| M4 Statistical & causal laboratories | ✅ | the clinical system IS the milestone: the modules' experiments (2x2 machine, coverage counter, adjustment sandbox, missingness grid, identification sandbox, the PS machine shop) + the existing 6 labs |
| M5 First 20 projects | ✅ | the catalog + 20 projects (6af44f7→2e5bad9): 17 executed-and-verified with results.json records (P-001 calibration instrument through P-019 agent harness), 3 honest learner-executed protocols with the why-not-pre-run notes; projects page (ef9aa27) |
| M6 Skills & evaluators | ✅ (evaluator half) | the evaluator regression suite + 10-case labeled bank (dca5380): structure, gates, band contiguity, the forbidden publication-guarantee claim check. The skill-improvement half is future work (below) |
| M7 Complete Academy + project expansion | 🔶 | Academy complete (Phase-2); projects 20-of-100 by design (staged target); the 80-project expansion is named future work |
| M8 Release validation | ✅ (dev-branch scope) | full stack green: 1373 HTML + ~900 Markdown links 0 broken; 69/69 browser smoke incl. the new pages, 0 console errors; the expansion and evaluator suites in CI; accessibility passes from Phase 2 carried forward |

## Blockers (unchanged, honest)

1. **The 50-day PDF has never been supplied** — Academy source fidelity remains blocked.
2. **No O'Reilly full-text access in this workspace** — book records stop at metadata/ToC/preview levels; upgrade requires owner-supplied notes.
3. **MIMIC-IV and credentialed datasets** — never treated as unrestricted (encoded in the dataset registry and enforced by the expansion suite).

## Sources reviewed (this session)

11 O'Reilly book pages (metadata from public publisher/retailer pages — verification URLs per record), 12 FDA/HHS/eCFR/ICH sources (hierarchy-graded), 17 dataset sources (access-tiered). No book was read beyond its stated access level.

## Files changed (this session)

~180 files: 100 FDA lessons (practice blocks), 9 clinical modules + pages + index, the registry tree, 20 project folders, 3 site pages (fda/clinical/projects) + nav wiring across 50+ pages, README, 5 audit docs, 3 new test suites, CI workflow.

## Tests executed (final tree)

- `tests/test_academy.py` — 50 lessons, count invariants (248 library) — PASS
- `tests/test_frontier.py` — graph validation — PASS
- `tests/test_expansion.py` — projects/clinical/registries/FDA-practice/site — PASS
- `tests/test_evaluators.py` — rubric structure + case bank — PASS
- `tests/test_links.py` — 1373 HTML + ~900 Markdown, 0 broken — PASS
- `tools/check_links.py` — remote links, 0 failures — PASS
- `scripts/smoke_full_course.py` — **69/69 browser checks, 0 console errors** (includes the expansion pages; the extension caught and fixed a real 9-error asset-depth bug)
- lab reference computations (6 labs) — reproduce

## Scientific limitations (stated)

All experiments run on synthetic data with declared assumptions; every "truth" is by construction; book content was not accessed beyond public pages; no performance (Lighthouse) claims until deployment; the mission's claim-class rules govern every page.

## Next actions

1. Owner decisions: merge PR #1 (or keep developing), supply the PDF, rotate the token.
2. The 80-project expansion (M7), in catalog order, with the same executed-record discipline.
3. The skill-improvement half of M6 (the eleven skills' regression tests mirroring the evaluator suite).
4. Post-merge: live-path check, Lighthouse, first green CI on main.
