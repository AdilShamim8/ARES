# Security Policy — ARES / AI Research Universe

## Scope

This repository is a static, client-side-only educational site: Markdown files, HTML, CSS, and vanilla JavaScript with no backend, no accounts, no analytics, and no third-party network calls in the core experience. The relevant security surface is therefore:

1. Anything that could execute in a learner's browser (the inline JS of lesson/lab pages).
2. Supply-chain risk in development tooling (the local scripts and tests).
3. Secrets that must never land in the repository.

## Reporting a vulnerability

Open a GitHub security advisory (GitHub → Security → Advisories → "Report a vulnerability") rather than a public issue. Please include the file and the exact behavior. Reports are reviewed within 14 days.

## Rules we hold ourselves to

- No `eval`, no remote code, no CDN scripts in any shipped page. The inline JS is reviewable by reading it.
- Learner progress lives in `localStorage` on the learner's device only; nothing is transmitted anywhere. If that ever changes, this policy changes first.
- Dependencies: the product pages have none. Development tooling (Playwright for smoke tests) is pinned and run locally, not shipped.
- Never commit tokens or credentials. If one lands in history, it is rotated and the history is cleaned.

## Static-site reality

There is no server to patch: the deployed artifact is files on GitHub Pages. Vulnerability classes like SQLi or SSRF do not apply; XSS-class issues in the inline scripts (unescaped learner input reflected into the DOM) would — the lesson pages write learner text only into `textContent`, never `innerHTML`, and any change to that invariant goes through review.
