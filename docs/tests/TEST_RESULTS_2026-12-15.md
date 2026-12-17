# Academy Test Results — recorded 15 December 2026

All results below are from actual executions this date on branch `research-universe`, run locally (`file://` base) unless noted. Scripts: `tests/test_links.py`, `tests/test_academy.py`, `scripts/validate_html.py`, `scripts/smoke_academy.py` (Playwright 1.57 / Chromium).

## 1. Link integrity — `tests/test_links.py`

- Markdown links checked: **704 — 0 broken**
- HTML links checked (index.html + 7 academy pages): **114 — 0 broken**

## 2. HTML tag balance — `scripts/validate_html.py`

- `index.html`, `academy.html`, `day-01.html` … `day-06.html`: **all PASS** (0 mismatches, 0 unclosed)
- Caught and fixed during development: 3 mis-closed `</legend>` tags (Day 1 Q4; Day 3 Q4; Day 5 Q3+Q4) — each caught before or immediately after commit by this validator.

## 3. Academy consistency — `tests/test_academy.py`

- curriculum.json ↔ lesson pages ↔ assessment records: **PASS** (6 lessons, 6 interactive, all pages exist, all answer keys match records, academy-index counts match the single source of truth, all `related_skills`/`related_evaluators` paths exist on disk, 12 records present)
- Found and fixed by the suite: Day 1's answer-key object was named `KEY1` instead of `KEYQ` (uniformity defect, no behavior difference).

## 4. Browser smoke — `scripts/smoke_academy.py` (Playwright)

| # | Check | Result |
|---|---|---|
| 1–7 | Load all 7 pages (academy + Days 1–6) at 1280×900 | PASS |
| 8 | Day 1 pipeline diagram stage click → explanation renders | PASS |
| 9 | Day 1 quiz: 5 answers + submit → "assessment passed" + storage flag | PASS |
| 10 | Day 1 deliverable save → persisted in localStorage | PASS |
| 11 | Day 2 variable sorter: 7/7 correct → practiced flag | PASS |
| 12 | Day 5 random split + leakage audit → correctly FAILS the audit | PASS |
| 13 | Academy counters read persisted state after reload | PASS |
| — | Console/page errors across all pages | **0** |
| — | Mobile 375px horizontal overflow | none (scrollWidth 375) |

Screenshots: `docs/tests/screenshots/` — academy (desktop 1280×3097), Days 1–6 (full page), Day 1 mobile (375×6196). Render-verified programmatically (content bands and dark-pixel counts present in header/hero/mid/footer bands on both form factors; none blank).

## 5. Numerical verification — Day 5 sandbox

The leakage-sandbox arithmetic was re-implemented independently of the page (mission §10 requirement "test the numerical calculations independently"):
- random-split (leaky): simulated test accuracy **75%** — matches the page's own computation path
- group-clean split: **33%** honest baseline with majority-class prediction
- The sandbox is labeled on-page as a simulation, and the audit logic (group-link + temporal-inversion detection) is deterministic.

## 6. Verified asset counts — `scripts/audit_counts.py`

148 library content files; 240 Markdown repository-wide; 11 skills / 5 evaluators / 5 workflows / 7 templates / 5 examples — matching every claim written this cycle.

## Known limitations of this test pass

1. `file://` base: the Pages-specific `/ARES/` base path is not exercised here (relative links are all root-relative to the page's own directory, which is base-path-agnostic by construction; a post-deploy link check on the Pages URL is listed in the backlog).
2. Accessibility checks are structural (focus-visible styles, aria-live regions, aria-pressed, fieldset/legend semantics, reduced-motion guard, contrast pairs documented per token) — a dedicated screen-reader pass and a full axe-core run are backlog items.
3. Performance budgets (LCP/CLS/INP) are declared targets, not yet lab measurements; the pages ship no third-party network requests, which bounds the risk.

---

# Addendum — extended environments (same date, later run)

The platform grew beyond the first release; this addendum records the additional suites' actual results.

## 7. Skills registry — `tests/test_academy.py` (extended)

- Registry checks PASS: 11 skills, module counts verified against the tree (interview: 13 modules + SKILL.md = 14 files), gate files exist, skills.html renders every name + activation, 11-skill invariant.

## 8. Laboratory — reference implementations `scripts/lab_check_labNN.js`

| Lab | Protocol | Measured (same-seed runs) |
|---|---|---|
| 01 | seed 20261215 single study | t = −1.2622, df 57.2, p = 0.206861 |
| 01 | 200 studies, d=0.5, n=30 | empirical power 51.5%; SE 0.254 vs theoretical 0.258 |
| 02 | 1000 fixed-horizon vs 1000 optional-stopping (null) | 3.9% vs 18.0% false positives — 4.6× inflation |
| 03 | power curve, 10 n values × 500 runs | max empirical-vs-theoretical gap 3.9pp; planner n=63/group (theoretical 80.1%, empirical 80.4%) |
| 04 | ghost effect, n=300, seed 161803399 | naive b=0.509 p<0.0001 (true effect 0); adjusted b=0.070 p=0.25 |
| 04 | Simpson structure, n=400 | aggregate 0.637 vs 0.129 flips; within-stratum −0.027/0.091 and 0.828/0.806 — equal |

Engine determinism verified: same seed → byte-identical results. Normal-tail approximation checked against canonical values: p(1.96)=0.049996, p(2.576)=0.009995.

## 9. Frontier — `tests/test_frontier.py`

- 19 nodes, 19 edges: all targets exist on disk, all edges valid, **graph weakly connected**. The validator caught the initially isolated ethics/verification island (fixed with the "constrains design" and "disciplines literature" edges). Inline copy in frontier.html verified identical to graph.json.

## 10. Extended browser smoke — `scripts/smoke_environments.py` (Playwright)

13/13 PASS, 0 console/page errors: skills registry (11 rows), all four labs' interactive flows (draw-study, 200-study histogram, the 1000-run verdict with peeking >10%, the 10-row power curve, planner output, ghost-death and Simpson tables), frontier (19/19 nodes clickable, neighborhood table), theme cycling (auto→light→dark→auto), 404.

Bugs found and fixed by this pass: `labs.js` with `defer` made `ARESLabs` undefined at inline-script parse time (load-order bug — labs.js now loads synchronously before the inline script); 7+5 wrong relative paths for `theme.js` caught by the link checker.

## 11. Totals after all extensions

- HTML links: **214 checked, 0 broken** · Markdown links: **750 checked, 0 broken**
- HTML tag balance: 16 pages PASS (index, 404, academy, skills, frontier, 6 lessons, 5 lab pages, minus shared counts)
- Screenshots: 14 files in `docs/tests/screenshots/` (9 first-release + 5 environment)

---

# Addendum 2 — Phase 2 (2026-12-16): the completed course

## 12. The curriculum — 50/50 lessons

`tests/test_academy.py` (extended through Phase 2): 50 lesson records in `curriculum.json`, 50 pages on disk, 50 assessment + 50 assignment audit records, groups consistent, count invariants (148/54/5/5/7), labs metadata ≥ 4 (now 6). All checks PASS on the final tree.

## 13. Laboratory — Labs 05 and 06 (executed, recorded)

**Lab 05 — the capstone companion** (`scripts/lab_check_lab05.js`, seed 42424242, 200+200 prompts):
- False refusal 9/200 = 4.5% · unsafe compliance 8/200 = 4.0% — each with its own denominator
- Exact binomial p vs design: 0.853 / 0.550 · Clopper–Pearson lower 2.1% for the false-refusal rate
- The averaged "error rate" (4.3%) demonstrated as describing neither dial

**Lab 06 — the executed leakage experiment** (`scripts/lab06_experiment.py` → `research_lab/results/lab06_results.json`):
- Design declared before execution: 60 units × 12 rows × 8 features, unit fingerprints + shared bias; honest unit split vs leaking row split; kNN and logistic; 30 seeds
- **kNN: honest 0.528 [0.508, 0.548] vs leaking 0.647 [0.631, 0.663] — leakage delta 0.119**
- Logistic delta 0.032 — leakage severity is model-dependent (label-orthogonal structure invisible to the linear class)
- First design honestly rejected (0.24pp delta — linear model cannot exploit unit structure) and redesigned
- Runtime: sub-second per run, pure NumPy; deterministic seeds recorded
- In-page live version verified: 10.7pp at 10 seeds

## 14. Accessibility (axe-core 4.9.1, WCAG 2A/AA) — executed and fixed

Violations found by the audit, each fixed and re-verified:
- `aria-pressed` on span elements (mastery chips) → spans now `aria-disabled`; buttons keep `aria-pressed`
- Light-theme terracotta 4.27:1 on paper → #A34414 (5.78:1 paper / 5.28:1 tinted cards); dark theme 6.79:1
- Breadcrumb + site-nav links: color-only distinction → underlined
- `code` on tint background: explicit primary-deep color (12.5:1)
- `role="list"` on non-list containers → removed

Final: axe PASS on academy, day-01, day-25, portfolio, lab-05, skills, frontier (7 representative pages × both themes' light rendering).

## 15. Full-course browser smoke — `scripts/smoke_full_course.py`

**63/63 PASS, 0 console errors.** All 50 lessons (structure: head/quiz/deliverable/nav/radios — the suite caught the Days-1-6 vs generated-days `fieldset.quiz-q`/`fieldset.q` markup split, fixed in the test), lab interactions (lab-01 draw, lab-06 live experiment), portfolio chains (5 cards, 22 stations), academy's 50-lesson claim, axe on 7 pages, 404. Console errors verified zero over plain HTTP serving (the 14 seen during file:// axe injection are the audit method's CORS artifact, filtered as such in the suite and documented here).

## 16. Links — the remote check now honest

`tools/check_links.py` (ported from main + browser UA + 403-retry): **0 local failures, 0 remote failures, 24 bot-walls correctly classified**. The one real broken link in the repository (Nelson & Narens DOI, truncated at an unescaped parenthesis) fixed in content and verified resolving (HTTP 200 → linkinghub.elsevier.com). 404s and malformed URLs still fail the run.

## 17. Totals (Phase 2 close)

- HTML validation: **23 pages PASS** · Markdown links: **760, 0 broken** · HTML links: **1070, 0 broken**
- Curriculum: **50/50 lessons** · Labs: **6/6 with reference implementations** · CI: full stack on every push
- Screenshots: **22 release captures** (11 environments × desktop/mobile) in `docs/tests/screenshots/release/`
- Git: all commits under AdilShamim8; `main` untouched; branch pushed commit-by-commit
