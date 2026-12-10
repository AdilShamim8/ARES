# Elicit — the systematic-review AI agent

| | |
|:---|:---|
| **Developer** | Elicit (Ought, Inc.) |
| **URL** | <https://elicit.com> (pricing: <https://elicit.com/pricing>) |
| **Cost (Dec 2026)** | Freemium — Basic free (unlimited search across 138M+ papers, unlimited summaries & paper chat); Pro $49/user/mo (billed annually; systematic-review workflow that can screen 5,000 papers, 20 columns, reports from up to 135 data sources, API access); Scale $229/user/mo (5× usage, 30 columns, up to 200 data sources, team collaboration); Enterprise custom (screen 40,000 papers, PRISMA-grade extraction, SSO/SAML) |
| **Platform** | Web app; API; Zotero import |

## What it covers

Per the pricing page (read 10 Dec 2026): an AI research agent over a 138M+ paper corpus — systematic literature reviews with PRISMA-grade screening, extraction into comparison tables, research reports that cite their sources, and paper chat with full-text access. The Pro tier's screening workflow is rated at 5,000 papers; Enterprise at 40,000.

## Why it is recommended here

Elicit is the strongest tool for the exact job ARES's `02_literature_command` skill supervises: screening at scale with an auditable trail. Where ARES owns the review *protocol* (the inclusion criteria, the synthesis standard, the anti-summary rule), Elicit can carry the volume — thousands of abstracts screened in hours instead of weeks, with every decision logged.

## How to use it with ARES

- Draft the screening criteria in `skills/02_literature_command/systematic_review_prompt.md` FIRST, then feed them to Elicit — the protocol disciplines the tool, not the reverse
- Export Elicit's extraction table as the raw evidence grid; ARES's synthesis engine turns it into conceptual tension, never a chronological list
- The free tier is enough for a scoping pass; the paid tiers only matter when you cross ~hundreds of papers

## Pair it with

- Consensus ([`17_consensus.md`](17_consensus.md)) — answer-seeking where Elicit is extraction-seeking
- Rayyan ([`21_rayyan.md`](21_rayyan.md)) — the dedicated systematic-review screener, when you need dual-reviewer workflows Elicit doesn't model
- Zotero ([`05_zotero.md`](05_zotero.md)) — Elicit imports its library

## Sources (checked 10 Dec 2026)

- <https://elicit.com/pricing> — tiers, limits, corpus size
- <https://elicit.com> — product overview
