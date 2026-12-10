# Known limitations & re-check schedule

Honesty about what this library cannot promise, so users know where to re-verify.

## Volatile figures (will drift)

| Figure | Why it drifts | Re-check where |
|:---|:---|:---|
| Coursera/edX ratings & enrollment | Continuously updated by learners | The course page |
| YouTube views & subscriber counts | Continuous | The channel/playlist page |
| "Free to audit" availability | Platforms occasionally change audit policies | Course page (enroll button) |
| Nature Masterclasses individual pricing | Institutional sales model; prices by negotiation | nature.com/masterclasses + your library |
| Enago/Upskill per-course prices | Promotions vary | learn.enago.com / upskill.researcher.life |

## Figures we deliberately did not guess

- **Total lesson-hours** for the Wiley 14-module course (the independent breakdown lists modules
  and lessons but not hours; the platform page did not state hours at verification time).
- **Exact price of Nature Masterclasses** individual access (institutional sales).
- **Whether a specific Coursera course currently offers a free audit track** — the platform's
  403-to-bots behavior meant availability was corroborated via search snippets and third-party
  listings rather than the enroll button itself.

## Structural limitations

1. **The catalog is a snapshot.** New courses launch; some are retired (as Publons Academy was,
   in 2024). Re-verify quarterly; see the schedule below.
2. **Some platforms meter automated reads.** Coursera and nature.com blocked some direct
   fetches; those profiles lean on search-indexed snippets of the platform's own pages plus
   third-party corroboration — noted per-profile in its Sources section.
3. **YouTube channel recommendations are judgment calls.** The channel list combines one
   university-writing-center recommendation (Baylor GWC, 2023) with reach/quality signals
   visible at verification time; other excellent channels exist.
4. **Book "best for" labels are editorial.** The bibliographic facts (editions, publishers,
   authors) are verified; the *pairing advice* reflects this library's pedagogy.

## Re-check schedule (for maintainers)

| Cadence | What |
|:---|:---|
| Quarterly | Course ratings, prices, audit availability, playlist video counts |
| Semi-annually | Course existence (retirements/renames), book editions |
| On venue-template changes | All `templates/`-related pairing notes |

To re-verify a profile: open its **Sources** URLs, confirm each header-table fact, update the
**last-verified** date, and commit with a `verify(rpw):` message.

## v3.3 wave-2 limitations (9 December 2026)

- **QDA pricing moves fast.** The 2026 figures (NVivo $130 student / AI $270 add-on; ATLAS.ti
  $142; MAXQDA $114 / AI $132; Quirkos $5/mo & $69 lifetime; Delve $18/mo entry; Dedoose
  $13/mo; CoLoop $1,500-2,700/yr) are from the August 2026 Quirkos survey plus vendor pages
  re-read December 2026 — re-verify before any budget statement in a manuscript.
- **Citation counts are live numbers.** Guest 44,700+; Braun & Clarke 2006 373,000+;
  Malterud 21,697; COREQ 52,826; O'Brien 15,702; Hennink 8,571 — read from Google Scholar
  counters via PubMed/publisher pages, December 2026. They will be stale on arrival; cite the
  paper, not the count, in manuscripts.
- **JS-rendered catalogues.** The UKDS data catalogue and SAGE journal pages block plain
  fetches; SN 5072 facts were corroborated via the catalogue's search-indexed text, the
  Wikipedia article, and the secondary-analysis abstract (the 116-interview count comes from
  the abstract, not the catalogue page). The Nowell 2017 page title was confirmed; full-text
  fetch was 403.
- **The IPA anchor is deliberately unpinned.** Skill 11 module 6 anchors IPA to the repo's
  design table rather than a specific Smith et al. edition; verify the current edition before
  citing (the repo carries no IPA book profile yet — a known gap, not an error).
- **CoLoop tiers are volatile.** Tier names and prices in this segment changed twice in 2026;
  the profile carries the last verified figures with an explicit re-verify note.
- **Publisher AI policies evolve.** The module-12 table is a routing map verified 9 Dec 2026;
  the policy page itself is authoritative at submission time.

## v3.4 wave-3 limitations (10 December 2026)

- **Five vendor pricing pages render client-side.** scite.ai/pricing,
  consensus.app/pricing, connectedpapers.com/pricing, paperpal.com/pricing,
  and scholarcy.com's plan cards build with JavaScript: a plain fetch
  returns the skeleton, not the numbers. Their tiers were verified through
  official documentation (docs.scite.ai; the Consensus help-center plan
  table), official FAQ limits (scholarcy.com/faq: 10 free summaries, 1/day),
  or dated third-party reviews explicitly named in the profile's Sources
  block. Each profile says which channel it used.
- **Third-party price corroboration carries a date.** thePhDPlace (Connected
  Papers, checked Nov 2026), hyperwriteai (Paperpal, Sept 2026, re-checked
  Dec 2026), zemith (SciSpace, 18 Nov 2026), and the powerdrill/heymarvin
  2026 comparison roundups (interview platforms) are reviews, not vendor
  pages — re-verify before citing a price in a manuscript.
- **Prolific fees verified, but wallet flows were not exercised.** The 33.3%
  academic / 42.8% corporate split and the pay floors are from the pricing
  page (10 Dec 2026); we did not run a paid study through the platform.
- **OpenAI transcription rates carry a shutdown notice.** whisper-1 at
  $0.006/min is scheduled for shutdown on 26 Feb 2027 per the December 2026
  pricing guides; gpt-transcribe ($0.0045/min) is the successor rate. Local
  open-source Whisper is unaffected by that retirement.
