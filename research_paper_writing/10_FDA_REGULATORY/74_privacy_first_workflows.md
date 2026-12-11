# Privacy-first workflows — RWD and AI tools

*Lesson 74 of the [FDA & real-world-data library](README.md) — beginner-first; every fact verified 11 December 2026.*

If your data is covered by HIPAA or an equivalent, the rule is structural: no protected health information goes into any tool whose data handling you have not verified — cloud AI assistants included. Two compliant patterns: de-identify before the tool touches anything (Safe Harbor or Expert Determination), or run models locally where the data already lives (the local-Whisper pattern this repo's tools shelf already recommends for transcription). The DUA you signed is the boundary; tools do not get exemptions.
