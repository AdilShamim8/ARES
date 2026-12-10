# Connected Papers — the visual citation-graph explorer

| | |
|:---|:---|
| **Developer** | Connected Papers (CNRS-affiliated startup) |
| **URL** | <https://www.connectedpapers.com> |
| **Cost (Dec 2026)** | Freemium — free plan allows 5 graphs per month (previously created graphs stay viewable); Academic $6/mo and Business $20/mo, billed annually ($72/$240 per year); works without an account for casual exploration |
| **Platform** | Web app |

## What it covers

Per the comparison literature (thePhDPlace, checked Nov 2026) and the product itself: enter a seed paper (title, DOI, PMID, or keywords) and it builds a similarity graph — node size is citation count, node color is publication year, node proximity is semantic relatedness. The **Prior Works** view surfaces the foundational papers most cited inside the graph; **Derivative Works** shows later research influenced by the graph's papers — the fastest way to check whether an area you assumed was unexplored has already been studied.

## Why it is recommended here

Connected Papers is the visual complement to ARES's `citation_network_analysis` module: where that module reasons about citation topology in prose, Connected Papers renders it. The Prior/Derivative works split maps exactly onto the "lineage" axis the Novelty evaluator scores — a dense Prior Works cluster behind your "novel" idea is the cheapest possible rejection pre-empt.

## How to use it with ARES

- Run `ACTIVATE: CITATION` in parallel; use the graph to eyeball the recency/lineage balance the citation-balance audit demands
- Before committing a research question in IDEATION, build the graph and check the Derivative Works — ten papers already extending your idea means the question needs sharpening
- The 5-graphs-a-month free cap is fine for question-level checks; the Academic tier only matters for daily use

## Pair it with

- Inciteful ([`19_inciteful.md`](19_inciteful.md)) — the free, network-analysis alternative
- ResearchRabbit ([`20_researchrabbit.md`](20_researchrabbit.md)) — collection-based discovery with alerts
- Zotero ([`05_zotero.md`](05_zotero.md)) — seed the graph from your library

## Sources (checked 10 Dec 2026)

- <https://www.connectedpapers.com> — product overview
- thePhDPlace comparison (Connected Papers vs Inciteful) — free-tier limits (5 graphs/mo) and paid tiers ($6/$20), checked Nov 2026
- AcademiaNote literature-mapping review — Prior/Derivative Works mechanics
