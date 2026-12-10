# Scite — Smart Citations that classify *how* a paper is cited

| | |
|:---|:---|
| **Developer** | Scite (Brooklyn, NY) |
| **URL** | <https://scite.ai> (API plans: <https://docs.scite.ai/pricing-and-plans>) |
| **Cost (Dec 2026)** | Freemium — Free (public Papers/Tallies endpoints without a key); Basic $20/mo or $144/yr (250 MCP credits/mo); Pro $50/mo or $480/yr (2,500 MCP credits/mo + self-service API key); Team $50/user/mo. Annual billing ≈ $12/mo (Basic) / $40/mo (Pro). Organization plans custom |
| **Platform** | Web app; browser extension; API + MCP for AI clients |

## What it covers

Per the docs pricing page (read 10 Dec 2026): Scite indexes how articles cite each other and classifies every citation instance into **supporting, contrasting, or mentioning** — "Smart Citations." For any paper (or your own manuscript draft), it shows whether the evidence behind a claim is backed, contradicted, or merely repeated. Assistant and Notebook layers sit on top; the API exposes tallies and recommendations.

## Why it is recommended here

Citation classification is the missing half of citation counting. ARES's `citation_network_analysis` maps *who cites whom*; Scite adds *what they say when they do* — the difference between "widely cited" and "widely contradicted." For the pre-submission audit, a claim resting on a citation the literature now contradicts is a rejection waiting to happen, and this is the only mainstream tool that surfaces it mechanically.

## How to use it with ARES

- In `ACTIVATE: CITATION`, cross-check every load-bearing citation's tally: supporting/contrasting ratio before the balance audit passes
- In `ACTIVATE: QUALITY`, run your draft's reference list through it — a contrasting citation behind your central claim is a Reviewer-2 opening
- The free public endpoints cover tallies lookups; paid tiers matter for MCP/API automation

## Pair it with

- Consensus ([`17_consensus.md`](17_consensus.md)) — field-level agreement where Scite is citation-instance-level
- Elicit ([`16_elicit.md`](16_elicit.md)) — the screening pipeline whose output Scite then pressure-tests
- The citation mastery skill (`../../../skills/09_citation_mastery/SKILL.md`)

## Sources (checked 10 Dec 2026)

- <https://docs.scite.ai/pricing-and-plans> — API tier table (Basic/Pro/Team, MCP credits)
- <https://scite.ai> — product overview (scite.ai/pricing renders client-side; tier names confirmed via docs)
- Scite PMC article (PMC8608186) — the Smart Citation methodology paper
