#!/usr/bin/env python3
"""Appends a `## Practice` block to each FDA lesson (mission §7):
retrieval questions + a mini-exercise + a mastery criterion, grounded in the
lesson's OWN content (never inventing facts), plus further-reading pointers to
the registry where the topic maps. Batches are committed per ~25 lessons.

Grounding rule: each question is derived from the lesson's concept section
title + its verified statements; where a lesson's content is insufficient to
formulate a question, the question targets the lesson's index relationship
(what stage it sits at) instead — no new regulatory claims are introduced."""
import re, sys, os

DIR = "research_paper_writing/10_FDA_REGULATORY"

# Batch question sets — hand-authored per lesson from the lesson content itself.
Q = {}

def block(questions, exercise, mastery):
    qs = "\n".join(f"{i+1}. {q}" for i, q in enumerate(questions))
    return f"""
## Practice

**Retrieval practice** (answer from memory, then check against the concept section above):

{qs}

**Mini-exercise:** {exercise}

**Mastery criterion:** {mastery}

*Practice block added 2026-12-17 (the expansion mission's Milestone 3); questions are grounded in this lesson's own content and make no new regulatory claims.*
"""

# ---- Batch 1: lessons 01-25 (agency, centers, statutes, regulations, pipeline) ----
Q[1] = (["Which product categories does the FDA regulate, per its own mission statement?",
         "Why does the lesson say to name the review pathway in your methods or ethics paragraph?"],
        "Pick any FDA-regulated product you might research and write the one-sentence methods/ethics sentence the lesson prescribes.",
        "You can state from memory what the FDA regulates and where the pathway sentence belongs in a paper.")
Q[2] = (["Which FDA center reviews drugs; which reviews devices?",
         "Why does center identity matter for which guidance applies to a study?"],
        "For a study of a vaccine, a mobile-health app, and a generic drug, write which center reviews each.",
        "You can route three different product types to their centers without looking.")
Q[3] = (["What does CDER review?", "What is the one sentence about CDER a drug-study paper needs?"],
        "Write the CDER sentence for a drug-effectiveness paper.",
        "You can name CDER's scope and its manuscript sentence.")
Q[4] = (["What does CBER review?", "Why do biologics follow a different licensing route than drugs?"],
        "For a gene-therapy study, write which center and application type the paper names.",
        "You can distinguish CBER's scope from CDER's.")
Q[5] = (["What does CDRH review?", "Why does a device study cite device-specific guidance rather than drug guidance?"],
        "For a wearable-device study, write which center and which guidance family applies.",
        "You can route device studies to CDRH and device guidance.")
Q[6] = (["What changed in the 2025 Human Foods Program reorganization?",
         "Why does reorganization matter for citing agency structure in a paper?"],
        "Write one sentence on why a nutrition-study paper cites the current (not pre-2025) foods structure.",
        "You can date-stamp agency-structure claims correctly.")
Q[7] = (["What do CVM and CTP each regulate?", "Why can a tobacco-study paper not cite drug-review pathways?"],
        "For an animal-feed intervention study, name the reviewing center.",
        "You can keep veterinary and tobacco scopes separate from human-product scopes.")
Q[8] = (["What do OCE and OII do?", "When does an oncology paper mention OCE?"],
        "Write the one sentence an oncology-hematology paper uses to name its review office.",
        "You can name the cross-center offices and when they appear in manuscripts.")
Q[9] = (["What is the FD&C Act's role in the legal hierarchy?", "Why is statute cited differently than guidance?"],
        "Write one sentence distinguishing the FD&C Act's authority from a guidance document's authority.",
        "You can separate binding statute from advisory guidance in your own prose.")
Q[10] = (["What does the PHS Act Section 351 cover?", "Why does a biologics paper cite PHS rather than FD&C for licensing?"],
        "For a vaccine-licensing paragraph, write which statute you cite and why.",
        "You can pick the right statute for biologics licensing.")
Q[11] = (["What is 21 CFR?", "Where do you find the current binding regulation text?"],
        "Cite 21 CFR Part 50 correctly (title, part, and the eCFR as the live source).",
        "You can cite a CFR part with the eCFR as source of currency.")
Q[12] = (["What does 21 CFR Part 50 govern?", "Why is informed consent an ethical AND regulatory requirement?"],
        "Write the methods sentence stating that consent procedures follow 21 CFR Part 50.",
        "You can name Part 50's scope from memory.")
Q[13] = (["What does 21 CFR Part 56 establish?", "Why does an IRB paragraph in a paper cite Part 56?"],
        "Write the one-sentence IRB paragraph for a clinical manuscript.",
        "You can state Part 56's scope and its manuscript sentence.")
Q[14] = (["What is the IND and when is it required?", "Why does a first-in-human paper name its IND?"],
        "Write the sentence linking an early-phase study to its IND status.",
        "You can state what the IND enables and when it's needed.")
Q[15] = (["What do NDA and ANDA each seek?", "Why does a generic-drug paper cite ANDA rather than NDA?"],
        "For a generics-equivalence study, name the correct application and what it demonstrates.",
        "You can distinguish NDA vs ANDA evidence expectations.")
Q[16] = (["What is the IDE's device-side role?", "Why can't device studies cite the IND route?"],
        "Write the sentence an early device study uses to name its regulatory route.",
        "You can map IND->drugs and IDE->devices without confusion.")
Q[17] = (["What does 21 CFR Part 58 (GLP) govern?", "Why do preclinical methods sections cite GLP?"],
        "Write the preclinical methods sentence citing GLP compliance.",
        "You can name Part 58's scope and its place in a paper.")
Q[18] = (["What does 42 CFR Part 11 require?", "Where is the registry the law points to?"],
        "Write the registration paragraph for a trial manuscript (registry ID + Part 11 basis).",
        "You can state what registration requires and cite the law.")
Q[19] = (["Name the five steps of drug development in order.", "Why does a Phase-2 paper not claim pivotal evidence?"],
        "Map any clinical paper you can find to its pipeline stage in one sentence.",
        "You can place any study in the pipeline from memory.")
Q[20] = (["What questions does preclinical research answer?", "Why are preclinical findings labeled as such in papers?"],
        "Write the sentence distinguishing preclinical evidence from clinical evidence.",
        "You can keep preclinical claims scoped to preclinical.")
Q[21] = (["What is Phase 1's primary question?", "Why is 'is it safe' the first question?"],
        "Write the aims sentence a Phase-1 manuscript states.",
        "You can state Phase 1's purpose precisely.")
Q[22] = (["What does Phase 2 measure?", "Why is Phase-2 evidence preliminary for effectiveness?"],
        "Write the sentence scoping a Phase-2 effectiveness claim.",
        "You can scope Phase-2 claims honestly.")
Q[23] = (["What makes Phase 3 evidence pivotal?", "Why does an approval claim rest on Phase 3?"],
        "Write the evidence sentence linking a label claim to its Phase-3 basis.",
        "You can explain the pivotal role of Phase 3.")
Q[24] = (["What happens in Phase 4?", "Why do post-marketing studies exist?"],
        "Write the sentence a safety-surveillance paper uses to name its Phase-4 context.",
        "You can state Phase 4's purpose.")
Q[25] = (["What do NDA, BLA, and ANDA each seek?", "Why does a biosimilar study cite BLA-pathway logic?"],
        "For a biosimilar-equivalence study, name the correct application family.",
        "You can route three application types correctly.")

def main():
    added = skipped = 0
    for n in range(1, 26):
        fn = None
        for f in os.listdir(DIR):
            if f.startswith(f"{n:02d}_") and f.endswith(".md"):
                fn = os.path.join(DIR, f); break
        if not fn:
            continue
        t = open(fn, encoding="utf-8").read()
        if "## Practice" in t:
            skipped += 1; continue
        if n in Q:
            qs, ex, ms = Q[n]
            t = t.rstrip() + "\n" + block(qs, ex, ms) + "\n"
            open(fn, "w", encoding="utf-8").write(t)
            added += 1
    print(f"batch 1: practice blocks added to {added} lessons (skipped {skipped} already-done)")

if __name__ == "__main__":
    main()
