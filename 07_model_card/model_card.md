# Model Card — AI Architecture Maturity Classifier (LatAm 2026)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 7 — Documentation (Model Card + Dataset Datasheet)
**Deliverable:** `07_model_card/model_card.md`
**Format basis:** Mitchell et al. (2019), *Model Cards for Model Reporting*

---

## 1. Model details

- **Developed by:** Jorge M. Valenzuela P. (UNMSM doctoral research, CPSTECH).
- **Model date:** August 2026.
- **Model type:** Supervised binary classifier. Two algorithms trained and compared — `LogisticRegression` (C=1.0, max_iter=1000) and `RandomForestClassifier` (n_estimators=100, max_depth=3).
- **Training framework:** scikit-learn; reproducibility stack Git + DVC + MLflow + Docker.
- **Random seed:** 42 (set for Python, NumPy, scikit-learn).
- **Version:** 1.0 (pilot, aligned with survey dataset `survey_latam_2026.csv`).
- **License / access:** Private research repository; not publicly released.

## 2. Intended use

- **Primary intended use.** A **pedagogical and exploratory** artefact demonstrating a reproducible ML pipeline over the "AI Architecture Maturity Snapshot" survey. It classifies an organisational AI initiative as **Traditional** or **AI-Augmented** based on nine architectural/operational survey dimensions.
- **Primary intended users.** The author and course evaluator (Dr. Loveleen Gaur), as evidence of reproducibility practice.
- **Out-of-scope uses.** This model is **not** intended for real decision-making about any organisation's AI maturity, procurement, or investment. With n=22 it has no generalisation guarantee. It must not be used to rank, certify, or benchmark real institutions, nor deployed in any operational setting.

## 3. Factors

- **Relevant factors.** Institutional **sector** (Q1: private non-financial, public/government, regulated financial, academic) is the designated **protected attribute** for the Session 11 bias audit. Other factors: AI technology type, autonomy level (L1–L6), external-provider dependency.
- **Evaluation factors.** Metrics are reported overall; sector-disaggregated performance is deferred to the Session 11 bias audit, where the sample size per sector is examined explicitly.

## 4. Metrics

- **Model performance measures.** Accuracy and F1 (binary), reported as **5-fold stratified cross-validation mean ± std** on the training set; test-set metrics reported as illustrative only.
- **Decision threshold.** Default 0.5.
- **Approaches to uncertainty.** Cross-validation standard deviation is the primary uncertainty signal. An MLflow flag `small_sample_warning_flag=1` is logged on every run to mark that the sample is too small for reliable point estimates.

| Model | CV accuracy | CV F1 | Test acc (n=5) |
|---|---|---|---|
| LogisticRegression | 0.783 ± 0.194 | 0.800 ± 0.163 | 1.000 (illustrative) |
| RandomForest | 0.783 ± 0.194 | 0.800 ± 0.163 | 1.000 (illustrative) |

> **Interpretation caution.** The test accuracy of 1.000 is computed on **5 rows** and is **not** a generalisation claim. The CV mean ± std is the only metric to be cited. The large std (±0.19) reflects small-sample variance, not model instability.

## 5. Training data

See the accompanying **Dataset Datasheet** (`07_model_card/datasheet.md`). In brief: 22 survey responses (binary working set), 9 categorical/ordinal features, target `transformation_stage`. The AI-Native class (n=1) was excluded from the classifier and documented as a boundary-case finding.

## 6. Evaluation data

Same distribution as training data (single survey, stratified 80/20 split + 5-fold CV). No external evaluation set exists; the international English-language survey, when deployed, will be analysed **separately** and must never be merged with this LatAm dataset.

## 7. Quantitative analyses

- **Feature importance (RandomForest).** Top drivers: `business_capability` (0.24), `sector` (0.22), `reversibility` (0.12). The prominence of `sector` motivates the Session 11 bias audit.
- **Disaggregated results.** Not reported here beyond feature importance; sector-level selection-rate disparities are measured formally in Session 11.

## 8. Ethical considerations

- Respondents answered anonymously; the optional email field (report opt-in) was **dropped before analysis** to preserve analytical anonymity (see Datasheet §Collection).
- The model could, if misused, be read as "scoring" an organisation's maturity. The out-of-scope statement (§2) exists specifically to prevent that misreading.
- Sector is both a predictor and a protected attribute — an intentional tension examined in the bias audit rather than hidden.

## 9. Caveats and recommendations

- **n=22 is the dominant caveat.** Every metric must be read as pilot-scale.
- **AI-Native absent (n=1).** The model cannot distinguish AI-Native organisations; this is a limitation *and* a finding about current LatAm AI maturity.
- **Recommendation.** Re-train and re-evaluate once the international survey expands the sample; add bootstrapped confidence intervals to the CV metrics before final submission.

## 10. AI Use Disclosure

This model card was drafted with AI assistance to structure the content against the Mitchell et al. (2019) template and to tabulate metrics produced by my own pipeline. All reported numbers were computed by my `05_pipeline` code; the design decisions (binary target, protected-attribute choice, out-of-scope boundaries) are my own. Green/Amber zone; disclosed per course policy.
