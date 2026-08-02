# Personal AI Use Policy

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 12 — Scientific Integrity
**Deliverable:** `12_integrity/ai_use_policy.md`
**Scope:** This policy governs all AI-tool use across this repository and aligns with the course AI Tool Use Policy (Green / Amber / Red).

---

## 1. Purpose

This document states, honestly and in advance, where I draw the line on AI assistance in my doctoral research work, and how I disclose it. It is written to be verifiable against the repository's commit history and the AI Use Disclosure footnotes present in each document.

## 2. The three zones

### 🟢 Green — AI assistance permitted, acknowledged in a footnote

Uses where AI accelerates work without substituting my judgment:
- Brainstorming and outlining structure of documents
- Grammar, spelling, and language refinement (I write in English as a second language)
- Formatting documents into required templates (model card, datasheet, PRISMA layout)
- Scaffolding and boilerplate code (MLflow logging patterns, notebook structure, plotting)
- Tabulating or summarising numbers that **my own code** produced
- Explaining concepts, standards, or tool APIs to me

**Disclosure standard:** a footnote acknowledging the assistance. No prior approval needed.

### 🟡 Amber — AI assistance permitted with disclosure and a prompt trail

Uses that touch analytical substance but remain under my control and verification:
- Drafting prose for descriptive sections (methodology description, data documentation) that I then review and correct
- Executing technical computations on my data that I specify (e.g., running AIF360 metrics I chose)
- Structuring an analysis whose *conclusions* I supply

**Disclosure standard:** explicit AI Use Disclosure in the document, stating what was AI-assisted and affirming my review. Under time constraints I may extend Amber slightly, but always with disclosure.

### 🔴 Red — AI must NOT author this; it must be my own thinking

Uses that constitute the intellectual core of doctoral work:
- The research question, its framing, and its evolution
- The core methodology decisions (paradigm choice, method-fit rationale)
- Evaluative judgments and their justification (e.g., the moral choice in the bias audit to prioritise fidelity over parity; the reproducibility verdict on an audited paper)
- Conclusions, contributions, and the gap analysis
- **The reflective log in its entirety** — reflection is about *my* thinking; AI-generated reflection defeats its purpose

**Standard:** these must originate from me. Where AI provided structure or a starting draft that I then substantially rewrote and own, I disclose that the *judgment* is mine.

## 3. My red line — stated plainly

My red line is **the point where the intellectual claim becomes mine to defend in a viva**. If a committee could reasonably ask "why did you decide X?", then X must be my decision, in my words, defensible by me without the AI in the room. AI may help me *express* or *organise* that decision; it may not *make* it.

Drawing this line was not entirely comfortable. In practice I use an AI assistant heavily for scaffolding, formatting, and execution — and some of that work (for example, drafting a descriptive methodology section, or having the assistant run and tabulate a fairness metric) sits in the Amber zone in a way that earlier in my career I would have treated as simply "my work." Naming it as Amber, and disclosing it, is more honest than pretending the assistance did not happen.

## 4. What previously sat in a grey area, now named Amber

Being honest per the course's expectation: several things I would once have done silently now require disclosure under this policy.
- Using AI to draft the *first version* of a descriptive document (e.g., the datasheet) before editing — previously "just writing," now Amber.
- Having AI execute a computation I designed and tabulate the result — previously "just using a tool," now Amber because the assistant, not I, wrote the executing code.
- Language polishing of my own drafted prose — Green, but still acknowledged, because the course rewards the disclosure habit.

## 5. Verification mechanisms

- **AI Use Disclosure footnotes** appear in every document in this repo that received AI assistance.
- **Commit history** shows incremental development, not a single bulk upload, evidencing that the work was built over time.
- **Red-zone artefacts** (reflective log; the interpretive sections of the bias audit and reproducibility audit) are authored or substantially rewritten by me.

## 6. Alignment with course policy and CONCYTEC

This personal policy is a strict-or-equal application of the course Green/Amber/Red framework and is consistent with CONCYTEC scientific-integrity expectations: no fabrication, no falsification, honest disclosure of tool use, and accurate reporting including of limitations and negative findings.

## 7. AI Use Disclosure (for this document)

This policy was drafted with AI assistance to articulate the zone definitions and align them with the course framework. **The red line in Section 3 and the honest self-assessment in Sections 3–4 are my own** — an AI cannot decide where my red line is. Reviewed and approved by me. Disclosed per the policy it describes.
