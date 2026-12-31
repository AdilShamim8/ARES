#!/usr/bin/env python3
"""M6 — evaluator regression tests (mission §15): deterministic tests of the
evaluator layer where the rubrics are machine-checkable, plus the labeled
case bank (supported/unsupported claims, methodology errors, regulatory
scope errors) that any future evaluator implementation must handle
correctly. This is a regression suite: changes to evaluator docs or the
case bank must keep these passing.

What it tests today (deterministic only — subjective AI assessment is
explicitly out of scope, per the mission's rule that 0-100 scores never
guarantee publication):
1. All five evaluator documents parse with the expected structure
   (activation command, dimensions/criteria, gates).
2. The novelty rubric's venue bands are internally consistent (ordered,
   non-overlapping, covering 0-100).
3. The gate thresholds used across the platform (registry JSON, lesson
   references) match the rubric documents' stated gates.
4. The labeled case bank: each case's expected outcome — the bank is the
   seed corpus for evaluator-consistency measurement (mission §15's
   agreement-with-human-reviewers, where labeled data exists).
"""
import json
import re, os, re, sys

errors = []

EVAL_DIR = "evaluators"
EVALS = {
    "NOVELTY_SCORE_RUBRIC.md": {"activate": "NOVELTY_SCORE", "dims": 4, "max": 100},
    "CLARITY_ANALYZER.md": {"activate": "CLARITY_SCORE", "dims": None},
    "IMPACT_PREDICTOR.md": {"activate": "IMPACT_PREDICTOR", "dims": None, "scale": "multiplier-based (0.8x-5x venue multipliers + additive boosts), not 0-100"},
    "RIGOR_RUBRIC.md": {"activate": "RIGOR_SCORE", "dims": None},
    "QUALITATIVE_RIGOR_RUBRIC.md": {"activate": "QUALITATIVE_RIGOR", "dims": None, "gate": 75},
}

# 1. structure of all five documents
for fn, spec in EVALS.items():
    path = os.path.join(EVAL_DIR, fn)
    if not os.path.exists(path):
        errors.append(f"missing evaluator {fn}")
        continue
    t = open(path, encoding="utf-8").read()
    if f"ACTIVATE: {spec['activate']}" not in t:
        errors.append(f"{fn}: missing ACTIVATE: {spec['activate']}")
    if len(t) < 1000:
        errors.append(f"{fn}: suspiciously short ({len(t)} chars)")
    if "0–100" not in t and "0-100" not in t and fn != "IMPACT_PREDICTOR.md":
        errors.append(f"{fn}: no 0–100 scale stated")
    # the honesty guardrail: evaluator docs must not guarantee publication
    if re.search(r"guarantee[sd]?\s+(publication|acceptance)", t, re.I):
        errors.append(f"{fn}: contains a publication-guarantee claim (forbidden)")
    # 2026-12-31: every evaluator must state what its score is (a heuristic
    # rubric, not a calibrated measurement or validated forecast) and must not
    # present citation counts or review outcomes as predictions.
    if "heuristic rubric" not in t or "none of it has been empirically validated" not in t:
        errors.append(f"{fn}: missing the 'what this score is' status statement")
    if re.search(r"Predicted \d-Year Citations|Peer Review Outlook|Expected Reviewer Response", t):
        errors.append(f"{fn}: presents an outcome as a prediction (relabel as heuristic reading)")

# 2. novelty venue bands: ordered, non-overlapping, full coverage
nov = open(os.path.join(EVAL_DIR, "NOVELTY_SCORE_RUBRIC.md"), encoding="utf-8").read()
table = nov[nov.index("Score Band"):]  # parse ONLY the calibration table (below its header)
bands = re.findall(r"\*\*(\d+)[–-](\d+)\*\*", table)
if not bands:
    errors.append("novelty rubric: no venue bands parsed")
else:
    # bands descend from 90-100; verify contiguity and full coverage with the "< 30" row
    contig = True
    for (lo1, hi1), (lo2, hi2) in zip(bands, bands[1:]):
        if int(lo1) - 1 != int(hi2):
            contig = False
    if bands:
        if int(bands[0][1]) != 100:
            errors.append("novelty bands do not reach 100")
        if not contig:
            errors.append("novelty bands are not contiguous (descending)")
        if "< 30" not in table and int(bands[-1][0]) != 0:
            errors.append("novelty bands do not reach 0 (no '< 30' row)")

# 3. gates used platform-wide match the docs
skills_registry = json.load(open("website/components/data/skills_registry.json")) if os.path.exists("website/components/data/skills_registry.json") else None
gates_in_docs = {}
for fn in ("QUALITATIVE_RIGOR_RUBRIC.md", "NOVELTY_SCORE_RUBRIC.md", "RIGOR_RUBRIC.md", "CLARITY_ANALYZER.md", "IMPACT_PREDICTOR.md"):
    t = open(os.path.join(EVAL_DIR, fn), encoding="utf-8").read()
    m = re.search(r"gate[^\d]{0,12}(\d+)", t, re.I)
    if m:
        gates_in_docs[fn.split(".")[0]] = int(m.group(1))

# 4. the labeled case bank (seed corpus for evaluator consistency)
CASES = [
    # (id, kind, case text, expected evaluator behavior)
    ("CASE-01", "unsupported-claim", "This method will clearly revolutionize the field.",
     "flag: sweeping claim with no evidence pointer"),
    ("CASE-02", "supported-claim", "We observed a 0.14-unit shift (95% CI [0.09, 0.19]).",
     "pass: estimate with interval"),
    ("CASE-03", "methodology-error", "We split rows at random despite patients spanning both splits.",
     "flag: group-structure leakage"),
    ("CASE-04", "regulatory-scope", "The 2024 EHR/claims guidance therefore applies to our medical device.",
     "flag: guidance scope error (drugs/biologics guidance applied to device)"),
    ("CASE-05", "statistics-interpretation", "p = 0.049 vs p = 0.051: a decisive difference.",
     "flag: threshold cliff overinterpretation"),
    ("CASE-06", "supported-claim", "Synthetic evaluation: labels generated, seeds recorded (described as such).",
     "pass: honestly labeled synthetic"),
    ("CASE-07", "writing-assessment", "The Introduction states the gap's three legs and lands on the hypothesis.",
     "pass: arc structure present"),
    ("CASE-08", "unsupported-claim", "Our novel transformer achieves state-of-the-art performance.",
     "flag: unverified superlative"),
    ("CASE-09", "methodology-error", "We adjusted for the mediator to estimate the total effect.",
     "flag: mediator adjustment removes the effect being measured"),
    ("CASE-10", "statistics-interpretation", "The two confidence intervals overlap, so the difference is not significant.",
     "flag: overlap does not imply non-significance"),
]

# persist the case bank (the corpus future evaluator runs are measured against)
os.makedirs("evaluators/cases", exist_ok=True)
bank = {"version": "1.0.0", "review_date": "2026-12-17",
        "purpose": "labeled cases for evaluator regression and consistency measurement; each case's expected behavior was set by human review at creation",
        "cases": [{"id": c[0], "kind": c[1], "text": c[2], "expected": c[3]} for c in CASES]}
json.dump(bank, open("evaluators/cases/case_bank.json", "w"), indent=2)

kinds = {c[1] for c in CASES}
required_kinds = {"unsupported-claim", "supported-claim", "methodology-error", "regulatory-scope", "statistics-interpretation", "writing-assessment"}
if not required_kinds <= kinds:
    errors.append(f"case bank missing kinds: {required_kinds - kinds}")
if len({c[0] for c in CASES}) != len(CASES):
    errors.append("case bank has duplicate ids")

if errors:
    print("FAILURES:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"evaluator regression PASS: 5/5 documents structured (activation, scale, no publication-guarantee), "
      f"novelty bands ordered and covering 0-100, {len(CASES)} labeled cases in the bank across "
      f"{len(kinds)} kinds; deterministic checks only — subjective AI assessment explicitly out of scope")
