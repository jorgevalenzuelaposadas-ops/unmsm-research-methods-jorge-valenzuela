# Dataset Datasheet — AI Architecture Maturity Snapshot (LatAm 2026)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 7 — Documentation (Model Card + Dataset Datasheet)
**Deliverable:** `07_model_card/datasheet.md`
**Format basis:** Gebru et al. (2021), *Datasheets for Datasets*

---

## Motivation

- **For what purpose was the dataset created?** To empirically ground a doctoral research question on extending enterprise architecture metamodels to represent AI initiatives. The survey captures, for a described AI initiative, its AI technology type, autonomy level, affected business capability, integration pattern, oversight mechanism, reversibility, and the organisation's overall transformation stage.
- **Who created it and who funded it?** Jorge M. Valenzuela P., as part of UNMSM doctoral research; no external funding.

## Composition

- **What do the instances represent?** Each row is one **respondent's description of a single AI initiative** in their organisation, plus their assessment of the organisation's overall AI transformation stage.
- **How many instances?** **23** complete responses (full dataset). The modelling working set is **22** after excluding one AI-Native response (see below).
- **What data does each instance consist of?** A timestamp plus 10 survey answers (Q1–Q10), all categorical or ordinal. No free-text, no images, no personal identifiers in the analytical set.
- **Is there a label / target?** Yes — Q10 `transformation_stage`. Full distribution: Traditional 12, AI-Augmented 10, AI-Native 1.
- **Feature summary (analytical columns):**
  - `sector` (Q1) — private non-financial 10, public/government 8, regulated financial 4, academic 1. **Protected attribute.**
  - `ai_tech_type` (Q2) — combination-of-types 7, generative 6, conversational 4, agents 3, predictive 3.
  - `autonomy_level` (Q3) — ordinal L1–L6 (L1:11, L2:4, L3:1, L4:4, L6:3; L5 absent).
  - `business_capability` (Q4), `external_dependency` (Q5), `data_type` (Q6), `app_integration` (Q7), `human_oversight` (Q8), `reversibility` (Q9).
- **Is any instance missing data?** No missing values in Q1–Q10 (0 nulls). The optional email field (Q11) was blank for 19 of 23 and was removed entirely.
- **Are there errors, noise, or redundancies?** Self-reported survey data carries inherent subjectivity (respondent interpretation of "autonomy" or "transformation stage"). One free-text business-capability answer ("Están en prototipo", "Aprendizaje") sits outside the intended options — retained as-is, not corrected.

## Collection process

- **How was the data collected?** Via a Google Forms questionnaire (Spanish) distributed through the author's professional networks (LinkedIn, WhatsApp) in Latin America.
- **Over what time frame?** 7–23 July 2026.
- **Who collected it?** The author.
- **Were respondents informed and was consent obtained?** Respondents voluntarily completed an anonymous form. The form stated that the optional email (for receiving an aggregate report) would be **managed separately from responses to preserve analytical anonymity and used for no other purpose**.
- **Ethical review.** A formal ethics protocol (Belmont + CONCYTEC) is drafted in Session 9 (`09_ethics/`); a data management plan (FAIR + Peru Law 29733) in Session 10 (`10_data_mgmt/`).

## Preprocessing / cleaning / labeling

- **What preprocessing was done?** (1) Columns renamed to short analytical keys. (2) Q3 autonomy converted from label ("L1 Asistiva…") to ordinal integer (1–6). (3) Q10 mapped to clean labels (Traditional / AI-Augmented / AI-Native). (4) Optional email column dropped. (5) File saved as UTF-8 with BOM for correct accented-character display.
- **Was the raw data saved?** Yes — the original Google Forms export is retained as `05_pipeline/data/raw/survey_latam_2026_raw.xlsx`, tracked with DVC.
- **AI-Native exclusion.** The single AI-Native response (n=1) was removed from the classifier working set because a class with one instance cannot be split, trained, or evaluated. It is preserved in the notebook (`df_ai_native`) and documented as a boundary-case finding.

## Uses

- **What (other) tasks could the dataset be used for?** Descriptive analysis of AI-adoption patterns across LatAm sectors; a measurement frame for the enterprise-architecture metamodel dimensions under study.
- **Is there anything that should NOT be done with it?** It must **not** be merged with the future English-language international survey (separate comparative strata). It must **not** be used to profile, rank, or identify any individual respondent or organisation. With n=23 it must not be treated as representative of any population.

## Distribution

- **Will the dataset be distributed?** No. It is held in a private research repository, tracked with DVC (local remote at present; a grader-accessible remote will be configured before final submission).
- **Copyright / terms?** Author-owned research data; not licensed for redistribution.

## Maintenance

- **Who maintains it and how?** The author. Versioned via DVC; the pointer `survey_latam_2026.csv.dvc` records the exact data hash.
- **Will it be updated?** The LatAm dataset is treated as a fixed pilot sample. Expansion happens through a *separate* international dataset, not by appending to this one.

## AI Use Disclosure

This datasheet was drafted with AI assistance to organise the content against the Gebru et al. (2021) template and to summarise distributions computed from my own data. All counts are from `survey_latam_2026.csv`; the collection design, consent wording, and exclusion decisions are my own. Green/Amber zone; disclosed per course policy.
