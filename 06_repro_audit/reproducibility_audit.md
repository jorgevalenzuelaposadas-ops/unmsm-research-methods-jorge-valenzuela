# Reproducibility Audit — Borovac & Stantchev (2026)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 6 — Experimental Best Practices: Splits, Seeds & Statistical Rigor
**Deliverable:** `06_repro_audit/reproducibility_audit.md`

---

## 1. Paper audited

Borovac, N., & Stantchev, V. (2026). *A Novel Enterprise AI Classification Framework for Business Transformation: A Structured Literature Review and Integration of AI Types and Autonomy Levels.* **Information, 17**(7), 646. https://doi.org/10.3390/info17070646

**Study type.** Hybrid. The paper combines (a) a PRISMA 2020–based structured literature review, (b) a Design Science Research framework-construction using the Nickerson taxonomy-development method, and (c) a **computational pilot study** (Section 5) with two sub-studies: a case-based coding validation (Study A, n=20) and a multi-persona classification stress test (Study B). This mixed nature is important for the audit: the review/DSR portions are not model-training work, but the pilot study reports quantitative reliability metrics (Krippendorff's α, bootstrapped confidence intervals) that **are** auditable on the standard reproducibility rubric.

**Why this paper.** This is the primary theoretical anchor of my own doctoral research — its 6×6 matrix of AI technology types × autonomy levels is the classification instrument my metamodel-extension work builds upon and critiques. Auditing it serves a double purpose: it satisfies the Session 6 rubric and it directly informs my gap analysis (Section 6 below).

---

## 2. Rubric applied

Because the paper is a hybrid review + computational-pilot study rather than a conventional trained-model paper, the five standard rubric axes are applied to the **computational pilot study (Section 5)**, which is the empirical core, with a note where an axis maps more naturally onto the PRISMA review portion. Each criterion is scored **0 (absent) / 1 (partial) / 2 (fully reported)** with page/section evidence.

| # | Criterion | Score (0–2) | Evidence in paper |
|---|---|---|---|
| 1 | **Random seeds / determinism** | 1 | No numeric seed is reported. Determinism is instead pursued through a *locked rulebook v1.0* and *versioned, locked LLM prompts* filed at OSF (§5, §5.1.2). This is a reasonable analogue to seed control for an LLM-coding pipeline, but LLM inference is non-deterministic across runs and model versions, and no temperature/decoding parameters are reported. Partial credit: intent and locking present, numeric reproducibility not guaranteed. |
| 2 | **Data splits / sampling** | 1 | For a coding-reliability study the analogue of a "split" is the corpus sampling and the coder/adjudicator separation. The paper documents inclusion/exclusion criteria, stratification targets (industry, size, geography), and a coder→adjudicator→human-spot-check separation (§5.1.1–5.1.2). However, the reported metrics rest on **n=20 pilot cases**, not the planned ~240-case corpus; the human spot-check covers only **3/20 cases (15%)**. The sampling design is sound but the evidential base is a small pilot, not the full corpus. |
| 3 | **Statistical tests / reliability** | 2 | Reliability is quantified with **Krippendorff's α** on both axes (type α=0.809; level α=0.802) and on the combined T+L pair (α=0.628) (Table 5, §5.3). The choice of α (rather than raw agreement) is appropriate for inter-coder reliability. Study B adds pre-specified hypotheses with directional tests (§5.2). Fully reported. |
| 4 | **Confidence intervals / variance** | 2 | **Bootstrapped 95% CIs** are reported for every headline metric (nboot=2000, case-level resampling), e.g. type α CI [0.582, 1.000], level α CI [0.530, 0.935], T+L pair CI [0.395, 0.832] (Table 5). Study B reports a bootstrapped CI on the H6(c) divergence [+0.70, +1.50] (§5.2). This is above-average variance reporting — most ML papers omit CIs entirely (cf. Bouthillier et al., 2021). Fully reported. |
| 5 | **Compute / environment reported** | 1 | The specific models are named (Coder A: Claude Opus 4.7; Coder B: NVIDIA Nemotron 3 Super 120B; Adjudicator: Google Gemma 3 27B; Study B personas: Gemini 2.5 Flash Lite) and the free-tier APIs are acknowledged (§5.1.2, Acknowledgments). However, no API version pins, no access dates for the inference calls (only for the bibliographic APIs), no temperature/decoding settings, and no cost/runtime figures. Because these are hosted proprietary models whose weights change silently, the compute environment is **named but not pinned** — a stranger running the same prompts in 2027 would likely get different outputs. Partial credit. |

**Additional PRISMA-review reproducibility (bonus observation, not scored on the 5-axis rubric).** The literature-review portion is unusually transparent: stream-specific Boolean search strings (Table 1), OpenAlex API with access date (25 June 2026), record counts through each PRISMA stage (24,223 → 314 eligible → 28 anchor works, Figure 1), and an explicit substitution of OpenAlex for closed databases with a stated rationale. This is stronger reproducibility reporting than most PRISMA reviews I encountered in my own Session 4 review.

---

## 3. Overall reproducibility score

**Total: 7 / 10.**

| Axis | Score |
|---|---|
| Seeds / determinism | 1 |
| Splits / sampling | 1 |
| Statistical tests | 2 |
| Confidence intervals | 2 |
| Compute / environment | 1 |
| **Total** | **7 / 10** |

**Justification.** A 7/10 is a **high** score relative to the typical ML paper, and the paper earns it almost entirely on statistical honesty: it reports Krippendorff's α *with* bootstrapped confidence intervals *and* explicit verdicts, and it openly states where the CIs cross the pre-specified 0.70 threshold rather than hiding it (§5.3, §5.4). The OSF pre-registration (osf.io/6jnza, filed 12 May 2026, design decisions locked before results) is a strong integrity signal that most papers lack.

The score is held back from 8–9 by three reproducibility-limiting facts:

1. **The evidential base is a 20-case pilot, not the 240-case corpus.** The point estimates (α≈0.80) look strong, but the paper itself concedes the CIs are wide and dip below threshold; the **combined T+L pair α=0.628 fails the 0.70 target outright** (Table 5). The reproducible claim at present is "pilot-scale signal," not "validated instrument."

2. **The data is not yet available.** The coded corpus and the OSF package are under a **12-month embargo (lifts 12 May 2027)**; the Data Availability Statement says "no new data were created or analysed in the conceptual portion" and defers corpus release to publication. A stranger **cannot reproduce the reliability numbers today** — this is the single biggest reproducibility gap.

3. **Compute reproducibility is fragile by construction.** The pipeline depends on hosted proprietary LLMs (Claude, Nemotron, Gemma, Gemini) with no version pins and no decoding parameters. Re-running the locked prompts against updated model endpoints would not reproduce the reported α values. This is the LLM-era analogue of the hardware non-determinism problem — and it is arguably worse, because model endpoints change more often and less transparently than GPU floating-point behaviour.

**Net:** the paper is *honest and well-instrumented* about reproducibility but *not currently reproducible* in practice, because the data is embargoed and the compute substrate is unpinned proprietary inference. It scores well for transparency and statistical rigor, not for actual reproducibility-on-demand.

---

## 4. Does my own work have the same gaps? (self-audit)

The Session 6 discipline is to hold my own `05_pipeline` to the same rubric I just applied.

| Axis | Their paper | My `05_pipeline` |
|---|---|---|
| Seeds | Locked prompts, no numeric seed | **Numeric seed=42 set for Python/NumPy/sklearn** — I am stronger here |
| Splits | n=20 pilot, 15% human check | Stratified split + 5-fold CV, but **n=22 total** — I have the *same* small-sample problem, arguably worse |
| Statistical tests | Krippendorff's α | Accuracy/F1 with CV mean ± std — weaker; I report **no reliability coefficient and no significance test** |
| Confidence intervals | Bootstrapped 95% CIs | **I report CV std but no bootstrapped CIs** — they are stronger here |
| Compute | Named, unpinned LLMs | Pinned `requirements.txt` + Docker — I am stronger here |

**Honest conclusion.** My pipeline is stronger on seeds and environment pinning (I have a numeric seed and a pinned Docker image; they have unpinned proprietary LLMs), but **weaker on statistical rigor**: they report bootstrapped confidence intervals and a reliability coefficient, and I currently report only CV mean ± std. The auditing exercise surfaced a concrete fix for my own work: I should add bootstrapped CIs to my CV metrics before the final submission, and I share their exact small-sample weakness (n≈20) — my test-set metrics are as fragile as their pilot α CIs, which is precisely why I already flag `small_sample_warning_flag=1` in MLflow.

---

## 5. Reading published results differently after this unit

Two habits changed. First, I now read a headline reliability number (their α=0.809) together with its confidence interval ([0.582, 1.000]) before believing it — the point estimate looked conclusive, the interval shows it is not yet. Second, I now check *whether the data can actually be pulled today* before trusting a reproducibility claim; a pre-registration plus an embargo is a strong integrity signal but a weak reproducibility one, and those are not the same thing.

---

## 6. Implication for my research (gap-analysis link)

This audit reinforces, with citable evidence, the central gap my doctoral work targets. Borovac & Stantchev's 6×6 matrix is my primary theoretical anchor, and the audit shows that at present it is a **conceptually well-constructed but empirically pilot-stage classification instrument**: its reliability rests on n=20 LLM-coded cases with confidence intervals that cross threshold, its full 240-case validation and 250-interview empirical study are explicitly "in preparation," and its data is embargoed. This strengthens my positioning that the matrix is a **management-classification instrument not yet connected to enterprise architecture domains and not yet empirically validated at scale** — which is exactly the space my metamodel-extension contribution occupies. The audit does not weaken my reliance on the framework as a conceptual anchor; it sharpens the claim that operationalising and integrating it (my contribution) is the open work.

---

## 7. AI Use Disclosure

An AI assistant was used to (a) extract and tabulate the auditable facts (α values, confidence intervals, record counts, model names) from the source PDF, (b) structure this document against the five-axis reproducibility rubric, and (c) draft the prose of Sections 1–5 for my review. The **evaluative judgments** — the 0/1/2 scores on each axis, the 7/10 overall verdict and its justification, the self-audit comparison against my own pipeline, and the gap-analysis implication in Section 6 — were reviewed, corrected where necessary, and approved by me as the author. Under the course Green/Amber/Red policy, critical appraisal of a paper sits in the Amber/Red band; this disclosure records the assistance and affirms that the analytical position taken here is my own. The source paper was read in full; no metric is cited that is not present in the original.
