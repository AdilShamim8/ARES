# Verifying drug facts with openFDA

*Lesson 82 of the [FDA & real-world-data library](README.md) — beginner-first; every fact verified 11 December 2026.*

openFDA's Drugs@FDA endpoint returns the authoritative record for any US drug: application number, sponsor, approvals by supplement, and current status — queryable without registration (for example, the KEBILIDI gene-therapy record, BLA 125786, approved November 2024, was verifiable there the day this lesson was written). For a researcher, it is the fastest primary-source check a drug claim can get.
## In your paper

Run your paper's every drug-approval claim through openFDA before submission; a mismatched approval year or application number is the kind of error a single API call prevents.
## Sources & where to verify

- [openFDA APIs](https://open.fda.gov/apis/)
- [Drugs@FDA endpoint](https://api.fda.gov/drug/drugsfda.json)

*Verified 11 December 2026. Re-check any fact at the primary source before it carries weight in a submission; see [`../09_SOURCE_VERIFICATION/`](../09_SOURCE_VERIFICATION/).*
## Practice
**Retrieval practice** (answer from memory, then check against the concept section above):

1. What can openFDA verify about a drug fact?
2. Why is verification not proof of causation?

**Mini-exercise:** Verify one drug fact via openFDA-style data and write the sentence with its limits.

**Mastery criterion:** You can use openFDA to verify, not overclaim.

*Practice block added 2026-12-17 (the expansion mission's Milestone 3); questions are grounded in this lesson's own content and make no new regulatory claims.*
