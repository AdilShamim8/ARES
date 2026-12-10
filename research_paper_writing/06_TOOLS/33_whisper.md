# Whisper (open-source local) — privacy-first interview transcription

| | |
|:---|:---|
| **Developer** | OpenAI (open-source models); local deployments via whisper.cpp, faster-whisper, and app wrappers |
| **URL** | <https://github.com/openai/whisper> |
| **Cost (Dec 2026)** | $0 license — open source (MIT), runs on your own hardware: no per-minute fees, no audio leaving your machine. The equivalent hosted OpenAI API rates for comparison: whisper-1 $0.006/min ($0.36/h; scheduled for shutdown 26 Feb 2027); gpt-transcribe $0.0045/min ($0.27/h); gpt-live-transcribe $0.017/min. "Free" local still costs compute — a GPU or patient CPU time |
| **Platform** | Local CLI / desktop apps / self-hosted; ~96 languages; diarization via add-on pipelines (e.g., pyannote) |

## What it covers

Per the Whisper release and the 2026 pricing comparisons (checked 10 Dec 2026): robust speech-to-text trained on 680,000 hours of multilingual audio, runnable entirely locally — meaning consent-sensitive recordings never touch a vendor's servers. Open-source tooling around it (whisper.cpp for CPU, faster-whisper for GPU) makes a 10-hour interview set a one-evening local job.

## Why it is recommended here

Interview ethics decides this one: IRBs increasingly ask *where* audio is processed. A local Whisper pipeline keeps recording, transcription, and analysis on the researcher's machine — the answer consent forms and ethics modules want. Against the QDA add-on transcription rates (NVivo $11.20/h, MAXQDA $7.50/h, Quirkos $0.30/h for hosted batches), local Whisper's marginal cost is compute only — and the permission table's correction protocol still applies to every transcript.

## How to use it with ARES

- Transcribe locally with Whisper + a diarization pass; then the human correction protocol from `ai_assisted_analysis.md` (module 7): meaning-critical passages verified line-by-line against audio before any coding
- State the pipeline in the methods' AI-use paragraph: "automatic transcription was performed with [local Whisper variant]; transcripts were corrected against audio by [who]"
- Keep timestamps on — they make the correction pass and quote-locating during COREQ reporting painless

## Pair it with

- The AI-assisted analysis rules (`../../skills/11_interview_excellence/ai_assisted_analysis.md`) — the disclosure paragraph this pipeline needs
- Quirkos ([`11_quirkos.md`](11_quirkos.md)) — the QDA side that also prices transcription cheaply
- Prolific ([`32_prolific.md`](32_prolific.md)) — upstream participant recruitment

## Sources (checked 10 Dec 2026)

- <https://openai.com/index/whisper> — the model release, training data, MIT license
- OpenAI API pricing (via 2026 rate guides, checked 9 Dec 2026) — whisper-1 $0.006/min; gpt-transcribe $0.0045/min; legacy shutdown 26 Feb 2027
- Quirkos 2026 QDA pricing survey — hosted transcription rates for the comparison
