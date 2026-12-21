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

## v4.3-dev — December 17, 2026 — The expansion mission: FDA, clinical, projects

**The repository's second knowledge expansion, in one session, all on the `research-universe` branch (still not merged or deployed):**

- **Reintegration:** `origin/main` merged (the FDA & RWD library's 100 lessons + v3.5 release joined the platform); the merge's own fallout fixed with evidence (the FDA README's pre-wave index numbers, two off-by-one depth links, the library invariant 148→248).
- **Phase 0:** five fresh audit documents, built on ground truth (the FDA CURRICULUM AUDIT corrected the mission's preliminary map — RWD starts at lesson 37; lessons 67–75 are datasets+quality+privacy, not biostatistics).
- **M1 — the source registry:** 11 books with verified metadata (every author/publisher checked against public pages this session; no full-text review claimed anywhere), 12 regulatory sources hierarchy-graded, 17 datasets with hard access tiers, 24 concepts, the traceability matrix, and the copyright governance doc.
- **M3 — all 100 FDA lessons carry practice blocks** (retrieval questions + exercise + mastery criterion), each grounded in the lesson's own content.
- **M4 — the Clinical Knowledge System:** 9 interactive modules across epidemiology, RWE, biostatistics, causal inference — the domains the audit found entirely absent — each with a live seeded experiment whose numbers were independently verified at construction (the CM-08 truths corrected by this session's own 200k-sample check; the P-007/P-009/P-013/P-001 first drafts caught by their own verification and fixed).
- **M5 — the Project Laboratory:** the 100-project catalog + the first 20: 17 executed and verified (results.json per project: design declared, seeds, numbers, reproduction command), 3 honest learner-executed protocols.
- **M2 — the beginner experience:** README rewritten beginner-first (three paths, verified counts, stated limitations); the FDA Academy, Clinical, and Projects site pages; nav wired.
- **M6 — the evaluator regression suite:** rubric structure, gates, band contiguity, the forbidden publication-guarantee check, and the 10-case labeled bank.
- **Verification:** 3 new test suites in CI; the browser smoke extended (69/69, 0 console errors — its extension caught a real asset-depth bug on the clinical pages); 1373 HTML + ~900 Markdown links, 0 broken.

## v4.3.1 — December 20, 2026 — Day-1 P0 autonomous improvement

**The release-health and deepening pass, all on `research-universe`:**

- **G-001 (P0):** CI's red Link-integrity gate on `main` fixed — fda.gov began answering scripted requests domain-wide with 401 (verified as a bot-wall: the homepage and never-linked pages 401 identically); the checker's documented policy extended with in-code evidence, 404s still fail (an injected dead URL verified failing).
- **G-002/G-004/G-010:** the deployed homepage's front door rewritten from the retired v3.5 identity to the platform: new hero ("From a first research question to independent discovery"), derived facts row, three entry paths, a seven-row platform entry table at the top of the page; the four-vs-six labs miscount fixed; title/meta updated; mobile-checked (0px overflow at 375px).
- **G-003:** every "not merged, not deployed" claim in README/docs corrected to the verified truth (PR #1 merged 2026-12-17; platform verified serving live 2026-12-20); v4.3-live version row added.
- **G-011/G-005:** the deployed-site audit ran for the first time — axe-core WCAG 2A/AA against the live URLs (found and fixed two contrast violations: `--ink-3` 3.28:1 → 5.17:1, `--warn` 4.22:1 → 5.06:1; homepage now 0 violations) plus CDP performance actuals (10 pages, 200s, 0.78–1.36s, DOM 119–887) recorded in `docs/audits/DEPLOYED_SITE_AUDIT.json`.
- **G-007:** the prerequisite graph — 50 nodes / 52 edges generated from the validated curriculum with cycle detection at build time, rendered as a clickable SVG on the Academy index.
- **G-008:** the ML-evaluation experiment batch, executed and recorded: **P-021 calibration** (ECE 0.156 vs 0.022 at equal accuracy), **P-022 distribution shift** (accuracy *rose* under covariate shift while confidence became extrapolation), **P-023 shortcut learning** (0.992 in-world → 0.735 deployed; the confession in the weight vector), **P-024 multiple-testing correction** (FWER 0.051→0.931 measured across m; the power price), **P-025 contamination detection** (4.0× distance separation; precision 0.917 / recall 1.0 self-calibrated), **P-026 baseline comparison** (the 0.1pp 'win' demolished at p=0.8776 beside a real 10.4pp gain). Catalog: 26 projects, 23 executed.
- **G-009:** the skill integration registry — all 11 skills cross-linked to lessons/projects/labs/assessment surfaces, references validated at build, a standing gate in the suite.
- **G-006:** the frontier AI-research topic layer — 7 topics (attention, evaluation, causal ML, calibration, agents, interpretability, alignment) with 12 open questions, every one honestly labeled unresolved where the field has no answer; browsable page, mobile-clean.

## v4.4 — December 21, 2026 — Day-2 P0 autonomous improvement

**The release-hardening and deepening pass, all on `research-universe`:**

- **D2-G1 (P0):** CI's link gate on `main` failed again after the PR-#2 merge — fda.gov's edge serves *deceptive* 404s to GitHub runners (verified against 401s from other networks; identical 5,327-byte responses for real, linked, and never-existing paths). The checker now corroborates cloak-domain 404s out-of-band via the Wayback CDX API with three honest verdicts; non-cloak 404s still fail (force-tested).
- **D2-G3:** the Day-2 reproduction roll found P-024's results were **not reproducible** (`hash()` in a seed — Python hash randomization); fixed with stable offsets, re-executed twice with identical output; the other five Day-1 experiments reproduce exactly.
- **D2-G6:** eight executed experiments (P-027..034): reasoning evaluation (self-consistency 0.792→1.000, +20.8pp at zero solver change), low-resource LM (the n-gram small-data double-cross: order-2 beats order-3), bandit exploration (regret 18.1%→4.6%; identification ≠ exploitation), bootstrap coverage (world-dependent coverage; impossible coverage as a harness diagnostic), ablation attribution (interaction −0.094 — attribution is a choice, not a decomposition), retrieval evaluation (metric disagreement + the synonym trap: recall 1.0→0.714), evaluator agreement (κ 0.052 at 58% raw; error-echoes manufacture agreement), citation-verification economics (25% audit coverage ⇒ 71.4% escape).
- **D2-G5:** the frontier topic layer doubles to **16 topics** (batch 2: reasoning, pretraining, post-training, RL, inference-time compute, multimodal, world models, distributed/efficient training, automated experimentation) with 16 more open questions, all honestly labeled.
- **D2-G7/G8/G9:** device-local progress tracking extends to the **FDA page (100 lessons)**, the **clinical page (9 modules)**, and the **projects page (34 rows)** — same localStorage record, browser-verified persistence; all 34 project rows now link their repo READMEs; a category+status filter with exact counts (31/3/34). While wiring it, a real content defect surfaced and was fixed: **75 of the 100 FDA lesson links had empty titles** — backfilled from the lesson files' H1s; the FDA page's 375px overflow (136px) fixed by responsive column collapse and code wrapping.
- **Testing:** the full-course browser smoke grows **69 → 78 checks** (nine standing regression gates for the new interactive surfaces), all PASS, 0 console errors.
