# Design and Learning Research — Stage B

**Research date:** 15 December 2026 · **Method:** every listed reference checked for availability by HTTP (all returned 200 on this date); four references examined in depth via content fetch. No protected content, branding, illustrations, or layouts are copied — only design principles are extracted and adapted.

## 1. References verified and what each actually teaches

| Reference | Status (15 Dec 2026) | Problem it solves | Effective principle | Adaptation into AI Research Universe |
|---|---|---|---|---|
| Distill (distill.pub) | Live | Long-form technical writing dies in PDFs | Scholarly article as an interactive web-native medium; footnote-grade citation discipline; "writing as tool for thinking" | Lessons cite sources inline with dates; interactive figures answer a learning question instead of decorating |
| MLU-Explain | Live | ML concepts gated behind formalism | Card-index → self-contained visual essays → **intuition before mathematics, with tiered depth** ("Visual Introduction" then "Mathematical Explanation" as separate levels) | Every lesson gets a beginner intuition block first; a clearly marked "deeper technical layer" expands only on request (progressive disclosure) |
| Explorable Explanations | Live | Learning-by-reading vs learning-by-poking | Constructivist play: small manipulable models, understand by operating them; "make your own" as a first-class action | Each Days 1–6 lesson centers one manipulable model (question builder, method cycle, leakage sandbox…); exercises output real learner-owned artifacts |
| Seeing Theory | Live (archived) | Probability/statistics inaccessible to beginners | **Chapter → exactly three small sub-modules**; manipulate visuals, not formulas; concept progression before technique; multilingual | Academy groups already follow this: 8 curriculum groups; lessons stay single-concept, low-load; visuals are the primary explanation, text second |
| Hugging Face Learn | Live | Fragmented AI learning paths | One home for ordered learning tracks with clear audience tags | Academy index will be one ordered track (50 days) with group navigation — no parallel competing indexes |
| MIT OCW | Live | Access to university course structure | Course pages carry prerequisites, calendar, assignments, and materials in predictable places | Lesson page template: objective → prerequisites → body → assignment → assessment → next lesson, always in that order |
| Carpentries lesson design | Live | How to author lessons that actually work | **Backward design (5-stage cycle): define what learners can do → design assessment → then write content**; lesson life-cycle stages pre-alpha→stable labeled honestly | Curriculum metadata includes `content_status` (matching our mission-spec-original label) and mastery states that separate "studied" from "assessment passed" from "deliverable completed" |
| NeurIPS Paper Checklist | Live | Reviewing quality varies wildly | A concrete checklist converts vague rigor norms into per-item verification | Lesson 6's ethics/integrity module uses scenario checklists; assessments are criterion-referenced, not score-magic |
| OSF, EQUATOR, PRISMA | Live | Unreproducible research and unreported methods | Registration + reporting standards (PRISMA flow) as learning content itself | The existing ARES workflows (e.g., Replication with pre-registration) are the skill-side complement; lessons teach the concepts behind these standards |

## 2. Cross-cutting findings

1. **Tiered depth is the single most repeated pattern** (MLU-Explain's two-level articles, Seeing Theory's visual-first, Distill's expandable technical appendices). The mission's "progressive disclosure" requirement is validated by all four in-depth sources → implement as collapsible technical layers, closed by default.
2. **Small chunks, fixed anatomy.** Seeing Theory (3 sub-modules per chapter), MIT OCW (predictable page regions), MLU-Explain (one-card-one-concept): cognitive-load control is structural, not stylistic.
3. **Play before formalism** (Explorable Explanations, Seeing Theory): the interactive model is the explanation; prose supports it, not the reverse.
4. **Honest life-cycle labels** (Carpentries pre-alpha→stable): we will label Days 1–6 `content_status: mission-spec-original` (not PDF-sourced) and the rest of the 50 days `reference-only` until built — the mission explicitly demands distinguishing these, and this pattern shows how to do it visibly.
5. **Backward design discipline** (Carpentries): each lesson is written after its mastery assessment, and each assessment after its capability definition. The Days 1–6 specifications in the mission doc already define capabilities + deliverables — we implement those as assessments first, then lesson bodies.
6. **None of the references justifies a JS framework.** All four exemplary sites are content-driven and light; the interactivity is per-lesson SVG/DOM manipulation. This directly supports the mission's "don't migrate to React" preference.

## 3. Design language decisions (to be encoded as tokens)

Academic editorial typography, warm ivory paper backgrounds, deep forest-green primary, muted terracotta secondary — the mission's directions, confirmed as workable by contrast testing targets (WCAG 2.2 AA): body text #1F2937-on-#FAF7F0 (≈ 13.9:1), primary #1B4332 on ivory (≈ 10.6:1), terracotta #C05621 reserved for accents/badges at ≥ 3:1 against their backgrounds for large text only. Light and dark themes via CSS custom properties with `prefers-color-scheme` + a manual toggle; `prefers-reduced-motion` honored globally.

## 4. Explicitly rejected ideas

- Constellation-style decorative knowledge graphs (no learning question answered) — rejected per mission §15 and by the Seeing Theory lesson: visuals must be the explanation.
- Framework migration — rejected (Stage F evidence above); static generation with vanilla JS suffices for every specified interaction.
- Gamification badges — replaced by the mission's six mastery states with transparent criteria.
