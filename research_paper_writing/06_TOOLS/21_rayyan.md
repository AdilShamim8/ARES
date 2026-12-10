# Rayyan — the free systematic-review screening platform

| | |
|:---|:---|
| **Developer** | Rayyan Systems |
| **URL** | <https://rayyan.ai> |
| **Cost (Dec 2026)** | Freemium — the core screening platform is free (unlimited reviews, multiple collaborators, blind dual screening); paid tiers add the AI features and heavier usage (PICO-based filtering and the AI-priority queue) |
| **Platform** | Web app; mobile apps; citation-file imports (RIS, BibTeX, EndNote) |

## What it covers

Per the screening-tool comparisons (CASRAI, checked Dec 2026): purpose-built title/abstract and full-text screening for systematic reviews — blind dual-review with conflict flagging, customizable inclusion/exclusion criteria, and on paid tiers AI-assisted screening with ML queue re-ranking (the most likely includes float up, so reviewers converge faster). The free tier is the standard student/unfunded-review choice.

## Why it is recommended here

When a review needs the *dual-reviewer audit trail* that journals and Cochrane expect, a general-purpose AI agent is the wrong instrument — Rayyan's blind screening with conflict resolution is built exactly for that evidence trail. ARES's systematic-review protocol defines the criteria; Rayyan executes them with the reviewer-level accountability the RIGOR rubric scores.

## How to use it with ARES

- Export inclusion/exclusion criteria from `systematic_review_prompt.md`; paste them into Rayyan's screening questions verbatim — one protocol, two tools, zero drift
- Use the free tier's blind dual screening for the main review; the AI tier's queue re-ranking shortens it but never replaces the dual check
- Export the PRISMA counts at the end; they feed the workflow's flow diagram directly

## Pair it with

- Elicit ([`16_elicit.md`](16_elicit.md)) — AI screening at scale for solo pre-passes; Rayyan then formalizes
- Covidence ([`23_covidence.md`](23_covidence.md)) — the Cochrane-recommended alternative with extraction built in
- Zotero ([`05_zotero.md`](05_zotero.md)) — library feed

## Sources (checked 10 Dec 2026)

- <https://rayyan.ai> — product overview
- CASRAI comparison (Covidence vs Rayyan vs DistillerSR) — free core, paid AI tiers, blind dual screening
