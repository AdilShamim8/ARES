# Copyright and Source Governance — ARES research library

**Rule of the house (mission §19):** every important scientific or regulatory claim must be traceable to an appropriate source; no fabricated citations, datasets, regulatory requirements, experimental results or publication metadata.

## Books (B01–B11)

- The registry records each book's **verified metadata** (authors, publisher, edition, ISBN) from public publisher/retailer pages — the verification URLs are stored per record.
- **No full-text access exists in this workspace.** The owner's O'Reilly subscription does not extend to this development environment; no book is marked beyond `Metadata verified` / `Table of contents reviewed` / `Public preview reviewed`. When the owner supplies study notes, statuses upgrade to `Owner-provided notes reviewed` — never to `Authorized full text reviewed` without the actual text.
- **Never:** redistribute book files, copy extensive passages or diagrams, or build chapter-by-chapter substitutes. ARES content is original teaching material organized around ARES learning objectives; books appear as *further-reading pointers* with attribution.

## Claim classes (each ARES page that states claims should be able to say which class it is in)

| Class | Example | Rule |
|---|---|---|
| Source-supported | "FDA finalized the EHR/claims RWD guidance in July 2024" | cite the registry source |
| General scientific knowledge | "CIs express sampling uncertainty" | textbook-level, no citation needed but no attribution to a specific book either |
| Educational example | worked examples in lessons | labeled as such |
| Synthetic simulation | every laboratory number | labeled with seeds and generator description |
| Executed research result | lab records, project results | recorded with seeds, commands, dates |
| Hypothesis / speculation | flagged in prose | never mixed into results |

## Regulatory claims specifically

The hierarchy in `sources/regulatory/registry.json` governs: binding regulation (eCFR) > final guidance > draft guidance > program/educational pages. Guidance is FDA's current thinking, **not law**; device guidance does not transfer to drugs/biologics. Educational content here never certifies compliance and never provides clinical recommendations (mission §8's standing rules).

## Reuse

Third-party code/assets record source and license at the point of use. The 100 FDA lessons carry their own verification footers (the library's existing discipline — preserved).

## Correction process

Errors are fixed by PR with the correction recorded; the `09_SOURCE_VERIFICATION` shelf and this library's `review_date` fields are the audit trail. Community corrections follow CONTRIBUTING.md.
