# Reflective Log

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Deliverable:** `reflections/reflective_log.md`

> ⚠️ **This is a scaffold, not content.** Per the course Reflective Writing Guide, reflective writing is Red-zone: it must be *my own thinking*, written in first person, in my own words. The prompts below are anchored to real decision points in *this* project to help me write — but the reflection itself is mine to write. AI assistance was limited to organising these prompts (disclosed). Target length across all entries: ~2,000–3,000 words. Commit each entry as I write it, so the commit dates evidence that I reflected *during* the course.

---

## Entry 1 — Unit I (Sessions 1–4): Paradigm, method, literature

*Structure: What happened → So what (what changed in my thinking) → Now what (consequence). Pick one or two genuine friction points, don't narrate every session.*

**Candidate friction points from my actual project (choose 1–2 to develop):**

- **The topic pivot.** My paradigm justification and method-fit matrix are built around CIRF (Cognitive Infrastructure Resilience Framework) — AI dependency and cognitive atrophy in Peruvian public/financial institutions. But my research question has since evolved toward *extending enterprise-architecture metamodels to represent AI initiatives*. Reflect: when and why did that shift happen? What did the CIRF framing not let me do that the metamodel framing does? Was the shift a loss, a refinement, or both? *(This is my strongest Entry-1 material — a real, documented evolution.)*

- **The method I wanted vs. the method that fit.** My matrix scored DSR, Case Study, Grounded Theory, and Mixed Methods. Did the method I was drawn to (DSR, because I'm an architect and like building artefacts) actually win on the criteria, or did Mixed Methods force itself in? How did it feel to let the matrix, rather than my preference, decide?

- **The systematic review and the anchor paper.** When I read Borovac & Stantchev (2026) closely for the reproducibility audit, did it confirm or unsettle what I thought my gap was? Did I find myself in a "citation echo chamber" around the same EA/AI-classification sources?

**Named tension to consider leaving open:** my paradigm doc still argues for a broad CIRF governance framework, but my actual empirical work (the survey) is narrower. Am I fully reconciled to the narrower scope, or does the CIRF ambition still pull at the work?

---

## Entry 2 — Unit II (Sessions 5–7): Reproducibility

*What surprised you, what broke.*

**Candidate friction points from my actual project:**

- **Replacing the pedagogical dataset with my real survey.** The pipeline started on Adult Census (a stand-in) and I switched it to my real n=23 survey because the professor asked for real data. What broke when I did? Reflect on the concrete problems: the **AI-Native n=1** problem that forced a 3-class → binary redesign; the **small-sample warning** (test acc=1.0 on 5 rows that means nothing); the realisation that my "results" are pilot-scale signals, not findings.

- **The UTF-8 / BOM incident.** The CSV showed corrupted accents in Excel and I worried the data was damaged. It wasn't — the data was fine, Excel was misreading it. Reflect: what did this teach me about the difference between a *display* problem and a *data* problem, and about not panicking at surface symptoms?

- **The DVC / Google Drive struggle.** Setting up reproducible data storage was harder than expected (gdrive OAuth blocked, fell back to local remote). Reflect: what did "make it reproducible for a stranger" actually cost, and did I fully achieve it? (Honest answer: not yet — my remote is local, the grader can't pull yet.)

- **Auditing Borovac & Stantchev.** I audited my own anchor paper and gave it 7/10. Does *my* pipeline have the same gaps I criticised? (I found it does share the small-sample problem, and I'm weaker on confidence intervals than they are.) Has this changed how I'll read reliability numbers from now on?

**Named tension:** the course wants a "stranger test" — clone, dvc pull, reproduce. My repo doesn't fully pass it yet (local DVC remote). Am I comfortable submitting something that's reproducible in principle but not yet in practice?

---

## Entry 3 — Unit III (Sessions 9–12): Ethics, data, bias, integrity

**Candidate friction points from my actual project:**

- **The bias audit moral choice.** My audit found a strong público/no-público disparity (DI=0.194). I chose to treat it as a *finding* about real-world public-sector lag, not a *bias* to mitigate away — even though Reweighing cleanly fixed it. Reflect on the impossibility-theorem framing: choosing fidelity over parity was a *moral* choice. Was it hard to make? Am I fully certain, or does the fact that my público sample is only n=8 leave me uneasy that I'm defending a sampling artefact as a finding? *(This is my strongest Entry-3 material.)*

- **The small-sector disclosure tension.** My ethics protocol surfaced that with académico n=1 and público n=8, disaggregated reporting could re-identify a respondent. Reflect: I promised anonymity, but my most interesting finding is sector-level. How do I honour both?

- **Writing my AI Use Policy.** Where exactly is my red line, and was it hard to draw? Did anything I'd done before (e.g., having the assistant draft a descriptive section, or run and tabulate a metric) now sit in the Amber zone? Be honest about the discomfort of naming assistance I'd previously have called "just my work."

- **The Peruvian / data-sovereignty framing.** Did thinking about Law 29733 and LatAm data sovereignty change how I see my own survey data — especially given my CIRF thread about cognitive infrastructure dependency on foreign AI providers?

**Named tension:** I'm defending a disparity as a real finding *and* admitting my sample can't rule out that it's a sampling artefact. That tension is honest — don't resolve it artificially.

---

## Entry 4 — Unit IV (Sessions 13–15): Writing, peer review

*Write after completing the protocol v1.0 → v2.0 cycle and the peer reviews. Candidate prompts (fill in once those sessions happen):*

- What was the hardest piece of peer feedback to receive? Was I right to push back, or right to accept it?
- Did reviewing others' protocols change how I saw my own?
- What is the single biggest difference between my protocol v0.1 and v2.0, and what caused it? *(My v0.1 already exists — the Session 3 outline. Track what changes.)*

---

## Synthesis — after Session 16

*The exit prompt: what is the single most important thing I learned, and what will I do differently in my research because of this course?*

**Candidate arc to trace (my own words required):**
- The movement from a grand governance framework (CIRF) to a narrow, empirically grounded, reproducible artefact (the survey + metamodel extension) — and whether that narrowing is maturity or compromise.
- Where I go next: expanding the survey internationally (separate dataset), building the ArchiMate instantiation, the ENIA 2026–2030 sovereign-cognitive-infrastructure thread.

---

## AI Use Disclosure

AI assistance was used **only** to organise these prompts and anchor them to real decision points in my project. **No reflective content was AI-generated** — per the course policy, the reflection in each entry is written by me, in my own words. This scaffold will be replaced by my own writing, entry by entry, committed as I go.
