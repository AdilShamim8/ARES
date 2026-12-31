# P-041 — Registry audit on real data: phases, enrollment and results reporting in ClinicalTrials.gov

**Status:** executed on **real data** (maturity 5 of 7) · **Level:** beginner · **Duration:** ~2 h · **Category:** clinical-biostatistics

## Research question

What does a trial registry reveal about the shape of the clinical evidence pipeline — and about where accountability ends?

## Hypothesis (falsifiable)

**H1.** Median enrollment rises monotonically from Phase 1 through Phase 3. **H2.** Among completed trials, the fraction with results posted is higher for later-phase than for early-phase trials.

## Background

ClinicalTrials.gov is the U.S. registry of record (FDAAA 801 requires results posting for certain applicable trials). Registry fields are entered by sponsors. Registry-based descriptive studies (e.g., of phase distribution and reporting) are a standard real-world-data exercise — and a first lesson in why "registry" and "random sample" are different things.

## Data (real; public; cached and hashed)

| Property | Value |
|---|---|
| Source | ClinicalTrials.gov API v2, `query.cond=breast cancer`, `AREA[StudyType]INTERVENTIONAL` |
| Sample | first 2,000 records in the registry's default (relevance) order — **not a random sample** |
| Retrieval date | recorded in `results.json` (`dataset.retrieved`) |
| Sample identity | SHA-256 over the sorted NCT IDs, recorded in `results.json` |
| Access | public U.S. government registry data (NLM); the cache is git-ignored |

## Protocol (declared before execution)

Phase is the maximum phase listed (combination phases collapse to the later one). Enrollment is the registry's count, with its own `ACTUAL`/`ESTIMATED` label. Results posting = presence of a results-first-posted date among trials whose overall status is `COMPLETED`. Analysis is deterministic on the cached records; reruns reproduce the committed manifest.

## Results (from `results.json`, recorded 2026-12-31)

| Max phase | Trials | Share | Median enrollment | Completed | Completed with results posted |
|---|---:|---:|---:|---:|---:|
| Early Phase 1 | 34 | 1.7% | 20 | — | 25.0% |
| Phase 1 | 252 | 12.6% | 35 | — | 18.9% |
| Phase 2 | 659 | 33.0% | 55 | — | 43.2% |
| Phase 3 | 240 | 12.0% | **360** | — | 42.9% |
| Phase 4 | 50 | 2.5% | 100 | — | 17.6% |
| Not applicable | 765 | 38.3% | 77 | — | 16.6% |

H1 holds (20 → 35 → 55 → 360). H2 holds in part: Phase 2 and 3 trials post results at about 43%, more than double the Phase 1 rate, but Phase 4 does not follow (17.6%). The largest group carries no phase at all.

## Interpretation

The registry shows the pipeline's shape — many small early trials, few large confirmatory ones — and its accountability gap: a completed Phase 3 trial has roughly a coin-flip chance of showing results in the registry. "Registered" and "reported" are different verbs.

## Error analysis and limitations

- Relevance-ordered, not random; shares describe this slice of the registry, not breast-cancer research as a whole.
- Sponsor-entered fields, unverified; posting in the registry is not publication and says nothing about quality.
- Trials may be too recent to be required to post; status "completed" without a date comparison overstates the gap for recent trials.
- The registry changes daily; the recorded hash identifies the exact sample analysed.

## Reproduction

```bash
python3 scripts/run_p041.py                  # uses the cache; refetch if the cache is absent (~1 min)
python3 tools/verify_reproduction.py P-041
```

## Learning exercise

Replace the query with a condition of your choice and predict whether the Phase 3 share will be larger or smaller than 12% before running.

## Mastery assessment

1. Why can the phase shares above not be reported as "the distribution of breast-cancer trials"?
2. What does "completed with no results posted" measure, and what does it not measure?
3. Which registry field distinguishes an actual from a planned enrollment, and why does that matter for a registry-based sample-size analysis?

<details><summary>Answer notes</summary>

1. The sample is the first 2,000 records in relevance order, which over-represents whatever the ranking favours; a random or full enumeration is needed for population shares.
2. It measures the absence of results in this registry; it does not measure publication elsewhere, quality, or (for recent trials) a legal violation.
3. `enrollmentInfo.type` (ACTUAL vs ESTIMATED); mixing planned with achieved counts biases any enrollment statistic.

</details>

## References

- U.S. National Library of Medicine. ClinicalTrials.gov API v2 — https://clinicaltrials.gov/data-api/api
- FDAAA 801 and the Final Rule on Clinical Trials Registration and Results Information Submission (42 CFR Part 11) — see the repository's FDA lessons on registration and results reporting.
