# FDA Curriculum Audit — 2026-12-17

**Scope:** all 100 lessons in `research_paper_writing/10_FDA_REGULATORY/`, read individually (titles + schema + sources sampled in depth; every file's structure grep-verified).

## A. What the library IS (verified)

A disciplined, beginner-first regulatory reference: every lesson = **concept → "in your paper" → "sources & where to verify"**, with a per-lesson verification footer ("Verified 11 December 2026"). The voice is research-writing-oriented: each lesson ends by telling the author where the fact belongs in a manuscript.

**Structural integrity (grep-verified, 100/100):** all lessons carry `## In your paper` and `## Sources & where to verify`; all carry verification footers. Numbering is contiguous 01–100.

## B. Actual topic map (from the lesson titles themselves — the audit's primary evidence)

| Actual range | Topic block | Notes against the mission's preliminary map |
|---|---|---|
| 01–08 | FDA organization: centers (CDER, CBER, CDRH, foods, CVM/CTP, OCE/OII) | mission said 01–37 foundations ✓ |
| 09–18 | Statute & regulation: FD&C Act, PHS Act, 21 CFR (Parts 11, 50, 56, 58, 312, 314, 601, 812), ClinicalTrials.gov | ✓ within 01–37 |
| 19–36 | Development pipeline: preclinical→Phase 4, NDA/BLA/ANDA, expedited programs, user-fee acts, REMS | ✓ within 01–37 |
| 37–50 | RWD/RWE: Cures Act, 2018 framework, guidance set (2023 umbrella, 2024 EHR/claims, 2025 device RWE), ICH M14, RWE in practice | mission said 38–50; **actually starts at 37** |
| 50–54 | Provenance & de-identification: HIPAA Safe Harbor, Expert Determination, DUAs, access tiers | mission said 51–66 datasets; **provenance/privacy actually starts at 50** |
| 55–69 | Dataset lessons: ClinicalTrials.gov, openFDA/FAERS, MAUDE, CDC, ResDAC, HCUP, SEER, MIMIC/PhysioNet, UK Biobank, UKDS, dbGaP, BioLINCC, N3C, All of Us, WHO GHO | ✓ core of 51–66, extends to 69 |
| 70–75 | Working with RWD: choosing/citing datasets, quality (relevance/reliability), classic RWD biases, privacy-first AI workflows, ethics | mission said 67–75 "biostatistics & causal inference" — **actual content is datasets-continued + quality/bias/privacy; no biostatistics or causal-inference lessons exist** |
| 76–85 | Regulatory developments: AI draft guidances (2025–26), CGT guidance, Dec 2025 approvals, AA withdrawals, openFDA verification, PRV pilot, news hygiene, Federal Register | mission said 76–85 ✓ |
| 86–96 | Learning resources: FDA YouTube, explainer playlists, Grand Rounds, Coursera courses, GCP-Mindset, NPTEL, RAPS, NCI | mission said 86–97 audit-and-strengthen ✓ |
| 97 | Good Clinical Practice — the training layer | ✓ |
| 98–100 | Weekend core path, capstone (regulatory-context paragraph), reference card | mission said 98–100 capstone ✓ |

**Conclusion on the mission's preliminary map:** ranges are approximately right with two shifts (RWD starts at 37; 67–75 is not biostatistics/causal — that content is *entirely absent*). The mission's own caveat applies: "the existing lesson files remain authoritative for their current organization" — no renumbering is done or needed.

## C. Source quality (verified on samples)

Lessons cite primary federal sources directly (e.g., lesson 42 links the Federal Register notice for the 2024 EHR/claims final guidance). The v3.5 release notes state all external facts were verified 2026-12-11, with fda.gov pages confirmed via archived captures. 3 lessons reference archived-capture methodology explicitly.

## D. Gaps against the mission's §7 enhancement targets (measured)

| Target | Present state | Gap |
|---|---|---|
| Exercises | 9/100 lessons mention any | 91 missing |
| Visualizations | 0 | 100 missing |
| Mastery criteria / retrieval practice | 3/100 mention quizzes | 97 missing |
| Book-resource links | 0 (library predates the book plan) | 100 missing once the registry exists |
| Beginner explanations | present (concept section is beginner-first) | satisfied |
| Verified regulatory statements | present per lesson | satisfied |

## E. Enhancement plan (feeds Milestones 3–4)

1. **Add, never renumber**: each lesson gains an appended `## Practice` block (3 retrieval questions + 1 mini-exercise with mastery criterion), citing the lesson's existing content — no content rewrites unless a factual error is proven.
2. **Visualizations** land as a small set of shared interactive pages (e.g., the pipeline map, access-tier matrix, guidance timeline) linked from the FDA index — not 100 per-lesson widgets (mission §13's economy rule).
3. **Book links** attach after the source registry (M1) exists, as optional further reading with honest access statuses.
4. **Biostatistics/causal content** is NOT forced into lessons 67–75; it builds as the clinical knowledge system (mission §9) which then links to the FDA lessons that carry the regulatory side.
