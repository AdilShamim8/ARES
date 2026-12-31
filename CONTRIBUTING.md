# Contributing to ARES / AI Research Universe

**Scope of this guide:** the repository contains two products — the ARES research system (skills, evaluators, workflows, templates, examples, the writing library) and the AI Research Universe learning platform (Research Academy, and later the Laboratory and Frontier). Both are governed by the same discipline: claims must be true, counts must be derived, and sources must be recorded.

## Contribution types

**Fixes and corrections** should identify the file, claim, corrected primary-source URL, and read date. **New material** should be checked against existing coverage, define terms for beginners, follow the repository's house format, and verify external facts against primary sources at contribution time. Label examples as hypothetical, simulated, or executed; identify dataset access tiers. FDA pages that block automated clients should be verified against archived captures of the exact URL, with that method stated.

## Before you change anything

1. Read `docs/audits/PRODUCT_AUDIT.md` (what the repository actually is) and `docs/audits/PRESERVATION_INVENTORY.md` (what may never be deleted or moved).
2. Run the checks so you have a clean baseline:

```bash
python3 scripts/validate_html.py          # HTML tag balance (site + academy pages)
python3 tests/test_links.py               # 1,400+ HTML links, 1,200+ Markdown links
python3 tests/test_registry.py            # project registry fresh; README/homepage/projects-page counts agree
python3 tests/test_academy.py             # curriculum ↔ pages ↔ records consistency
python3 scripts/audit_counts.py           # verified asset counts incl. the platform (single source of truth)
```

3. Branch from `main` for anything larger than a typo fix. Never force-push, never rewrite history others may have built on, never use destructive Git commands on shared branches.

## The five contribution rules

1. **Counts are derived, never hand-maintained.** If your change adds or removes files, rerun `scripts/audit_counts.py` and update claims from its output. The v3.0–v3.4 history contains three separate waves of stale-number defects — this rule exists because of them.
2. **No unsourced claims.** Every external fact (price, statistic, rating, date, module count) carries a source and a read date, following the convention in `research_paper_writing/09_SOURCE_VERIFICATION/`. For Academy content, record the source in the lesson's References table and its `content_status` in `research_academy/curriculum/curriculum.json`.
3. **Label the epistemic status of every example.** Hypothetical, simulation, or executed-result — the label lives with the content (see Day 5's sandbox for the pattern). Never present illustrative values as measured performance.
4. **Preserve contracts.** Skill activation commands (`ACTIVATE: NAME`), evaluator thresholds, and every path under `skills/`, `evaluators/`, `workflows/`, `templates/`, `examples/`, `research_paper_writing/` are load-bearing for existing users. Additive changes are welcome; relocations need a redirect and a cross-reference sweep.
5. **Test what you shipped.** Content-only changes still need `test_links.py` green (a moved file breaks deep links). Anything touching `website/` needs `validate_html.py`, the mobile/accessibility sweep (`python3 scripts/smoke_mobile_a11y.py` — every page at 375 px for horizontal overflow and axe WCAG 2A/AA; scrollable containers need `tabindex="0"`), plus, for interactive features, a smoke check in the style of `scripts/smoke_academy.py`, with results recorded in `docs/tests/`.

## Curriculum content specifically

- Lesson pages live in `website/pages/`; their metadata lives in `research_academy/curriculum/curriculum.json` (the single source of truth — update it first, then the page). `tests/test_academy.py` fails if the two drift.
- Assessment answer keys must match the record files; the generator `scripts/generate_academy_records.py` keeps them aligned.
- A lesson is not "implemented" until its `implementation_status` is `interactive` in the curriculum JSON — never mark a placeholder page as built, and never leave a built page unmarked.
- Learner data is device-local by design. Do not add accounts, analytics, or third-party network requests to the core learning experience.

## Reporting problems

Open an issue with: the file, the exact claim or behavior, and — for factual corrections — the correcting source. Corrections to published facts are treated as P0 (scientific correctness first, per the priority ladder in the product docs).

## Pull-request checklist

- [ ] Every new external fact has a verified primary-source URL and read date
- [ ] No claim duplicates existing coverage without adding something
- [ ] Internal links are relative and resolve from the repository root
- [ ] Counts you touch match the files as merged
- [ ] Markdown and static pages render without introducing an unnecessary build step

## Licensing

Code and original content are MIT (see `LICENSE`). Third-party sources referenced by the repository keep their own licenses; cite, never copy protected material. Educational references to external sites are links, not reproductions.
