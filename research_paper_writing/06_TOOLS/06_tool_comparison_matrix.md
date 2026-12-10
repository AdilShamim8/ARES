# Tool comparison matrix

| Tool | Layer | Cost | Does | Don't use it for |
|:---|:---|:---|:---|:---|
| [Ref-n-Write](01_refnwrite.md) | Drafting | Freemium | Cross-reference sources next to your draft; phrasebank; academic paraphrase | Literature discovery |
| [Paperpal](02_paperpal.md) | Polish | Freemium (Prime $12/mo annual) | Submission-grade grammar/clarity, reference checks, AI-text detection, journal-readiness | Structure decisions |
| [SciSpace](03_scispace.md) | Literature | Freemium (Premium $12/mo annual) | Search & comprehension over 280M+ papers; write-with-citations; agent reviews | Final polish |
| [Overleaf](04_overleaf.md) | Production | Free tier | Collaborative LaTeX with venue templates | Reference management |
| [Zotero](05_zotero.md) | Library | Free/OSS | Collect → organize → cite → share; BibTeX export | Drafting prose |
| [Elicit](16_elicit.md) | Literature AI | Freemium (Pro $49/mo) | Systematic screening at scale (5,000 papers on Pro); extraction tables; 138M+ corpus | Citing without opening the underlying papers |
| [Consensus](17_consensus.md) | Literature AI | Freemium (Pro $20/mo) | Plain-language research questions → consensus statements with visible papers | Deep methodological detail |
| [Connected Papers](18_connected_papers.md) | Literature AI | Free 5 graphs/mo | Visual citation graph; Prior/Derivative Works lineage views | Exhaustive coverage — it's similarity-sampled, not complete |
| [Inciteful](19_inciteful.md) | Literature AI | Free | Network analysis from seeds or BibTeX; the two-seed Literature Connector | Polished presentation (plain interface) |
| [ResearchRabbit](20_researchrabbit.md) | Literature AI | Free (50 seeds) | Multi-paper collection discovery; alerts (RR+) | Single-paper deep mapping — use Connected Papers |
| [Rayyan](21_rayyan.md) | Review screening | Free core | Blind dual screening with conflicts; PRISMA counts | Extraction — pair with Covidence for that |
| [Scite](22_scite.md) | Citation checking | Freemium (Basic $20/mo) | Smart Citations: supporting/contrasting/mentioning per citation instance | Bibliography building |
| [Covidence](23_covidence.md) | Review platform | Subscription | End-to-end reviews: screening → extraction → RoB 2 → PRISMA | Solo unfunded reviews (check for an institutional license) |
| [DistillerSR](24_distillersr.md) | Review platform | Enterprise | Regulatory-grade review audit trails (21 CFR Part 11) | Individual researchers |
| [Jenni](25_jenni.md) | AI writing | Freemium (Plus $12/mo) | Academic-tone autocomplete, PDF chat, citations | Generating whole sections — disclosure policy applies |
| [Writefull](26_writefull.md) | Language polish | Freemium | Journal-trained language feedback; Overleaf-native; Revise returns Track Changes | Claim verification |
| [Looppanel](27_looppanel.md) | Interview AI | Solo $49/mo | Transcription + per-question Auto-Analysis + evidence-linked repository | Theme decisions — candidate codes only |
| [Marvin](28_marvin.md) | Interview AI | Free tier | Ask-AI across uploaded research data; AI notetaker | Findings — navigation only |
| [Powerdrill Bloom](29_powerdrill.md) | Interview AI | Free 1,000 credits/day | Multi-source synthesis; themes with representative quotes; deck export | Codebook/memo work |
| [Otio](30_otio.md) | Reading queue AI | Freemium (Go $18/mo annual) | Multi-file chat across the whole reading queue; structured extraction; citations back to sources | Screening — Elicit's job |
| [Scholarcy](31_scholarcy.md) | Paper extraction | Freemium (~$9-10/mo) | Structured summary cards, flashcards, Literature Matrix grid | Verifying claims — the full text is still the source |
| [Prolific](32_prolific.md) | Recruitment | Pay-as-you-go (+33.3% academic) | Vetted participants, 300+ filters, representative/quota sampling, $12/hr recommended pay floor | Convenience sampling dressed as purposive |
| [Whisper (local)](33_whisper.md) | Transcription | Free / open source | Privacy-first local ASR (~96 languages); audio never leaves the machine; diarization via add-ons | Skipping the human correction pass |
| ARES (parent repo) | Pipeline | Free (MIT) | 11 skills, 5 evaluators, 7 templates, 5 workflows — discipline end-to-end | Surface grammar fixes |

## The recommended stack (free-first)

1. **Discover & comprehend** — SciSpace; question-level checks on Consensus; graph view on Connected Papers (5/mo) or Inciteful (unlimited)
2. **Collect & manage** — Zotero
3. **Draft with discipline** — ARES skills (+ Ref-n-Write for the phrasebank, or Jenni for autocomplete)
4. **Produce** — Overleaf with the venue template (+ Writefull for Overleaf on the LaTeX source)
5. **Polish** — Paperpal's free tier or Writefull Revise
6. **Gate-check** — ARES evaluators (Novelty ≥70, Rigor ≥75, Clarity ≥80, Impact ≥75)

For a systematic review, insert between steps 1–2: Elicit or Rayyan for screening,
Scite for the contradiction check before gate-checking.

For an interview study, step 3 becomes: recruit with Prolific (32) → transcribe with local
Whisper (33) or a QDA add-on → QDA tool from 08-14 + a repository/first-pass tool from
27-29, all governed by the skill-11 permission table and disclosure paragraph.

Total cost of the recommended stack: **$0**. Every paid upgrade is optional throughput, not
capability.

*Core verified 5 November 2026; QDA rows verified 9 December 2026; literature-AI,
interview-AI, refreshed pricing, and the pipeline rows (Otio, Scholarcy, Prolific,
local Whisper) verified 10 December 2026.*
