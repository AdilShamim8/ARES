# Qualitative Rigor Rubric — 0-100 evaluator

> **What this score is — and is not.** This document is a **heuristic rubric**: weighted dimensions with anchored descriptors, applied as a judgment (by a person, or by a language model reading the manuscript). It is a structured way to ask consistent questions, not a calibrated measurement. The band-to-outcome language below (venue fit, reviewer response, citation ranges) is the rubric authors' heuristic reading — **none of it has been empirically validated** against editorial decisions or citations, and the numeric gate is a chosen decision threshold, not an acceptance probability. Two rubrics applied by the same model to the same paper can disagree substantially (see project P-033 on evaluator agreement); treat a score as the start of a review, never as its conclusion. Recorded 2026-12-31.


> ARES evaluator #5 · gate: **≥ 75/100** for qualitative or mixed-methods
> manuscripts · activation: `ACTIVATE: QUALITATIVE_RIGOR`
>
> Companion to `evaluators/RIGOR_RUBRIC.md` (quantitative studies). This
> rubric applies when the manuscript's primary or secondary strand is
> interview-, focus-group-, observation-, or document-based qualitative
> analysis. Every dimension is anchored to a verified primary source; the
> anchors are in each section and the full list at the end.

## When to run this instead of / alongside RIGOR_RUBRIC

| Manuscript | Run |
|:---|:---|
| Pure qualitative (interviews, focus groups, observation) | This rubric only |
| Mixed-methods with a qualitative strand | This rubric for the qual strand + `RIGOR_RUBRIC.md` for the quant strand; report both, gate on the lower |
| Quantitative only | `RIGOR_RUBRIC.md` only |

## The five weighted dimensions

### 1. Sampling justification & saturation discipline (25%)

Score against module 2's verified frameworks:

| Score | Evidence |
|:---:|:---|
| 23-25 | Sampling strategy named (Patton/Palinkas taxonomy) AND size justified by saturation (typed: code vs meaning — Guest 2006; Hennink 2017) or information power (Malterud 2016), with the stopping rule stated and the numbers shown |
| 18-22 | Strategy + a real saturation/information-power claim, but the type or evidence is thin |
| 12-17 | Strategy named; justification is a bare N with a one-line appeal to "saturation" |
| 5-11 | N reported with no justification logic |
| 0-4 | No sampling rationale locatable |

### 2. Instrument & conduct discipline (20%)

The guide and the conversation (modules 1, 3, 4):

- Guide development reported with pilot + iterations (Kallio 2016) — COREQ items 17-18
- Question craft auditable (open, neutral, single-construct; probe bank)
- Interviewer effects addressed: reflexivity, relationship disclosure (COREQ items 2-5, 31)
- Transcription convention stated (verbatim level, who, software; AI use disclosed per module 7)

| Score | Evidence |
|:---:|:---|
| 18-20 | All four bullets locatable in the manuscript |
| 13-17 | Three of four; the missing one named |
| 8-12 | Guide mentioned but pilot/reflexivity absent |
| 0-7 | "Semi-structured interviews were conducted" and nothing more |

### 3. Analytic process & audit trail (25%)

The codebook path (module 5; Nowell 2017):

| Score | Evidence |
|:---:|:---|
| 23-25 | Named tradition + version (Braun & Clarke 2006/2021 for TA; Charmaz 2014 for GT) · phases in order with artifacts · codebook supplied · coder interrogation described with resolution process · negative-case analysis present |
| 18-22 | Tradition + phases + codebook; negative cases thin or coder role vague |
| 12-17 | Tradition named; "themes were identified" level of detail |
| 5-11 | Analysis described in one sentence |
| 0-4 | No analytic description |

### 4. Trustworthiness evidence (15%)

The four-criteria contract (module 10; Guba & Lincoln 1985):

| Score | Evidence |
|:---:|:---|
| 14-15 | All four criteria (credibility, transferability, dependability, confirmability) each with ≥1 named technique AND a locatable artifact (member-checking log, audit trail, thick description section) |
| 10-13 | Criteria named with techniques, but no artifacts |
| 6-9 | "Trustworthiness was ensured" boilerplate |
| 0-5 | Absent |

### 5. Reporting completeness & data provenance (15%)

COREQ/SRQR + data statement (modules 8, 9, 11):

| Score | Evidence |
|:---:|:---|
| 14-15 | COREQ 32-item (interview/FG designs) or SRQR 21-item (other designs) table attached, every item located; data-sharing statement consent-specific; AI use disclosed wherever present |
| 10-13 | Checklist followed in spirit; several items unlocatable |
| 6-9 | "We followed COREQ" with no table |
| 0-5 | Neither checklist referenced |

## Scoring protocol

1. Read the methods + findings + supplements once, cold.
2. Score each dimension independently; record the evidence line for each
   score (no evidence — no points, per the Quality Fortress rule).
3. Weighted total = Σ dimension score (each already scaled to its weight:
   the table maxima sum to 100).
4. Gate: **< 75** → do not submit; the priority fix list below names the
   cheapest points.
5. Log the completed rubric with the submission (reviewers respond well to
   self-audit transparency).

## The priority fix list (cheapest points first)

1. **Attach the completed COREQ/SRQR table** (dimension 5: up to +9 in an
   hour — it is mostly assembly).
2. **Type the saturation claim** (dimension 1: code vs meaning, one
   sentence — Hennink 2017).
3. **Supply the codebook as a supplement** (dimension 3: it exists already
   if analysis was real).
4. **Write the reflexivity paragraph** (dimension 2/4: position +
   management, two paragraphs).
5. **State the transcription convention** (dimension 2: five decisions,
   module 3's list).

## Interpretation bands

| Total | Verdict |
|:---:|:---|
| 90-100 | Benchmark qualitative reporting — publishable at any qual-friendly venue |
| 75-89 | Submittable; fix the named thin dimensions in revision |
| 60-74 | Not submittable to selective venues; run the priority list and rescore |
| < 60 | Redesign the *reporting* first; the study behind it may be fine |

## Verified sources (re-checked December 2026)

Every anchor used above, with resolution status (all 302 via doi.org unless
noted):

- Guest, Bunce & Johnson 2006 — 10.1177/1525822X05279903 (Field Methods 18(1):59-82; code saturation at 12)
- Hennink, Kaiser & Marconi 2017 — 10.1177/1049732316665344 (QHR 27(5):591-608; code 9, meaning 16-24)
- Malterud, Siersma & Guassora 2016 — 10.1177/1049732315617444 (QHR 26(13):1753-1760; five information-power dimensions)
- Palinkas et al. 2014 — 10.1007/s10488-013-0528-y (APMH 42(5):533-544; sampling taxonomy)
- Kallio et al. 2016 — 10.1111/jan.13031 (JAN 72(12):2954-2965; guide framework)
- Braun & Clarke 2006 — 10.1191/1478088706qp063oa (QRP 3(2):77-101; six phases)
- Nowell et al. 2017 — 10.1177/1609406917733847 (IJQM 16(1); phase-criterion mapping)
- Tong, Sainsbury & Craig 2007 — 10.1093/intqhc/mzm042 (COREQ 32 items)
- O'Brien et al. 2014 — 10.1097/ACM.0000000000000388 (SRQR 21 items; Academic Medicine 89(9):1245-1251)
- Charmaz 2014 — *Constructing Grounded Theory* 2nd ed., SAGE (GT version anchor)
- Guba & Lincoln 1985 — *Naturalistic Inquiry*, SAGE (trustworthiness criteria)
- Krueger & Casey 2015 — *Focus Groups* 5th ed., SAGE, ISBN 978-1-4833-6524-4 (group discipline)
- Kvale & Brinkmann 2015 — *InterViews* 2nd ed., SAGE (seven stages)
