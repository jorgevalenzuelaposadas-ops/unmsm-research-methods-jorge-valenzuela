# Retracted Paper Analysis — Feature-Selection Leakage in a High-Profile ML Study

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 12 — Scientific Integrity: Retractions & Publication Ethics
**Deliverable:** `12_integrity/retracted_paper_analysis.md`

---

## 1. The case

A widely cited 2017 neuroimaging study used machine learning on fMRI data to claim it could identify suicidal ideation in young people with approximately **91% accuracy**. The result was celebrated and heavily cited (over 250 citations). When independent researchers later attempted to reproduce it, they found **feature-selection data leakage**: the feature-selection step was performed on the *whole* dataset — including the held-out test data — before cross-validation, so information from the test set influenced which features the model used. After correcting this single methodological error, the model's predictive power collapsed toward chance. The paper was subsequently **retracted**.

*(This case is documented in the reproducibility literature, including Kapoor & Narayanan's 2023 survey of leakage across 17 scientific fields and subsequent connectome-based reproductions; I cite it here as a teaching case, not to re-litigate the original authors' intent.)*

## 2. What went wrong — mechanism

The failure was **not** fraud. It was a subtle, well-intentioned methodological error of a kind that is easy to commit:

1. Feature selection (choosing which brain-network features to feed the model) was run on the entire dataset.
2. Cross-validation was then applied *on top of* the already-selected features.
3. Because the test folds had already influenced feature selection, the "held-out" data was not truly held out. The model was, in effect, allowed to peek at the answers.
4. The reported 91% accuracy measured performance on data the pipeline had partially seen — an **overoptimistic** estimate that did not reflect true generalisation.

This is exactly the **train/test contamination** class of error emphasised in Session 6: *any* fitting step (imputation, scaling, feature selection) performed before the split leaks information.

## 3. Why it mattered

- **Scientific cost.** 250+ citations built partly on a result that did not hold; downstream work and possibly clinical hope were misdirected.
- **The result looked strong and was published in a reputable venue** — demonstrating that peer review does not reliably catch leakage, because the error is invisible in the reported numbers. The numbers looked excellent *because* of the error.
- **Consequence for the field.** The case became a canonical teaching example of why leakage is dangerous: it produces *persuasive, publishable, wrong* results.

## 4. What would have prevented it

- **Split first, then do everything else.** Feature selection, scaling, and imputation must be fit on the training fold only, inside each cross-validation loop.
- **Report the full pipeline**, including where feature selection sits relative to the split — a "model info sheet" (as proposed by Kapoor & Narayanan) makes this explicit.
- **Independent reproduction before high-profile claims** — the error was only caught when others re-ran the analysis.

## 5. Direct relevance to my own project — a leakage self-check

This case is uncomfortably close to my own work, and that is the point of analysing it. My `05_pipeline` classifier has a small sample (n=22) and performs feature encoding and a train/test split. I therefore audited my own pipeline against this exact failure:

| Leakage risk | My pipeline's status |
|---|---|
| Split done before preprocessing? | **Yes** — `train_test_split` is called before model fitting; encoders are `LabelEncoder` on categorical values (no target-dependent fitting). |
| Feature selection on whole data? | **No feature selection step** is performed; all 9 features are used, so this specific leak cannot occur. |
| Cross-validation contamination? | 5-fold CV re-fits the model inside each fold; no feature-selection step precedes it. |
| Target leakage in features? | Reviewed: no feature is a proxy for `transformation_stage`. `sector`, `autonomy_level`, etc. are independent architectural descriptors. |

**Honest residual risk.** My `LabelEncoder` is fit on the full dataset before the split. For nominal categories with no target dependence this does not leak *target* information, but it does mean the encoder "sees" all category values including those in the test rows. For this dataset the effect is negligible (encoding is just a label-to-integer map, not a learned transform), but the cleaner practice — which I will adopt before final submission — is to fit encoders inside the training fold. I flag this rather than hide it, because the whole lesson of this retraction is that the small, invisible step is the one that bites.

## 6. Integrity lesson (for reflective log)

The retracted paper was not the product of bad actors; it was the product of a subtle error that made results *look better*. That is the most dangerous kind of error, because the incentive structure of publication rewards the strong-looking number and does not reward the person who checks whether the number is real. The lesson I take is that scientific integrity is not mainly about resisting fraud — it is about building pipelines that make it hard to fool *yourself*, because the leakage that inflates your own results is the hardest to see.

## 7. AI Use Disclosure

An AI assistant helped identify this documented retraction case, verify its details via search, structure the analysis, and draft the prose. The self-audit of my own pipeline (Section 5) reflects my own code and my own judgment about its residual risks. Green/Amber zone; disclosed per course policy.
