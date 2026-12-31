# Year-end 2026 mission — final evidence report

**Date:** 2026-12-31 · **Repository:** https://github.com/AdilShamim8/ARES · **Branch:** `feat/ares-2026-year-end-research-release` · **Baseline:** `main` at `30c39ea` (1,186 commits)

Everything below was measured in this session against the repository tree, the GitHub API, CI logs or a real browser. Nothing is inferred from the mission brief.

## 1. Baseline

| Item | Value |
|---|---|
| Starting branch / SHA | `main` / `30c39ea970017d97f94b99a66a56765b4088ec52` |
| Starting commit count on `main` | 1,186 |
| Owner contributions at start (GitHub GraphQL) | 11,880 all-time; 11,869 in calendar 2026 |
| Existing capabilities (verified from the tree) | 50 Academy lessons, 100 FDA lessons, 9 clinical modules, 6 labs, 34 project folders (31 with results), 11 skills, 5 evaluators, 5 workflows, 7 templates, 75 site pages |
| Baseline tests (local, this session) | 12/12 suites PASS; browser suite 78/78 PASS, 0 console errors |
| CI at baseline | last push green (2026-12-21); **scheduled link-check failed 2026-12-28** |
| Unpushed / uncommitted previous work | none (fresh clone; all branches merged; PRs #1–#3 merged) |

## 2. Recovery

There was no orphaned work. Five incomplete synchronisations were found and closed (`docs/audits/YE2026_RECOVERY_REPORT.md` §2): stale project counts on the live site (20/17) and in the README (26/23, 34/31); the Dec-28 link-check failure; stale statuses in the Day-2 register; stale CHANGELOG deployment claims. Root cause of the count disagreement: literal counts in a page generator plus hand-edited prose, with no derivation step — not branches, registrations or maturity labels.

Verified causes of earlier failures: the Dec-28 run failed on ten DOIs because doi.org's resolver reported "Backend is unhealthy" (all ten are registered at Crossref); one FDA link used a path that was never archived. During this mission CI failed once more on a connection timeout to a live host; both classes are now corroborated out-of-band without weakening 404s.

## 3. Implementation

| Area | What changed |
|---|---|
| Canonical registry | `research_academy/projects/registry.json` derived from the tree; 7-level maturity per project; `tests/test_registry.py` fails CI on any count drift; `scripts/sync_counts.py` rewrites the claims the gate checks |
| Site | Projects page fully generated from the registry (hero, category table, findings list from each experiment's own interpretation); homepage and README synced; a mobile + accessibility sweep of all 76 pages (26 pages fixed: unfocusable scrollable regions, unlabelled selects) |
| Reproducibility | Schema-2 manifests (`tools/ares_exp.py`); `tools/verify_reproduction.py` reruns every experiment from its own command; Lab 06 `--check` in CI; all runners emit `data_kind` |
| Defects repaired | P-005 did not reproduce (off-by-one indices, a runtime field hard-coded to 0.5, a reproduction command naming a nonexistent script); a generator that would have overwritten the catalog with 20 records; a 249-file library claim refuted by the repository's own changelog |
| CI | Link checker: retries, Crossref corroboration for doi.org outages, Wayback corroboration for timeouts; 15 force-tested verdict paths; secret scan (892 files, 0 findings); registry gate; mobile/a11y sweep; Lab 06 identity check |
| Evaluators (Workstream E) | All five rubrics open with a status statement (heuristic rubric; band language not validated; gate is a threshold, not a probability); predictive column headers relabelled; regression test enforces it |
| PeerRead claim (D-01) | "83.8%" was unqualified in four files with no reproduction artifacts; now labelled unreproduced and audited by P-035 |
| Documentation | README (badge, footer, architecture tree, counts, limitations, version table), CHANGELOG (v4.5, order, merge history), AGENT_INSTALL_PROTOCOL, CONTRIBUTING, Day-2 register, recovery report |

## 4. Research evidence

Eight new executed projects (two on real data). Every number below is from the committed `results.json`; every project has a matched reproduction record.

| Project | Question | Data | Baseline | Key measurement | Uncertainty |
|---|---|---|---|---|---|
| **P-035** | What does the claimed 83.8% ordering accuracy mean? | **Real**: PeerRead ICLR 2017, 427 submissions, commit `9bb3775`, SHA-256 recorded | random 50%; abstract/title length ~50% | mean reviewer recommendation orders accepted over rejected at **97.8%**; bag-of-words text model 58.7% (test only) | 95% bootstrap 97.5–98.1 (pools of 10) |
| **P-041** | What does a trial registry reveal? | **Real**: ClinicalTrials.gov API v2, 2,000 records, NCT IDs hashed | — | median enrollment 35 → 55 → 360 (Phase 1→3); ~43% of completed Phase 2–3 trials have results posted | descriptive; relevance-ordered sample, stated |
| P-036 | When is complete-case analysis honest? | synthetic | MCAR world | CC bias −0.40 under MAR, −0.64 under MNAR, 0% coverage; imputation unbiased under MAR but interval under-covers (82% even under MCAR) | 1,000 repetitions |
| P-037 | Regression to the mean | synthetic | random control (removes nothing) | worst 20% improve 0.98 sd at ρ=0.3 (theory 0.98); matched control removes it entirely | 1,000 repetitions |
| P-038 | Winner's curse | synthetic | no filter | true effect 0.2 at n=20 published 9% of the time as 0.64 (+218%) | 2,000 studies per cell |
| P-039 | Abstention and calibration | synthetic | calibrated confidence | same threshold, overconfident confidence: 2.6× the confident errors (26.9 vs 10.2 per 1,000) | 10,000 items |
| P-040 | Evaluation reliability | synthetic | faithful judge | position bias: first-listed wins 72% on ties (29% second); length-only change certified 72% | 4,000 pairs |
| P-042 | Temporal leakage | synthetic | random split | optimism gap 0.042 AUC with a time-proxying feature; −0.012 without | 12,000 patients |
| P-043 | Label noise and metrics | synthetic | clean labels | hiding 30% of positives: accuracy moves 1 point, F1/kappa fall a quarter; for a low-sensitivity model accuracy rises | 200 repetitions |

Negative and revised results, recorded as such: P-035's text baseline is weak (58.7%); P-038's funnel intercept is meaningless when the true effect is zero; P-041's Phase 4 does not follow the posting trend; P-043's pre-registered expectation (accuracy always rises) was wrong and was revised; P-037's first theory constant was wrong (cutoff instead of tail mean) and the simulation caught it. No project has been executed on a real model (HuggingFace rate-limited the workspace); the protocol for one is the top 2027 item below.

Reproduction: `python3 tools/verify_reproduction.py --all` (38 of 38 executed experiments matched at the last run; P-035 and P-041 refetch real data only if their git-ignored caches are absent).

## 5. Engineering validation

| Check | Result |
|---|---|
| Local suites at handover | validate_html, test_links (1,446 HTML links), test_registry, test_academy, test_frontier, test_expansion, test_evaluators, test_link_checker (15 cases), scan_secrets (0 findings), lab checks 01–06 — all PASS |
| Browser suite | 78/78 PASS, 0 console errors (after the markup changes) |
| Mobile + accessibility sweep | 76/76 pages: 0 horizontal overflow at 375 px, 0 axe WCAG 2A/AA violations (from 26 failing pages) |
| CI on `main` after PR #4 merge (`26eded7`) | Pages deployment **success**; `tests` workflow was still running at the time of writing |
| CI on the release branch | the run at `d661dd2` **failed** (timeout to physionet.org) — fixed in the following commit; subsequent runs were in progress at the time of writing |
| Deployed site (real browser, this session) | homepage facts row "41 documented · 38 executed", 41 project rows, 0 overflow, 0 console errors at 1280 px and 375 px |

## 6. GitHub delivery

| Item | Value |
|---|---|
| Commits created this mission | 27 on `feat/ares-2026-year-end-research-release` (22 merged into `main` by the owner as PR #4, merge commit `26eded7`; 5 in the follow-up PR #5 including this report) |
| Previous commits recovered | 0 (none existed) |
| Author identity on every commit | `AdilShamim8 <157037615+AdilShamim8@users.noreply.github.com>` |
| `main` after PR #4 | 1,209 commits (1,186 + 22 + 1 merge) |
| Owner contributions after the merge (GraphQL) | **11,904** all-time (11,893 in 2026) — up 24 from the 11,880 baseline |
| Milestone status | **20,000 not reached**: ~8,100 contributions remain. The mission's ~200-commit target was set against an 8,100 gap it could not close; 27 substantive commits were justified by the verified backlog and no others were manufactured. |

## 7. 2027 handover

**Remaining critical gaps**

1. No experiment runs on a real model. Protocol to write: pin an openly licensed small model by revision, a held-out prompt set, a compute budget, a deterministic baseline, and separate development from held-out evaluation; if the workspace cannot reach a model hub, keep the protocol marked unexecuted.
2. 60 of the 100 planned projects remain unbuilt; the catalog's nine categories have targets but P-044 onward have no records.
3. The deployed-site CI run for `26eded7` and the branch runs after the timeout fix should be confirmed green (they were in progress at handover); the scheduled weekly link-check should be watched for one more cycle.
4. The token used for this mission was transmitted in plaintext in the mission brief and should be revoked and replaced now that the work is pushed.

**Three highest-value research directions**

1. *Real-model evaluation with held-out discipline* — abstention and calibration of a pinned small model, extending P-039 from simulation to measurement.
2. *Evaluator validity* — the five rubrics now say they are unvalidated; the next step is an empirical study of rubric score versus outcome on a labelled set (the repository's `evaluators/cases/case_bank.json` is a seed).
3. *Registry and real-world evidence methods* — extend P-041 from description to method: enrollment reporting bias, results-reporting predictors, and the estimand questions the FDA lessons teach.

**Recommended next experiment:** P-044 — "Abstention in a pinned small language model on answerable and unanswerable questions", following the protocol in item 1.

**Exact continuation instructions**

```bash
git clone https://github.com/AdilShamim8/ARES.git && cd ARES
git checkout -b feat/ares-2027-q1 origin/main
python3 scripts/audit_counts.py && python3 tests/test_registry.py      # clean baseline
# new experiment:
#   1. write scripts/run_p044.py using tools/ares_exp.write_manifest
#   2. python3 scripts/register_project.py --num 44 --title "..." --cat research-agents-evals ...
#      (runs registry -> page -> count-sync -> gate)
#   3. python3 tools/verify_reproduction.py P-044
#   4. write projects/project-044/README.md; commit; push; open a PR against main
```
