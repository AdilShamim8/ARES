# DistillerSR — the regulatory-grade systematic review platform

| | |
|:---|:---|
| **Developer** | Evidence Partners |
| **URL** | <https://www.evidencepartners.com> |
| **Cost (Dec 2026)** | Enterprise licensing — sold to organizations, not individuals; no published per-seat price |
| **Platform** | Web app; configurable multi-level review forms |

## What it covers

Per the screening-tool comparisons (CASRAI, checked Dec 2026): configurable, multi-level screening and extraction forms with conditional/branching logic, disagreement-triggered review rules, and audit trails with vendor-documented controls aligned to FDA 21 CFR Part 11 / EU Annex 11 expectations — the review platform for regulatory and HTA submissions, CROs, and high-volume review programs.

## Why it is recommended here

For a review that feeds a regulatory dossier or a health-technology assessment, the audit trail itself is a deliverable — DistillerSR's validation controls are the reason teams pay enterprise money. ARES includes it for completeness of the systematic-review tool landscape; most individual researchers will live happily inside Rayyan or Covidence and never need this tier.

## How to use it with ARES

- Only relevant when your review's *downstream consumer* demands validated, queryable audit records (agencies, sponsors)
- The branching-logic forms map to the protocol's exclusion hierarchy — encode the criteria tree exactly as written in the review protocol
- Pair its outputs with ARES's reproducibility audit for the 21-CFR-style documentation standard

## Pair it with

- Covidence ([`23_covidence.md`](23_covidence.md)) — the academic-market equivalent
- Rayyan ([`21_rayyan.md`](21_rayyan.md)) — the free tier for unfunded work
- The replication workflow (`../../../workflows/REPLICATION_STUDY.md`) — where audit trails matter most

## Sources (checked 10 Dec 2026)

- CASRAI comparison (Covidence vs Rayyan vs DistillerSR) — enterprise model, branching logic, FDA 21 CFR Part 11 / EU Annex 11 alignment
- <https://www.evidencepartners.com> — product overview
