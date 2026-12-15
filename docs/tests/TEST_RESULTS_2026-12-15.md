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
