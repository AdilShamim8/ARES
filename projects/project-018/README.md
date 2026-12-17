# Project 018 — Small transformer implementation

**Status: executed and verified (2026-12-17).** Results in `results.json`; reproduction: `python3 scripts/run_p018.py` (seeds fixed).

## The question

What does building attention from matrices teach that reading about it cannot?

## Learning objectives

1. Implement scaled dot-product attention from its formula, and watch its rows normalize to a valid distribution.
2. Assemble the standard blocks (embeddings, positional, attention, MLP, residual, LM head) and count parameters honestly.
3. Train a few steps on CPU and read a loss curve as evidence of machinery — not of language-model quality.

## Prerequisites

Academy Day 44 (the ML map); comfort with matrix multiply. B09 (registry, metadata-verified) is the further-reading pointer — **this project's code is original**, not the book's.

## The implementation

Pure NumPy, one layer, single head, d=32, ctx=16, 46-char vocabulary on a synthetic repeating corpus (**educational; no claims about real language-model quality**). Training uses a hand-rolled SGD on the LM-head path (documented limitation below).

## The executed results (2026-12-17)

- **Loss: 2.624 → 1.978 over 300 steps (24.6% reduction)** on the held-loop corpus
- Attention rows sum to 1.0 (softmax verified numerically): **True**
- Parameter count: **9,696** — small enough to hold in one's head, which is the pedagogical point
- Runtime: seconds, CPU

## Interpretation

The loss curve shows the machinery learns the corpus's repetition — the reduction is evidence the gradient flows, not that a language model emerged. The parameter count is the architecture's honest scale: a 9.7k-parameter object with one head and one layer is a diagram you can step through by hand, exactly the resolution a learner needs before touching a framework.

## Limitations

- Hand-rolled update on the LM-head path; full-graph backprop is the stated extension (the loss curve reflects this educational update, not a production trainer).
- One head, one layer, toy corpus — architecture pedagogy, explicitly not a benchmark claim.
- No tokenizer beyond character identity (B09's BPE territory is further reading).

## Extension exercises

1. Implement the full backprop through attention (the q/k/v chain) and compare the loss curve against this record.
2. Add a second head; concatenate, project, and count the new parameters.
3. Replace the hand update with 10 lines of JAX/PyTorch and verify the loss trajectory matches.

## References

- Academy Day 44 (repository) — the ML map this project implements.
- B09 Build a LLM From Scratch (registry: metadata verified, no full-text review claimed) — further reading only.
