# Implementation Status — 2026-12-17 (expansion mission baseline)

*Supersedes the Phase-2 baseline of the same name (preserved in git history). This file is the living progress report the mission (§22) requires: completed / partial / missing / blockers, with evidence.*

## Legend: ✅ verified · 🟡 implemented, unverified · 🔶 partial · ❌ missing · ⛔ blocked

## Phase 0 — audit (this mission)

| Requirement | State | Evidence |
|---|---|---|
| Inspect git status/branches/remotes/commits; identify uncommitted work | ✅ | clean tree at merge; remote divergence (70 vs 319) discovered and resolved |
| Compare development branch with main | ✅ | merged + rebased onto `origin/main`@`415cdad`; tests green on merged tree |
| README + instructions read; website architecture inspected | ✅ | v3.5 README pick-your-path; static site; Pages deployment untouched |
| Inventory skills/evaluators/workflows/templates | ✅ | 11/5/5/7 preserved, count gates |
| Inspect all existing FDA lessons | ✅ | 100 lessons individually surveyed → `FDA_CURRICULUM_AUDIT.md` |
| Inspect 50-day Academy + laboratories + tests | ✅ | 50/50 lessons, 6 labs, full stack re-run green post-merge |
| Broken links / outdated claims / duplicates | ✅ | merge fallout fixed (FDA README index + depth links); 0 broken across 1165+1071 links |
| The five audit documents | ✅ | CURRENT_STATE, KNOWLEDGE_GAP_ANALYSIS, FDA_CURRICULUM_AUDIT, PRESERVATION_INVENTORY, this file |

## Milestones (the mission's §21 targets)

| Milestone | State | Notes |
|---|---|---|
| M1 Audit & source governance | 🟡 | audits ✅; source registry ❌ (books B01–B11, regulatory, datasets) |
| M2 Beginner experience (README, navigation, first-six validation) | ❌ | README has v3.5 pick-your-path; needs three paths + verified counts + catalog links |
| M3 FDA & clinical foundations strengthened | ❌ | practice/mastery blocks missing (9/100 lessons have exercises) |
| M4 Statistical & causal laboratories | ❌ | biostatistics/causal lessons absent from repo entirely; 4 existing labs cover part of the ground |
| M5 First 20 projects | ❌ | no `projects/` tree yet |
| M6 Skills + evaluators regression tests | ❌ | not started |
| M7 Complete Academy + project expansion | ❌ | Academy complete (50/50); expansion not started |
| M8 Release validation | 🟡 | full test stack + a11y PASS (Phase 2); new content will re-run everything |

## Blockers (honest)

1. **The 50-day PDF has never been supplied** — Academy source fidelity remains blocked (unchanged since Phase 2).
2. **No authenticated O'Reilly access in this workspace** — book registry will carry metadata/ToC-level access statuses; "Authorized full text reviewed" will never be claimed without the text.
3. **MIMIC-IV and credentialed datasets** — treated as credentialed access, never unrestricted (mission §10 rule, to be encoded in registry records).

## Sources reviewed (running log)

FDA: the 100-lesson library's own citations (fda.gov, federalregister.gov, ecfr.gov — verified by the library 2026-12-11; sampled this audit). Books: not yet reviewed (registry pending). This section grows as milestones execute.

## Next actions (order)

1. M1: source registry with honest access statuses → 2. M3-part-1: FDA practice blocks → 3. M4: clinical/statistical/causal modules → 4. M5: first 20 projects → 5. M2: README/nav → 6. M6: evaluator/skill tests → 7. full re-validation + PR update.
