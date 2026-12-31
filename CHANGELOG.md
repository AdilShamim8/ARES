# Changelog — ARES / AI Research Universe

All notable changes to this repository. The v4 platform was developed on the `research-universe` branch and merged into `main` through PRs #1 (2026-12-17), #2 (2026-12-20) and #3 (2026-12-21); the year-end release was developed on `feat/ares-2026-year-end-research-release`.

## v4.5 — December 31, 2026 — The year-end research release

**Audit → recover → repair → experiment → validate, in one pass, on `feat/ares-2026-year-end-research-release` (see `docs/audits/YE2026_RECOVERY_REPORT.md` for the gap register and `docs/audits/YE2026_FINAL_REPORT.md` for the evidence).**

- **One registry, one number.** `research_academy/projects/registry.json` is derived from the tree (`scripts/build_project_registry.py`), assigns every project an explicit maturity level (1 planned … 7 independently reproduced), and feeds the projects page, the homepage and the README through `build_projects_page.py` and `sync_counts.py`. `tests/test_registry.py` fails the build if any displayed project count drifts from the registry — the defect that let the live site say 20/17 while the tree held 34/31.
- **Reproduction infrastructure.** Schema-2 manifests (`tools/ares_exp.py`: experiment id, explicit `data_kind`, structured seeds, environment, dataset hash, config hash) and a reproduction tool (`tools/verify_reproduction.py`) that reruns each experiment from its own command and records the outcome; 37 experiments now carry a matched reproduction record (maturity 6). The audit found and fixed a non-reproducing runner (P-005: off-by-one indices and a fabricated runtime field), 30 runners that did not emit the field their manifests carried, and a reproduction command pointing at a script that never existed.
- **Seven new executed projects, two on real data.** P-036 missing-data mechanisms; P-037 regression to the mean; P-038 the winner's curse; P-039 selective prediction; P-040 evaluation reliability (position and verbosity bias); **P-035** the PeerRead ICLR 2017 claim audit (427 real submissions: a reviewer-score heuristic alone orders accept/reject at 97.8%, so the earlier 83.8% claim is below a one-line baseline); **P-041** a ClinicalTrials.gov registry audit (2,000 real records: enrollment climbs 35 → 55 → 360 from Phase 1 to 3; ~43% of completed Phase 2–3 trials show results). No project has yet run on a real model.
- **Evaluators state what they are.** All five rubrics open with a status statement — heuristic rubrics applied as judgments; band language not empirically validated; the gate is a chosen threshold, not an acceptance probability — and no longer present citation counts or review outcomes as predictions. The evaluator regression suite enforces it.
- **CI.** The remote link gate survives doi.org resolver outages (Crossref corroboration) and connection timeouts (Wayback corroboration) without weakening 404s; 15 force-tested verdict paths run before the live probe. A secret scan covers every tracked file. Lab 06's rerun is checked for identity. A mobile + accessibility sweep audits all 76 pages at 375 px (26 pages fixed: unfocusable scrollable regions, unlabelled selects).
- **Documentation truthfulness.** README badge, footer, architecture tree and counts; CHANGELOG order and deployment claims; the install protocol's refuted "249-file" library; the Day-2 register's stale statuses; FDA expedited-program links moved to the canonical paths.

v4.4 — December 21, 2026 — Day-2 P0 autonomous improvement
## v4.4 — December 21, 2026 — Day-2 P0 autonomous improvement

**The release-hardening and deepening pass, all on `research-universe`:**

- **D2-G1 (P0):** CI's link gate on `main` failed again after the PR-#2 merge — fda.gov's edge serves *deceptive* 404s to GitHub runners (verified against 401s from other networks; identical 5,327-byte responses for real, linked, and never-existing paths). The checker now corroborates cloak-domain 404s out-of-band via the Wayback CDX API with three honest verdicts; non-cloak 404s still fail (force-tested).
- **D2-G3:** the Day-2 reproduction roll found P-024's results were **not reproducible** (`hash()` in a seed — Python hash randomization); fixed with stable offsets, re-executed twice with identical output; the other five Day-1 experiments reproduce exactly.
- **D2-G6:** eight executed experiments (P-027..034): reasoning evaluation (self-consistency 0.792→1.000, +20.8pp at zero solver change), low-resource LM (the n-gram small-data double-cross: order-2 beats order-3), bandit exploration (regret 18.1%→4.6%; identification ≠ exploitation), bootstrap coverage (world-dependent coverage; impossible coverage as a harness diagnostic), ablation attribution (interaction −0.094 — attribution is a choice, not a decomposition), retrieval evaluation (metric disagreement + the synonym trap: recall 1.0→0.714), evaluator agreement (κ 0.052 at 58% raw; error-echoes manufacture agreement), citation-verification economics (25% audit coverage ⇒ 71.4% escape).
- **D2-G5:** the frontier topic layer doubles to **16 topics** (batch 2: reasoning, pretraining, post-training, RL, inference-time compute, multimodal, world models, distributed/efficient training, automated experimentation) with 16 more open questions, all honestly labeled.
- **D2-G7/G8/G9:** device-local progress tracking extends to the **FDA page (100 lessons)**, the **clinical page (9 modules)**, and the **projects page (34 rows)** — same localStorage record, browser-verified persistence; all 34 project rows now link their repo READMEs; a category+status filter with exact counts (31/3/34). While wiring it, a real content defect surfaced and was fixed: **75 of the 100 FDA lesson links had empty titles** — backfilled from the lesson files' H1s; the FDA page's 375px overflow (136px) fixed by responsive column collapse and code wrapping.
- **Testing:** the full-course browser smoke grows **69 → 78 checks** (nine standing regression gates for the new interactive surfaces), all PASS, 0 console errors.
v4.3.1 — December 20, 2026 — Day-1 P0 autonomous improvement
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

v4.3-dev — December 17, 2026 — The expansion mission: FDA, clinical, projects
## v4.3-dev — December 17, 2026 — The expansion mission: FDA, clinical, projects

**The repository's second knowledge expansion, in one session, all on the `research-universe` branch (merged into `main` as PR #1 the same day and deployed; verified serving live 2026-12-20):**

- **Reintegration:** `origin/main` merged (the FDA & RWD library's 100 lessons + v3.5 release joined the platform); the merge's own fallout fixed with evidence (the FDA README's pre-wave index numbers, two off-by-one depth links, the library invariant 148→248).
- **Phase 0:** five fresh audit documents, built on ground truth (the FDA CURRICULUM AUDIT corrected the mission's preliminary map — RWD starts at lesson 37; lessons 67–75 are datasets+quality+privacy, not biostatistics).
- **M1 — the source registry:** 11 books with verified metadata (every author/publisher checked against public pages this session; no full-text review claimed anywhere), 12 regulatory sources hierarchy-graded, 17 datasets with hard access tiers, 24 concepts, the traceability matrix, and the copyright governance doc.
- **M3 — all 100 FDA lessons carry practice blocks** (retrieval questions + exercise + mastery criterion), each grounded in the lesson's own content.
- **M4 — the Clinical Knowledge System:** 9 interactive modules across epidemiology, RWE, biostatistics, causal inference — the domains the audit found entirely absent — each with a live seeded experiment whose numbers were independently verified at construction (the CM-08 truths corrected by this session's own 200k-sample check; the P-007/P-009/P-013/P-001 first drafts caught by their own verification and fixed).
- **M5 — the Project Laboratory:** the 100-project catalog + the first 20: 17 executed and verified (results.json per project: design declared, seeds, numbers, reproduction command), 3 honest learner-executed protocols.
- **M2 — the beginner experience:** README rewritten beginner-first (three paths, verified counts, stated limitations); the FDA Academy, Clinical, and Projects site pages; nav wired.
- **M6 — the evaluator regression suite:** rubric structure, gates, band contiguity, the forbidden publication-guarantee check, and the 10-case labeled bank.
- **Verification:** 3 new test suites in CI; the browser smoke extended (69/69, 0 console errors — its extension caught a real asset-depth bug on the clinical pages); 1373 HTML + ~900 Markdown links, 0 broken.

v4.2-dev — December 16, 2026 — Phase 2: completion, validation and release prep
## v4.2-dev — December 16, 2026 — Phase 2: completion, validation and release prep

The 50-day curriculum is **complete and interactive**: all eight groups, all 50 lessons, each with the full 18-part architecture, criterion-referenced assessment, cumulative-project deliverable, and per-lesson audit records (`assessments/`, `assignments/`). Days 7–50 are `mission-spec-original` — built to the mission specification; the 50-day source PDF has never been supplied, so no lesson claims PDF fidelity (auditable per lesson in `curriculum.json`).

- **Laboratory grows to six labs**, all with independent reference implementations: Lab 05 (the capstone companion — false refusal 4.5% / unsafe compliance 4.0% with correct denominators, exact binomial tests, Clopper–Pearson intervals, the averaged-error-rate bug demonstrated live) and Lab 06 (the executed data-leakage experiment: honest unit split vs leaking row split, kNN 0.528→0.647 = 11.9pp leakage delta, logistic 3.2pp — leakage severity is model-dependent; 30 seeds, record in `research_lab/results/lab06_results.json`; the first design was honestly rejected at 0.24pp and redesigned).
- **Research Portfolio**: the five chains (question / evidence / communication / conduct / capstone) rendered from the learner's device-local deliverables, filled-vs-owed with honest gaps, Markdown export, JSON import, confirmed reset — and the completion-vs-mastery distinction kept honest (mission §16).
- **Accessibility audit executed and fixed**: axe-core WCAG 2A/AA passes on all representative pages. Real bugs found and fixed: `aria-pressed` on spans (chips), terracotta 4.27:1 failing AA (now 5.78:1 light, 6.79:1 dark), un-underlined breadcrumb/nav links, code-on-tint contrast, `role="list"` misuse.
- **The link-check mystery solved and fixed**: the scheduled workflow's failures were 25 publisher bot-walls (doi.org/ACM/IEEE 403s to anonymous CI probes) + exactly **one real broken link** — the Nelson & Narens DOI truncated at an unescaped parenthesis in `examples/computer_science.md`, now percent-encoded and verified resolving (HTTP 200). `tools/check_links.py` ported with browser UA + 403-retry; **404s and malformed URLs still fail the run** — nothing was weakened.
- **CI runs the full stack**: HTML validation (23 pages), local + remote links, academy consistency (50 lessons ↔ pages ↔ records ↔ count invariants), frontier graph validation, six labs' reference computations, and the full-course browser suite (50 lessons + labs + portfolio + axe), on every push and PR. Deployment pipeline untouched.
- **Phase 2 entry audit**: `docs/audits/IMPLEMENTATION_STATUS.md` — requirement-by-requirement status with evidence; investigated and refuted the task's "249-file library" and "100 FDA lessons" claims (neither exists anywhere in the repo or its git history; the library is 148 content + 11 READMEs = 159 files, preserved byte-identical to main — 0 deletions across the branch).
- Full-course smoke: **63/63 PASS, 0 console errors** (verified over HTTP serving as well as file://). Screenshots: 22 release captures (desktop 1280 + mobile 375, all environments) in `docs/tests/screenshots/release/`.

v4.1-dev — December 16, 2026 — the four-environment platform
## v4.1-dev — December 16, 2026 — the four-environment platform

Skills Registry (11 skills as a journey with gates, generated from a tree-verified JSON), the Research Laboratory (Labs 01–04: sampling distributions with empirical-vs-theoretical SE, optional stopping's 4.6× false-positive inflation, the power curve + n=63 planner, confounding's ghost effect 0.509→0.070), the Frontier knowledge graph (19 nodes / 19 edges, referential integrity + connectivity validated), eight group guides, tests-only CI, CODE_OF_CONDUCT, SECURITY, the honest 404, favicon, theme toggle.

v4.0-dev — December 15, 2026 — the platform opens
## v4.0-dev — December 15, 2026 — the platform opens

Homepage, Academy navigation, Foundations Days 1–6 fully interactive, local progress tracking, the content model (`curriculum.json`), design tokens, ADR-001, the audits, the test layer.

v3.x — December 2026 — the ARES library era
## v3.x — December 2026 — the ARES library era

The 148-file verified research-writing library, 11 skills, evaluators, workflows, templates; see README's version table.

