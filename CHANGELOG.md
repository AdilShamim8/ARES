# Changelog — ARES / AI Research Universe

All notable changes to this repository. The v4 series develops on the `research-universe` branch (NOT merged to `main` or deployed without explicit approval).

## v4.2-dev — December 16, 2026 — Phase 2: completion, validation and release prep

The 50-day curriculum is **complete and interactive**: all eight groups, all 50 lessons, each with the full 18-part architecture, criterion-referenced assessment, cumulative-project deliverable, and per-lesson audit records (`assessments/`, `assignments/`). Days 7–50 are `mission-spec-original` — built to the mission specification; the 50-day source PDF has never been supplied, so no lesson claims PDF fidelity (auditable per lesson in `curriculum.json`).

- **Laboratory grows to six labs**, all with independent reference implementations: Lab 05 (the capstone companion — false refusal 4.5% / unsafe compliance 4.0% with correct denominators, exact binomial tests, Clopper–Pearson intervals, the averaged-error-rate bug demonstrated live) and Lab 06 (the executed data-leakage experiment: honest unit split vs leaking row split, kNN 0.528→0.647 = 11.9pp leakage delta, logistic 3.2pp — leakage severity is model-dependent; 30 seeds, record in `research_lab/results/lab06_results.json`; the first design was honestly rejected at 0.24pp and redesigned).
- **Research Portfolio**: the five chains (question / evidence / communication / conduct / capstone) rendered from the learner's device-local deliverables, filled-vs-owed with honest gaps, Markdown export, JSON import, confirmed reset — and the completion-vs-mastery distinction kept honest (mission §16).
- **Accessibility audit executed and fixed**: axe-core WCAG 2A/AA passes on all representative pages. Real bugs found and fixed: `aria-pressed` on spans (chips), terracotta 4.27:1 failing AA (now 5.78:1 light, 6.79:1 dark), un-underlined breadcrumb/nav links, code-on-tint contrast, `role="list"` misuse.
- **The link-check mystery solved and fixed**: the scheduled workflow's failures were 25 publisher bot-walls (doi.org/ACM/IEEE 403s to anonymous CI probes) + exactly **one real broken link** — the Nelson & Narens DOI truncated at an unescaped parenthesis in `examples/computer_science.md`, now percent-encoded and verified resolving (HTTP 200). `tools/check_links.py` ported with browser UA + 403-retry; **404s and malformed URLs still fail the run** — nothing was weakened.
- **CI runs the full stack**: HTML validation (23 pages), local + remote links, academy consistency (50 lessons ↔ pages ↔ records ↔ count invariants), frontier graph validation, six labs' reference computations, and the full-course browser suite (50 lessons + labs + portfolio + axe), on every push and PR. Deployment pipeline untouched.
- **Phase 2 entry audit**: `docs/audits/IMPLEMENTATION_STATUS.md` — requirement-by-requirement status with evidence; investigated and refuted the task's "249-file library" and "100 FDA lessons" claims (neither exists anywhere in the repo or its git history; the library is 148 content + 11 READMEs = 159 files, preserved byte-identical to main — 0 deletions across the branch).
- Full-course smoke: **63/63 PASS, 0 console errors** (verified over HTTP serving as well as file://). Screenshots: 22 release captures (desktop 1280 + mobile 375, all environments) in `docs/tests/screenshots/release/`.

## v4.1-dev — December 16, 2026 — the four-environment platform

Skills Registry (11 skills as a journey with gates, generated from a tree-verified JSON), the Research Laboratory (Labs 01–04: sampling distributions with empirical-vs-theoretical SE, optional stopping's 4.6× false-positive inflation, the power curve + n=63 planner, confounding's ghost effect 0.509→0.070), the Frontier knowledge graph (19 nodes / 19 edges, referential integrity + connectivity validated), eight group guides, tests-only CI, CODE_OF_CONDUCT, SECURITY, the honest 404, favicon, theme toggle.

## v4.0-dev — December 15, 2026 — the platform opens

Homepage, Academy navigation, Foundations Days 1–6 fully interactive, local progress tracking, the content model (`curriculum.json`), design tokens, ADR-001, the audits, the test layer.

## v3.x — December 2026 — the ARES library era

The 148-file verified research-writing library, 11 skills, evaluators, workflows, templates; see README's version table.
