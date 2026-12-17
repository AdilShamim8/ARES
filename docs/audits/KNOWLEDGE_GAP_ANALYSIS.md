# Knowledge Gap Analysis — 2026-12-17 (expansion mission)

Gap = mission target minus verified repository state. Evidence per row; no gap is filled by assumption.

| # | Mission target | Current state | Gap size | Priority | Plan |
|---|---|---|---|---|---|
| 1 | Source registry (11 books + regulatory + datasets, §4–5) | nothing exists | full build | P0 | M1: `research_library/sources/` with honest access statuses |
| 2 | Book access | unverified (O'Reilly subscription claimed; no authenticated access available to this workspace) | cannot read full texts | P0 | metadata/ToC-level registry from public pages; full-review statuses stay "Unavailable" until owner supplies notes |
| 3 | 80/20 concept library (§6: 15-part learning experiences) | the 50-day Academy implements the pattern; no standalone concept modules for the new clinical/statistical/causal domains | medium | P1 | build as interactive concept pages reusing the lesson generator |
| 4 | FDA lesson enhancements (§7: exercises, visuals, mastery) | 9/100 have exercises; 0 visuals; 3/100 quizzes | large, mechanical | P1 | append `## Practice` blocks lesson-by-lesson (§E of FDA audit) |
| 5 | Official-source hierarchy (§8) | FDA lessons already cite primary sources; no structured hierarchy record | small | P1 | encode as registry records (`sources/regulatory/`) with status classification (binding/final/draft/…) |
| 6 | Clinical knowledge system (§9: foundations, epi, RWE, biostats, causal) | FDA lessons carry regulatory half; **no biostatistics or causal-inference lessons exist anywhere** | large | P0 | M4: concept modules + labs; link to FDA lessons |
| 7 | Dataset intelligence (§10) | 15 dataset lessons (55–69) with access tiers already documented | small | P2 | verify/extend records into the registry; add the access-tier matrix page |
| 8 | 100-project laboratory (§11) | 6 labs exist but not in the project template | catalog + 20 first projects | P0 | M5 |
| 9 | Project architecture (§12: README/protocol/src/tests/results) | no `projects/` tree | full build | P0 | M5, template-first |
| 10 | Interactive tools (§13: 19 listed) | 4 of ~19 exist as labs (sampling, CI, power, confounding) | large | P1 | piggyback on concept modules + projects |
| 11 | Skills improvement (§14) | 11 skills documented; no regression tests | medium | P2 | M6 |
| 12 | Evaluators (§15: rubric tests, agreement) | 5 evaluator docs; no test harness | medium | P2 | M6 |
| 13 | Academy: PDF fidelity (§16) | 50/50 lessons built `mission-spec-original`; **PDF still never supplied** | blocked | — | unchanged: fidelity audit waits for the source |
| 14 | README beginner onboarding (§17) | v3.5 README has pick-your-path; missing three explicit paths, project catalog, dataset guide links | medium | P1 | M2 |
| 15 | Site navigation (§18: FDA Academy, Projects, Library entries) | FDA library reachable via library index only; no FDA-Academy/Projects site pages | medium | P1 | M2/5 |
| 16 | Copyright governance (§19) | verification discipline exists; no book-usage policy | small | P0 (gate) | policy doc as part of M1 registry |
| 17 | Engineering automation (§20) | substantial stack already runs; new content needs new gates (lesson schema, project catalog, source registry validation) | medium | P1 | extend tests with each milestone |

**Deliberately not counted as gaps:** the 50-day PDF (blocked on supply), performance/Lighthouse (needs deployed URL), any book full-text content (cannot be accessed; recorded, not worked around).

**Highest-leverage order (80/20):** registry first (it gates everything book-related) → FDA practice blocks (biggest mechanical win on existing assets) → clinical/statistical/causal modules (fills the only empty knowledge domain) → first 20 projects (executed evidence) → README/nav (makes it all findable).
