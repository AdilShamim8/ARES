# Implementation Status — AI Research Universe (Phase 2 baseline)

**Branch:** `research-universe` @ `db23f72` (38 commits ahead of `main`) · **Compiled:** 2026-12-16 · **Compiler:** verified from the repository tree and git history, not from memory

This document records, for every requirement of the master mission, one of four states with evidence and next actions. It is the Phase 2 entry audit: what stands, what is uncertain, what is missing.

**The governing constraint, unchanged since the first release:** the primary educational reference `Research_Academy_50_Day_Notes_Clean_Edition.pdf` and the original product specification are **not present in the workspace** (the upload contains the mission text only — verified 2026-12-16). The mission's own §2 rule applies: report the limitation, do not invent the source's contents. Every piece of curriculum below is labeled `mission-spec-original` accordingly, and source-fidelity work (P2) is blocked until the PDF is supplied.

---

## A. Status legend

| State | Meaning |
|---|---|
| ✅ Implemented + verified | Exists, and a test/check executed against it with recorded results |
| 🟡 Implemented, unverified | Exists; no recorded check yet |
| 🔶 Partial | Some of the requirement exists; named parts missing |
| ❌ Missing | Does not exist on the branch |

---

## B. Mission requirements — status

### Milestone 1 — Baseline and architecture

| Requirement | State | Evidence | Next action |
|---|---|---|---|
| Repository audit | ✅ | `docs/audits/PRODUCT_AUDIT.md`; all Stage-A files read (README, MASTER_PROMPT, SETUP, AGENT_INSTALL_PROTOCOL, ARES_MASTER_REPO, index.html, CONTRIBUTING, LICENSE); skills/evaluators/workflows/templates/examples/library inventoried | — |
| Preservation inventory | ✅ | `docs/audits/PRESERVATION_INVENTORY.md`; `git diff main..research-universe` shows **0 deletions** across 83 changed files | Re-verify each release |
| Gap analysis | ✅ | `docs/audits/GAP_ANALYSIS.md` (PDF-dependency flagged at creation) | — |
| Architecture decision records | 🔶 | ADR-001 (`docs/architecture/ADR-001-static-site.md`) exists | ADR-002/003 pending as Phase 2 decisions land |
| Curriculum metadata | ✅ | `research_academy/curriculum/curriculum.json` — 6 fully-specified lesson records + 8 group records + explicit `reference_only_days` note | Extend per lesson as built |
| Design tokens | ✅ | `website/styles/academy.css` tokens (forest-green/terracotta/ivory, dark theme) | — |
| Development branch | ✅ | `research-universe`, 38 commits, all authored `AdilShamim8`, `main` untouched (0 ahead of `origin/main`) | Merge only on explicit approval |

### Milestone 2 — Working educational product

| Requirement | State | Evidence | Next action |
|---|---|---|---|
| Homepage | ✅ | `index.html`; validated; §09 names all four environments | — |
| Research Academy navigation | ✅ | `website/pages/academy.html` + day pages; Academy/Skills/Lab/Frontier nav on every page | — |
| Foundations Days 1–6 | ✅ | Six lesson pages, each with the 18-part architecture, one interactive model, criterion-referenced assessment, deliverable; smoke-tested | Source-fidelity re-audit when PDF arrives |
| Working exercises | ✅ | Per-lesson interactive models (question builder, method cycle, approach cards, gap explorer, leakage sandbox, integrity scenarios) | — |
| Local progress tracking | ✅ | `website/components/progress.js` (localStorage); resume verified in smoke suite | — |
| Integrated research skill references | ✅ | Each lesson links its skills + gates; Skills Registry (`website/pages/skills.html`) renders the 11 from a JSON verified against the tree | — |
| Responsive layouts | ✅ | Smoke screenshots at 375px: no horizontal overflow | Re-verify per release |

### Milestone 3 — Complete foundational Academy

| Requirement | State | Evidence | Next action |
|---|---|---|---|
| All 50 lesson records | ❌ | `curriculum.json` holds **6** lesson records; days 7–50 exist only as group placeholders + 8 reference-only group guides | **P4**: build lesson records + pages, group by group |
| Source-faithful content | ❌ (blocked) | PDF absent from workspace | **P2**: requires the PDF supplied; until then all content is `mission-spec-original` |
| Interactive lessons for days 7–50 | ❌ | Same as above | P4 |
| Explicit reference-only distinction | ✅ | `reference_only_days` note in curriculum.json; group guides + academy page + 404 all state it | Keep honest labeling during P4 |

### Milestone 4 — Research Laboratory

| Requirement | State | Evidence | Next action |
|---|---|---|---|
| Executed, reproducible experiments | ✅ | 4 labs, each with seeded engine + Node reference implementation (`scripts/lab_check_lab0*.js`) reproducing the page numbers exactly; determinism byte-verified | — |
| PDF capstone (Days 41–43: false-refusal, unsafe-compliance, paired eval, exact tests, CIs, agreement) | ❌ | Not implemented — mission §14 specifies it with the PDF's synthetic matched-label examples, which are unavailable without the PDF | **P5**: implement as a *self-contained synthetic* exercise with declared, generated data (provenance documented), not as PDF reproduction |
| ML data-leakage / generalization experiment | 🔶 | Day 5's leakage sandbox teaches the concept interactively (HTML); no *executed* ML experiment with code/logs yet | **P5**: Lab 06 — CPU-friendly scikit-style experiment in NumPy, executed locally, results recorded |
| Results/logs/limitations recorded | ✅ (for existing labs) | `docs/tests/TEST_RESULTS_2026-12-15.md` §8 tables the measured numbers | Extend for new labs |

### Milestone 5 — Research Universe (environments)

| Requirement | State | Evidence | Next action |
|---|---|---|---|
| Verified knowledge graph | ✅ | `research_academy/frontier/graph.json` (19 nodes/19 edges, all targets exist, connected); `tests/test_frontier.py` enforces integrity + inline-copy sync | Grow the graph as lessons are added |
| Research library | ✅ | The 148-file `research_paper_writing/` library preserved byte-identical to `main` (0 deletions; 159 files incl. 11 READMEs) | — |
| Skills directory | ✅ | 11 skills preserved (54 md files, identical to main); registry renders them with gates | — |
| Research intelligence | 🔶 | Evaluators preserved + referenced as gates throughout; no deep "intelligence environment" beyond the registry's gate column | Consider an evaluators page if user value warrants |
| Scientific publishing | 🔶 | Writing library + templates preserved and linked from guides; no dedicated publishing environment page | P6 scope decision |
| Ethics & compliance | 🔶 | Skill preserved + Day 6 lesson + gates; no standalone environment | Same |
| Community pathways | 🔶 | CONTRIBUTING.md exists; CODE_OF_CONDUCT + SECURITY landed this phase | — |

### Milestone 6 — Release validation

| Requirement | State | Evidence | Next action |
|---|---|---|---|
| Test reports with actual results | ✅ | `docs/tests/TEST_RESULTS_2026-12-15.md` + addendum: 16/16 HTML, 214+750 links 0 broken, 26 smoke flows, 0 console errors | Re-run at each phase close |
| Accessibility review | 🟡 | Keyboard nav present in smoke (tab order); contrast designed to WCAG-AA tokens; **no recorded audit** | **P7**: run axe-core + manual keyboard-only pass, record |
| Performance measurements | ❌ | Budgets (LCP ≤ 2.5s, CLS ≤ 0.1) defined but unmeasured | **P7**: Lighthouse runs, record actuals |
| Screenshots | ✅ | 14 in `docs/tests/screenshots/` (incl. 375px mobile) | **P8**: add new environments + days |
| README / contribution / changelog | 🔶 | README v4.0-dev row updated; CONTRIBUTING exists; **CHANGELOG.md missing** | P8 |
| Pull request vs main | ❌ | Not yet opened | **P8**: open draft PR, requirement-by-requirement report |

---

## C. Task-message claims vs. repository reality (investigated 2026-12-16)

The Phase 2 task message asks to "investigate the 148-versus-249 library-file discrepancy and confirm preservation of all 100 FDA lessons." Investigated:

1. **"249 library files" — no such count exists anywhere in the repository or its git history.** Authoritative counts: `research_paper_writing/` holds **159 Markdown files** = **148 content files + 11 shelf READMEs** (both `main` and this branch, identical). Whole-repo Markdown: 240 on `main`, 269 on the branch (the branch added 29 docs/curriculum files). No file, README, page, or audit has ever claimed 249. **There is no discrepancy to resolve: the 249 figure appears only in the task message, not in the repository.**
2. **"100 FDA lessons" — no such collection exists.** `grep -rli fda` across all Markdown finds exactly **3 files** that mention the string "FDA" at all, each a passing mention (a DistillerSR tool profile's regulatory-alignment note, the preservation inventory, and the gap analysis). There are no FDA lessons, no 100-lesson corpus, and nothing on `main` or any branch that ever contained one. The mission references "existing FDA regulatory materials" (§ Architecture — Ethics and Compliance environment) and "existing ARES research ethics and FDA materials" (§17) — those same references resolve to what the repo actually holds: the Ethics & Compliance skill (3 files) and the tool-profile mentions above. **Preservation is complete because nothing was ever there to preserve; this is recorded so the claim does not resurface.**
3. **Everything mission-listed IS preserved:** `git diff main..research-universe` = 83 files, **5610 insertions, 0 deletions**. All 11 skills (54 files), 5 evaluators, 3 workflows, 7 templates, 5 examples, the full 148+11 library — byte-identical to `main`.

## D. The scheduled link-check workflow (investigated 2026-12-16)

The task message calls it "failed." Reproduced the exact failure by running `main`'s `tools/check_links.py` against a copy of this repository:

- **26 remote URLs fail the HEAD probe: 25 × HTTP 403 and 1 × HTTP 404.**
- The 403s are **bot-blocking, not broken links**: doi.org, ACM, IEEE, and journal sites reject scripted HEAD requests from CI runners (verified same URLs render in browsers; this class of false-failure is well documented for GitHub Actions link checkers). They include genuinely live DOIs (e.g. `10.1126/science.1225829`).
- **Exactly 1 real defect exists**: `examples/computer_science.md` contains the truncated URL `https://doi.org/10.1016/S0079-7421(08` — an unescaped parenthesis cut the DOI at `(08`. This is a content bug to fix (P7).
- The workflow itself is sound and uses current action versions (checkout@v4, setup-python@v5); the failure is a mix of one content bug and a checker that treats publisher bot-blocking as breakage. **Fix plan (P7): repair the truncated DOI; teach the checker a 403-tolerant retry with a browser-like UA, and keep genuine 404s failing. No test is weakened — 404s and malformed URLs still fail the run.**

---

## E. Phase 2 execution order (from this baseline)

1. **P2 — PDF**: blocked on supply; Days 1–6 audit vs PDF deferred, honestly labeled. *(If the PDF arrives mid-phase, insert here.)*
2. **P3 — preservation/counts**: mostly resolved above; remaining action is the auto-count coverage check (README numbers derived by script — already true via `scripts/audit_counts.py`).
3. **P4 — Days 7–50**: build lesson records + pages group by group as `mission-spec-original` (topics come from the mission's eight-group structure and each group's description), with the same 18-part architecture, honest labels, and tests; per-lesson commits.
4. **P5 — Laboratory**: Lab 05 (capstone-style synthetic safety eval, declared synthetic) + Lab 06 (executed NumPy ML leakage experiment), both with reference implementations and recorded results.
5. **P6 — portfolio**: cumulative project builder + export.
6. **P7 — verification**: CI link-check fix (real DOI bug + 403 tolerance), axe accessibility audit, Lighthouse measurements, mobile/browser checks, `/ARES/` base-path validation.
7. **P8 — release**: CHANGELOG, screenshots, draft PR with the requirement-by-requirement report. **No merge/deploy without explicit approval.**

**Honesty rules carried into Phase 2:** no invented sources; no fabricated PDF fidelity; simulated numbers labeled as such; tests not weakened to pass; every claim in this document is checkable against the tree and git history.
