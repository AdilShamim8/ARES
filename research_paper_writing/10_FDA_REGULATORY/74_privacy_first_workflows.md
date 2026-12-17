# Privacy-first workflows — RWD and AI tools

*Lesson 74 of the [FDA & real-world-data library](README.md) — beginner-first; every fact verified 11 December 2026.*

If your data is covered by HIPAA or an equivalent, the rule is structural: no protected health information goes into any tool whose data handling you have not verified — cloud AI assistants included. Two compliant patterns: de-identify before the tool touches anything (Safe Harbor or Expert Determination), or run models locally where the data already lives (the local-Whisper pattern this repo's tools shelf already recommends for transcription). The DUA you signed is the boundary; tools do not get exemptions.
## In your paper

Add one sentence to your methods naming the de-identification or local-processing step that kept AI assistance compliant — it is increasingly a reviewer question with a one-line answer.
## Sources & where to verify

- [HHS de-identification](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)
- [Local Whisper profile (this repo)](https://github.com/AdilShamim8/ARES/blob/main/research_paper_writing/06_TOOLS/33_whisper.md)

*Verified 11 December 2026. Re-check any fact at the primary source before it carries weight in a submission; see [`../09_SOURCE_VERIFICATION/`](../09_SOURCE_VERIFICATION/).*
## Practice
**Retrieval practice** (answer from memory, then check against the concept section above):

1. What is a privacy-first AI workflow?
2. Why can't patient text go into general AI tools?

**Mini-exercise:** Write the data-handling rule for AI-assisted RWD analysis.

**Mastery criterion:** You can keep patient data out of general AI tools.

*Practice block added 2026-12-17 (the expansion mission's Milestone 3); questions are grounded in this lesson's own content and make no new regulatory claims.*
