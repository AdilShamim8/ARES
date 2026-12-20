# Project 025 — Dataset contamination detection

**Status: executed and verified (2026-12-20).** Results in `results.json`; reproduction: `python3 scripts/run_p025.py` (seed 2525).

## The question

Can train–test leakage be detected from the data's own geometry — without knowing which items are contaminated?

## The executed results (2026-12-20)

Synthetic world (1,500 train; 800 test of which 200 are near-duplicates of train rows, perturbation 0.08; ground truth known by construction). Nearest-neighbor distance detector, threshold calibrated from held-out train self-distances (5th percentile):

| Metric | Value |
|---|---|
| Mean NN-distance — contaminated | **0.358** |
| Mean NN-distance — clean | **1.428** (4.0× separation) |
| Detection precision | **0.917** |
| Detection recall | **1.000** (200/200) |
| False positives | 18 / 600 clean |

## Interpretation

Contaminated items sit 4.0× closer to the training set than clean items — contamination leaves *geometric fingerprints*: a near-duplicate's nearest-neighbor distance collapses. The method's honesty: the threshold is calibrated from the data's own self-distance distribution (no oracle), and the run's own calibration note is recorded — the first threshold choice (80th percentile) achieved recall 1.0 at precision 0.292, because same-cluster clean items are legitimately close; the correct calibration direction (5th percentile — contaminated items are *closer* than nearly all clean neighbors) took precision to 0.917. The corollary for real benchmarks: run both the distance probe and string-level overlap (n-gram) checks; an accuracy audit cannot see leakage at all.

## Limitations

Synthetic vector world (real text needs embeddings plus n-gram overlap both); near-duplicates at one perturbation scale; the string-level exact-duplicate detector is the companion extension for text corpora.

## Extension exercises

1. Sweep the perturbation scale (0.02 → 0.5): where does recall break?
2. Add paraphrase-style contamination (topic-preserving, distance-preserving) — which detector catches it?
3. Implement the n-gram overlap detector and combine with the distance probe.

## References

- Lab 06 (repository) — the executed leakage experiment this project complements.
- P-023 (repository) — the shortcut lesson: contamination is one of its sources.
- P-004 (repository) — the dataset audit that would flag this before training.
