# Project 001 — Research question development

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p001.py` (deterministic).

## The question

How do you turn curiosity into a question whose answer changes what someone does?

## Learning objectives

1. Apply the question anatomy (testable verb / comparison / population / outcome measure) as an instrument.
2. Calibrate the instrument against a bank of good and weak questions — instrument verification, not just use.
3. Internalize the boundaries: what a regex checker can and cannot see about a question.

## The executed results (2026-12-17)

The deterministic checker scores 8 candidate questions (bank spans well-formed, vague, unbounded, non-empirical, missing-population):

| Question (short) | Expected | Score |
|---|---|---|
| spaced practice vs massed (adult learners) | well-formed | **4/4** |
| role of AI in society | vague | 1/4 |
| Is mindfulness good? | vague | 1/4 |
| exercise therapy vs usual care (chronic pain) | well-formed | **4/4** |
| climate change and everything | unbounded | 1/4 |
| ML vs standard tools (readmission) | well-formed | **4/4** |
| Why is science important? | non-empirical | 1/4 |
| intervention improves outcomes? | missing-population | 1/4 |

**Instrument calibration: PASS** — every well-formed question scores 4/4; every weak form is caught at 1/4.

## Interpretation

The instrument turns the Day-1/Day-17 anatomy into a measurable first gate. The run's own honesty note: the first two drafts of the population check were too narrow (missing "adult learners" as an adjective-chain, and "Do patients…" as a subject-noun form) — the calibration run caught both, and the fix was the pattern, not the questions. The boundary stated plainly: a regex checker sees form, not meaning — it is the first gate for the learner's own judgment, never a replacement for it.

## Limitations

Regex instrument — shallow parsing by design; 8-question bank (larger-bank calibration is the extension); English-only patterns; deterministic (no seed dependence).

## Extension exercises

1. Calibrate on a 50-question bank with borderline cases; report the instrument's confusion matrix.
2. Add a fifth check: effect-magnitude language ("how much", "to what extent") vs open "does".
3. Write the human-judgment rubric the regex cannot implement — where do they disagree?

## References

- Academy Days 1, 16–17 (repository) — the anatomy the instrument implements.
- P-002 (repository) — the hypothesis this question feeds.
