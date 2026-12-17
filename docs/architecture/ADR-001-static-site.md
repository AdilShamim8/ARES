# ADR-001: Static-site architecture for AI Research Universe

**Date:** 15 December 2026 · **Status:** accepted (for the first development release)

## Context

The existing ARES site is one hand-written `index.html` served by GitHub Pages' default static pipeline at `/ARES/`. The mission adds an interactive Academy (50 lessons with progress tracking and simulations), a Laboratory (reproducible experiments), and a Frontier (knowledge graph) — but it also explicitly prefers keeping the lightweight static architecture and forbids framework migration without documented justification.

## Decision

**No framework, no bundler, no build-time dependency on Node.** The product ships:

1. Hand-authored semantic HTML pages, one per Academy environment + one per built lesson, sharing one CSS file (`website/styles/academy.css`) and one progress module (`website/components/progress.js`).
2. `research_academy/curriculum/curriculum.json` — the single source of truth for lesson metadata. Pages and indexes link to lesson pages; nothing duplicates the JSON's numbers in hand-maintained HTML (the count-drift failure mode of v3.0–v3.4).
3. Per-lesson interactivity as inline vanilla JS + SVG inside the lesson page. No shared runtime, no CDN scripts, no third-party network requests in the core experience.
4. A tiny Python generator (`scripts/generate_academy.py`) that renders lesson pages from structured lesson sources — used only for repetitive artifacts; the six Foundations lessons are hand-quality-controlled.

## Alternatives considered

| Alternative | Problem it solves | Why rejected for this release |
|---|---|---|
| Next.js/Astro site | SPA-grade interactivity, shared routing | Deployment complexity on Pages, JS weight for a content product, accessibility risk of client-rendered routes; mission prefers simplicity; reference sites (Stage B research) prove vanilla suffices |
| Full SSG pipeline (Eleventy) | Repeated page templates | Adds a Node toolchain and CI step for ~10 pages; generator script covers the repetitive case |
| Single mega-page | Zero navigation cost | Contradicts the small-chunks finding; 50 lessons in one DOM is unusable and untestable |

## Consequences

- Pages work from `file://` during development, from the Pages server at `/ARES/`, and remain functional without JavaScript for reading (progress and interactivity degrade, content does not).
- Costs: lesson-page duplication is handled by the generator; accessibility/performance budgets are testable with plain tools.
- The decision is revisited only if the Laboratory milestone introduces requirements (e.g., shared experiment runtimes) that vanilla JS cannot meet — which ADR-002 would then document.
