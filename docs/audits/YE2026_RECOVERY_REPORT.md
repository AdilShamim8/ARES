# Year-end recovery report and gap register (2026-12-31)

**Date:** 2026-12-31 · **Branch:** `feat/ares-2026-year-end-research-release` (from `main` at `30c39ea`) · **Baseline SHA:** `30c39ea970017d97f94b99a66a56765b4088ec52`

This is the Phase Zero / Phase One record for the year-end mission. Every finding below was verified against the repository tree, the GitHub API, or a CI log on the date above. Nothing in this document is inferred from a mission brief alone.

## 1. Baseline (verified)

| Item | Value | How verified |
|---|---|---|
| Default branch | `main` | `git symbolic-ref refs/remotes/origin/HEAD` |
| Commits on `main` | 1,186 | `git rev-list --count origin/main` |
| Remote branches | `main`, `research-universe` (fully merged; 0 ahead, 1 behind) | `git rev-list` both ways |
| Tags | none | `git tag` |
| Open pull requests | none (PRs #1, #2, #3 all merged: 12-17, 12-20, 12-21) | GitHub API |
| Branch protection | none on `main` | GitHub API (404 on `/branches/main/protection`) |
| Stashes / worktrees / uncommitted work | none (fresh clone) | `git stash list`, `git worktree list` |
| Local test suites at baseline | 12/12 PASS; browser suite all PASS, 0 console errors | run in this session (see §4) |
| Last push to `main` | 2026-12-21 (`30c39ea`) | GitHub API `pushed_at` |
| GitHub Pages build | success at `30c39ea` (2026-12-21) | Actions runs |
| Owner contributions (all time) | 11,880 calendar contributions (11,673 commit contributions) | GitHub GraphQL `contributionsCollection` |
| Owner contributions (calendar 2026) | 11,869 | same, `from`/`to` = 2026 |

**Milestone arithmetic.** The 20,000 milestone is about 8,120 contributions away at baseline. This mission's target of ~200 commits cannot close that gap; the number is reported as measured, not managed.

## 2. Recovery: what was unfinished

There was no orphaned work to recover: every branch is merged and the remote tree is clean. The unfinished items are all *incomplete synchronisations* left by earlier sessions:

| # | Unfinished item | Evidence | Classification |
|---|---|---|---|
| R-1 | Live site and homepage still report **20 implemented / 17 executed** projects; the tree has **34 / 31** | `website/pages/projects.html` (hero, meta, footer row), `index.html` facts row, entry table, judgebox | Partially implemented — the Day-2 session fixed README line 9 only |
| R-2 | README still says **26 built / 23 executed** in the environment table | `README.md:25` | Stale documentation |
| R-3 | Scheduled link-check on `main` **failed on 2026-12-28** | Actions run `52337583387` | Blocked by CI (see B-01, B-02) |
| R-4 | Day-2 gap register statuses never updated at handover (D2-G2, G5–G9 read "planned" though `CHANGELOG.md` v4.4 reports them done) | `P0_AUDIT_2026-12-21.md:31–38` | Stale documentation |
| R-5 | CHANGELOG intro and v4.3-dev entry still say the platform is "NOT merged … not deployed"; entries are out of chronological order; the PR #2/#3 merges are unrecorded | `CHANGELOG.md:3,31` | Stale documentation |

Root cause of the 20/17 vs 26/23 vs 34/31 disagreement (the mission's §5 question): **hardcoded prose in a generator plus hand-edited pages, with no derivation step.** `scripts/build_projects_page.py` writes "first 20 … 17 executed" as literal text (lines 25, 46); later batches appended catalog records and patched the table rows but never regenerated the hero. The README's environment table was last touched in the Day-1 era; its headline was touched in Day-2. `scripts/audit_counts.py` — declared the "single source of truth" — does not count projects, labs, lessons or frontier topics at all, so nothing could catch the drift. It is **not** caused by branch differences, missing registrations, or stale maturity labels: the catalog, the 31 `results.json` files and the 31 runner scripts agree exactly.

## 3. Gap register

Severity: **P0** = false or broken on the live product; **P1** = scientific-integrity or CI risk; **P2** = consistency/hygiene; **P3** = cosmetic.

| ID | Finding | Affected files | Severity | Class | Status |
|---|---|---|---|---|---|
| A-01 | Projects page hero, meta description and footer state 20 implemented / 17 executed / "20 of the 100-project staged target"; reality 34 / 31 | `website/pages/projects.html`, `scripts/build_projects_page.py` | P0 | Verified | closed (3, 4) |
| A-02 | Homepage facts row "Projects 20 · 17 executed", entry table "first 20 built — 17 executed", judgebox "20 of 100 projects with executed results" | `index.html:420,442,742` | P0 | Verified | closed (3) |
| A-03 | README environment table "first 26 built — 23 executed" | `README.md:25` | P1 | Verified | closed (3, 7) |
| A-04 | README release badge "v4.2-dev (research-universe branch)" and footer "ARES v3.5 … Current as of December 11, 2026" | `README.md:4,594` | P2 | Verified | closed (7) |
| A-05 | README architecture drift: "10 core research mastery engines", "4 quantitative … engines", dangling comments beside skill 11 / evaluator 5, library tree omits `10_FDA_REGULATORY/`, "Four … pipelines" above a five-row table, "All 10 skills in sequence" | `README.md:181,191–192,194,198–199,224–234,339,455` | P2 | Verified | closed (7) |
| A-06 | CHANGELOG stale deployment claims, chronological order, missing merge entries | `CHANGELOG.md` | P2 | Verified | closed (release) |
| A-07 | "249-file learning library" (refuted count) | `AGENT_INSTALL_PROTOCOL.md:11` | P2 | Verified | closed (7) |
| A-08 | Baseline link counts stale ("704+ Markdown links, 114+ HTML links"; measured 1,180+ / 1,446) | `CONTRIBUTING.md:17` | P3 | Verified | closed (7) |
| A-09 | Day-2 register statuses stale | `docs/audits/P0_AUDIT_2026-12-21.md` | P3 | Verified | closed (7) |
| A-10 | `audit_counts.py` omits projects, labs, lessons, frontier topics; README counts line is hand-maintained | `scripts/audit_counts.py`, `README.md:508` | P1 | Verified | closed (4) |
| A-11 | `tests/test_expansion.py` hardcodes "34 projects (31 executed …)" in its docstring/summary rather than deriving | `tests/test_expansion.py:3,129` | P3 | Verified | closed (4, 10) |
| A-12 | CI step name "all 23 pages + index" (75 pages exist) | `.github/workflows/tests.yml:24` | P3 | Verified | closed (4) |
| B-01 | Link checker treats doi.org resolver outages ("Backend is unhealthy") as dead links: no retry, no out-of-band corroboration. Ten DOIs failed this way on 2026-12-28; all ten are registered (Crossref) and resolve today | `tools/check_links.py` | P1 | Verified | closed (5, 22) |
| B-02 | FDA expedited-programs hub link uses `…accelerated-approval-and-priority-review`; the CI found no Wayback snapshot for it and the search-indexed canonical hub is `/patients/learn-about-drug-and-device-approvals/fast-track-breakthrough-therapy-accelerated-approval-priority-review`. Four sub-page links use the same `and` form | `research_paper_writing/10_FDA_REGULATORY/26–29_*.md`, `09_SOURCE_VERIFICATION/02_url_master_list.md` | P1 | Verified (search index; fda.gov bot-walls this network) | closed (6) |
| C-01 | Projects P-035 … P-100 have no catalog records | `research_academy/projects/catalog.json` | — | Planned backlog | open — backlog |
| D-01 | "PeerRead 100-pool benchmark (83.8% pairwise ordering accuracy)" is claimed in four files; the repository contains **no** code, splits, data or reproduction artifacts for it | `README.md`, `skills/06_quality_fortress/SKILL.md`, `skills/06_quality_fortress/expert_paper_reviewer.md`, `index.html` | P1 | Verified | closed (10, 11) |
| F-01 | Lab 06's result manifest embeds wall-clock runtime, so a rerun is not byte-identical although the manifest says "deterministic" (scientific values reproduce exactly) | `scripts/lab06_experiment.py`, `research_lab/results/lab06_results.json` | P1 | Verified | closed (21) |
| F-02 | Result manifests: 25/31 share one schema, six deviate; seeds exist only as free text inside `reproduction`; no structured environment, dataset hash or experiment ID | `projects/*/results.json` | P1 | Verified | closed for new experiments (8); legacy manifests carry data_kind and reproduction records (9, 15) |
| I-01 | No secret-scanning or dependency-validation step in CI | `.github/workflows/tests.yml` | P2 | Proposed | closed (23) |
| H-01 | Mobile layout, keyboard navigation and axe audits are verified only for the pages the smoke suite covers; the other site pages are untested at 375 px | `scripts/smoke_full_course.py` | P1 | Verified | closed (20) |

Items marked *Suspected* or *Proposed* are promoted to *Verified* only once evidence is recorded in this file.

## 4. Baseline test record (this session)

```
validate_html PASS · test_links PASS (1,446 HTML links, 0 broken) · test_academy PASS ·
test_frontier PASS · test_expansion PASS (34 projects, 31 executed with records) ·
test_evaluators PASS · lab_check_lab01–05 PASS · lab06_experiment PASS (values reproduce;
runtime field differs — F-01) · smoke_full_course: all PASS, 0 console errors
```

The remote link probe was not run from this sandbox as a pass/fail gate because fda.gov answers every request from this network with the same 401 bot-wall page; its verdicts are taken from the 2026-12-28 CI log instead.

## 5. Resolution (2026-12-31)

Numbers in parentheses are commit ordinals on the release branch (1 = the first commit after the baseline). Two items were added to the register during implementation:

| ID | Finding | Resolution |
|---|---|---|
| R-6 | P-005 did not reproduce from its own script (off-by-one indices; a runtime field hard-coded to 0.5); its recorded reproduction command named a script that never existed; 30 runners did not emit the `data_kind` their manifests carried | fixed — `tools/verify_reproduction.py --all` now reports every executed experiment matched |
| R-7 | 26 site pages failed axe WCAG 2A/AA at 375 px (unfocusable scrollable regions, unlabelled selects) — invisible to the desktop-only audit | fixed — `scripts/smoke_mobile_a11y.py`: 76/76 pages, 0 violations |
| R-8 | The remote link gate failed CI on a connection timeout to a live host | fixed — timeouts corroborated out-of-band; 15 verdict paths force-tested |
