# Covidence — the Cochrane-recommended review manager

| | |
|:---|:---|
| **Developer** | Covidence (part of the Virtua Health group) |
| **URL** | <https://www.covidence.org> |
| **Cost (Dec 2026)** | Paid subscription — per-review or per-institution licensing (no free tier; many universities hold institutional licenses — check library entitlements first) |
| **Platform** | Web app; reference-manager imports |

## What it covers

Per the screening-tool comparisons (CASRAI, checked Dec 2026): end-to-end systematic review management — blind dual review with automatic conflict flagging and third-reviewer resolution, auto-generated PRISMA diagrams, built-in data-extraction forms, and risk-of-bias appraisal (RoB 2 / ROBINS-I) in the workflow. Cochrane's recommended screening tool, i.e. the reference standard for health-evidence reviews.

## Why it is recommended here

Where Rayyan is the free screener, Covidence is the whole pipeline: screening → extraction → RoB → PRISMA in one audited place. For a health-sciences review that reviewers will audit against Cochrane expectations, this is the platform that makes the audit trail *native* rather than assembled.

## How to use it with ARES

- The extraction forms are where `systematic_review_prompt.md`'s data fields should be entered verbatim, so the extraction matches the protocol
- Its RoB 2 templates pair with the RIGOR evaluator's baseline-fairness and validity axes — run both
- Check your library for an institutional license before considering the per-review price

## Pair it with

- Rayyan ([`21_rayyan.md`](21_rayyan.md)) — the free alternative for unfunded reviews
- DistillerSR ([`24_distillersr.md`](24_distillersr.md)) — the regulatory-grade alternative
- The full-paper workflow (`../../../workflows/FULL_PAPER_WORKFLOW.md`) — where a health-evidence review slots in

## Sources (checked 10 Dec 2026)

- CASRAI comparison (Covidence vs Rayyan vs DistillerSR) — subscription model, blind dual review, RoB 2/ROBINS-I, Cochrane recommendation
- <https://www.covidence.org> — product overview
