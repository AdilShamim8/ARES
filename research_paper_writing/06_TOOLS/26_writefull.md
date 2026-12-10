# Writefull — language feedback trained on journal articles

| | |
|:---|:---|
| **Developer** | Writefull (Digital Science portfolio) |
| **URL** | <https://www.writefull.com> |
| **Cost (Dec 2026)** | Freemium — free tier with basic feedback; Premium plans for individuals (annual; student discounts offered); institutional/site licenses for departments and publishers |
| **Platform** | Word add-in; Overleaf extension (LaTeX source feedback); Revise (upload a manuscript, corrections returned in Track Changes); Language API for publishers |

## What it covers

Per the product site (read 10 Dec 2026): AI language feedback whose models are trained on millions of journal articles — copyediting calibrated to academic prose rather than general English. Channels: Writefull for Word, Writefull for Overleaf (feedback directly on LaTeX source), and Writefull Revise (manuscript upload → Track Changes corrections). Widgets: Academizer (informal → academic), Paraphraser (three levels), Title Generator (abstract → title), Abstract Generator, TeXGPT (writes LaTeX for tables and equations). Texts are not stored or used for training.

## Why it is recommended here

The two differentiators are *what it's trained on* (published journal text, so its corrections target academic register, not generic grammar) and the *Overleaf-native* channel — for LaTeX-writing teams it's the only mainstream language checker that reads the source rather than fighting the compile. That makes it the natural last polish pass before ARES's venue-template compliance check.

## How to use it with ARES

- LaTeX path: Writefull for Overleaf on the source, then the venue-template checks
- Revive/Revise for the .docx path: upload the manuscript, accept Track Changes with judgment — never blind-accept (the ethics skill's rule: you own every sentence)
- The Title/Abstract generators are good sparring partners for the writing skill's title and abstract modules — generate three, then beat them by hand

## Pair it with

- Jenni ([`25_jenni.md`](25_jenni.md)) — drafting-side AI; Writefull is edit-side
- Overleaf ([`04_overleaf.md`](04_overleaf.md)) — the LaTeX environment it plugs into
- Paperpal ([`02_paperpal.md`](02_paperpal.md)) — the journal-compliance counterpart

## Sources (checked 10 Dec 2026)

- <https://www.writefull.com> — product line, training basis, privacy claims
- <https://www.writefull.com/for-publishers> — publisher API
