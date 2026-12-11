# Contributing to ARES

Thank you for considering a contribution. ARES is a curated system — its value is that every claim traces to a verified source — so contributions are welcome, under the rules that keep that true.

## The two contribution types

**1. Fixes and corrections** — a broken link, a stale price, a number that drifted from its source: open an issue or a pull request naming the file, the claim, and the corrected source URL with its read date. Corrections that restate a fact *must* cite the primary source, not a blog or aggregator.

**2. New material** — a new skill module, tool profile, course profile, or FDA-library lesson. Before writing:
- Check it is not already covered (search the repo; the FDA library indexes itself in `research_paper_writing/10_FDA_REGULATORY/README.md`).
- Follow the house format: what it is in plain language first, then *why it matters for the manuscript*, then verified sources with a stated read date.
- Verify every external fact against a primary source **at contribution time**, and say the date. fda.gov pages block automated clients — verify via archived captures of the exact URL and say so, the way the FDA library does.

## Style rules (short)

- Beginner-first: define every term on first use; one idea per lesson; short sentences.
- Every external claim carries its source URL; no unverifiable numbers, ever.
- Practice examples are labeled hypothetical; real-world data is labeled with its dataset and access tier.
- Markdown, no build step: files render on GitHub as-is.

## Pull-request checklist

- [ ] Every new external fact has a verified source URL and read date
- [ ] No claim duplicates existing coverage without adding something
- [ ] Internal links are relative and resolve from the repo root
- [ ] Counts you touch (file counts, table rows) match the files as merged

## Reporting a broken link or stale fact

Open an issue titled `stale: <file>` with the file, the line, the claim, and (if you have it) the corrected source. The link checker sweeps the repo on a schedule, but human reports are faster and always welcome.

## License

By contributing you agree your contribution is released under the repository's MIT license.
