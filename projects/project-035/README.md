# P-035 — Benchmark claim audit: what does "83.8%" order against?

**Status:** executed on **real data** (maturity 5 of 7 — the first ARES project at this level) · **Level:** intermediate · **Duration:** ~2 h · **Category:** research-agents-evals

## Research question

Skill 06 (Quality Fortress) reports that its relative-rank engine achieved **83.8% pairwise ordering accuracy** on "100 sampled ICLR 2017 pools" of the PeerRead corpus. The repository stores no engine code, no pool definition, no split and no predictions for that number. *What does the task itself look like — how well do trivial baselines order accepted papers above rejected ones on the same corpus — and what can the 83.8% figure therefore mean?*

## Hypothesis (falsifiable)

**H1.** A deterministic heuristic that reads only the reviewers' numeric recommendation scores will order accepted over rejected ICLR 2017 submissions with pairwise accuracy at or above 83.8% in sampled pools. If H1 holds, the headline figure is uninformative about the engine: it does not exceed a one-line baseline.

**H2.** Surface text features that need no reviewer (abstract length, title length) will be at or below the 50% random baseline.

## Scientific background

PeerRead (Kang et al., NAACL 2018, [arXiv:1804.09635](https://arxiv.org/abs/1804.09635)) is a public corpus of 14,784 paper drafts with 10.7K expert reviews. Its ICLR 2017 portion carries the committee's accept/reject decision for each submission alongside the reviewers' numeric scores. A "pairwise ordering accuracy" of an engine is the fraction of accepted–rejected pairs in which the engine scores the accepted paper higher. Such a number is only meaningful against (a) a random-ordering baseline and (b) the cheapest deterministic baseline on the same task — the discipline that Skill 03 (Methodology Architect) demands of any result.

## Data (real; pinned; not redistributed)

| Property | Value |
|---|---|
| Source | `github.com/allenai/peerread`, `data/iclr_2017/{train,dev,test}/reviews/*.json` |
| Pinned commit | `9bb37751781a900cee9e74ec3105997732c8e8e5` |
| Content hash (SHA-256 over path + bytes of all files) | `f0744c93db2b62b9caf9e9c464111c84c228c91d162ad40976b910e82e09ba1f` |
| Papers | 427 (train 349 · dev 40 · test 38); 172 accepted (40.3%) |
| Licence | the source repository has no licence file — ARES fetches the data at run time and never redistributes it |

Every paper has at least one scored review. The recorded `dataset` block in `results.json` is produced by `scripts/fetch_peerread_iclr2017.py`; a rerun over different bytes would change the hash and fail the reproduction check.

## Baselines

| Baseline | What it reads | Fitted? |
|---|---|---|
| mean reviewer recommendation | the reviewers' 1–10 scores | no |
| mean reviewer confidence | the reviewers' 1–5 confidence | no |
| number of scored reviews | review count | no |
| abstract length | abstract word count | no |
| title length | title word count | no |
| hashed bag-of-words logistic regression | title + abstract tokens | yes — on the **train** split, selected on **dev**, evaluated on **test** only |
| random ordering | nothing | no — 50% by construction |

## Protocol (declared before execution)

Pools of size *k* ∈ {5, 10, 20} are sampled without replacement; 100 pools per round, 10 seed rounds. Every accepted–rejected pair inside a pool is scored; a tie earns 0.5. Pool accuracies are averaged; 95% intervals are bootstrap percentiles over pools (2,000 resamples). The deterministic baselines involve no fitting and are evaluated on all 427 papers; the learned baseline never sees dev or test papers during training. Seeds: 3535 (+ round index). The design is recorded in `results.json` under `declared_design`, with a `config_sha256`.

## Results (from `results.json`, recorded 2026-12-31)

Pairwise accuracy, by pool size:

| Baseline | k = 5 | k = 10 | 95% interval (k = 10) | k = 20 |
|---|---:|---:|---:|---:|
| **mean reviewer recommendation** | 97.7% | **97.8%** | 97.5–98.1% | 97.6% |
| mean reviewer confidence | 48.8% | 48.2% | 47.0–49.3% | 49.6% |
| number of scored reviews | 50.2% | 49.7% | 49.1–50.3% | 49.6% |
| abstract length | 48.5% | 49.7% | 48.3–51.0% | 48.7% |
| title length | 43.6% | **42.3%** | 41.2–43.6% | 42.3% |
| random ordering | 50% | 50% | — | 50% |
| bag-of-words logistic regression (test split only) | 59.6% | **58.7%** | 57.5–60.0% | — |

Over all 43,860 accepted–rejected pairs (one pool containing every paper), the recommendation heuristic strictly misorders 677 and ties 727 (1.7%): global accuracy **97.6%** (independently recomputed from the raw JSON with plain Python).

- **H1 holds.** The one-line reviewer-score heuristic reaches 97.8% — far above the claimed 83.8%.
- **H2 holds, with a twist.** Abstract length is at chance; title length is *below* chance — longer titles are associated with rejection at ICLR 2017 (42.3%, interval excluding 50%).
- The learned text baseline (58.7% on test pools) is above chance but weak: acceptance is mostly not predictable from title and abstract with a linear bag-of-words model.

## Interpretation

The 83.8% figure cannot be read as evidence of a strong ranking engine: on the same corpus it sits **below** a heuristic that reads one number per paper. This does not show the engine is *bad* — it may have been forbidden from using reviewer scores, which would make the comparison unfair to it — but it does show the figure is uninterpretable as stated, because the claim records neither its pool definition nor what information the engine was allowed to see. A benchmark number without a baseline is a measurement without a reference.

## Error analysis

The 677 strictly misordered pairs cluster on a handful of rejected papers (ids 534, 523, 507, 602, 629 appear most often): submissions with high reviewer scores that the committee nevertheless rejected. These are exactly the cases where the decision was not mechanical — and the only cases where an engine reading anything other than the scores could add value. A proper evaluation of such an engine would be restricted to this subset.

## Limitations

1. The 83.8% figure is audited, not reproduced: the engine is not in this repository. The comparison is between the claim and baselines on the same corpus.
2. Reviewer recommendation is the committee's own input, so its 97.8% measures how mechanical the ICLR 2017 decisions were, not paper quality.
3. The learned baseline uses title and abstract only; its test set is 38 papers, and the bootstrap over pools reuses those papers, so its interval understates true uncertainty.
4. Pool accuracies depend on *k* and class composition; the three columns are not interchangeable.
5. One conference, one year: nothing here generalises to other venues without repeating the audit.

## Reproduction

```bash
python3 scripts/fetch_peerread_iclr2017.py   # sparse checkout pinned to one commit; ~11 MB
python3 scripts/run_p035.py                  # ~5 s, NumPy only, deterministic
python3 tools/verify_reproduction.py P-035   # reruns and compares the reproducible view
```

## Learning exercise

Run `scripts/run_p035.py`, then change one thing in the protocol — the pool size, or which reviews count (include meta-reviews, or weight by confidence) — and predict *before running* whether the recommendation heuristic's accuracy will rise or fall. Explain the direction of the change in terms of ties and composition.

## Mastery assessment

1. Why does the random-ordering baseline equal exactly 50% here, and what assumption makes that true?
2. The learned baseline is evaluated on 998 pools but only 38 distinct papers. Why does the narrow interval mislead?
3. You are given a new engine that scores 90% on this task. State two questions you must ask before concluding it is better than the heuristic.
4. (H2 twist) Give one plausible mechanism for longer titles associating with rejection, and a check that could falsify it.

<details><summary>Answer notes</summary>

1. Ties earn 0.5 and every pair is equally likely to be ordered either way under random scoring; the assumption is that the pool contains at least one accepted and one rejected paper (pools without both are skipped).
2. The bootstrap resamples pools, but every pool draws from the same 38 papers, so resamples are not independent; the interval reflects pool composition noise, not sampling noise over papers.
3. What information was the engine allowed to see (reviewer scores or not)? How were pools and splits defined, and was the engine tuned on the evaluation pools?
4. E.g. longer titles may signal narrow or incremental work; falsify by checking whether the association holds within each track or after controlling for the mean recommendation.

</details>

## References

- Kang, D., Ammar, N., Dalvi, B., van Zaanen, M., Schwartz, R., et al. (2018). *A Dataset of Peer Reviews (PeerRead): Collection, Insights and NLP Applications.* NAACL 2018. arXiv:1804.09635.
- The audited claim: `skills/06_quality_fortress/expert_paper_reviewer.md` § 5 and `skills/06_quality_fortress/SKILL.md`.
