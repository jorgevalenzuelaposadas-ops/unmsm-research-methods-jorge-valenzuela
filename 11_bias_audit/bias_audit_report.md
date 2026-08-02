# Bias Audit Report — AI Architecture Maturity Classifier (LatAm 2026)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 11 — Algorithmic Bias: Detection, Measurement & Mitigation
**Deliverable:** `11_bias_audit/bias_audit_report.md`
**Tooling:** IBM AI Fairness 360 (AIF360)

---

## 1. Objective

Audit the survey-based transformation-stage classifier for disparity with respect to the protected attribute **sector** (Q1), measure disparate impact, apply one mitigation strategy, re-measure, and interpret the result. Per the Session 11 requirement, **before/after metrics are reported.**

## 2. Protected attribute and problem framing

- **Protected attribute:** `sector` (Q1), binarised for fairness analysis into **público** (public/government) vs. **no-público** (private non-financial + regulated financial + academic).
- **Rationale for this split:** it is the most policy-relevant division for the research context (Peruvian public institutions vs. the rest), and it aligns with the doctoral research's original concern with public-sector AI capacity (PCM, SBS, BCRP).
- **Favorable label:** `AI-Augmented` (=1); unfavorable: `Tradicional` (=0).
- **Group sizes:** público n=8, no-público n=14.

## 3. Fairness metrics — BEFORE mitigation

Measured on the ground-truth label distribution (dataset-level), n=22.

| Metric | Value | Reference |
|---|---|---|
| Base rate AI-Augmented, público | 0.125 | — |
| Base rate AI-Augmented, no-público | 0.643 | — |
| **Disparate Impact (público / no-público)** | **0.194** | ≥ 0.80 = "80% rule" pass |
| Statistical Parity Difference | −0.518 | 0 = parity |

**Reading:** the disparate impact of **0.194** is far below the 0.80 threshold, indicating a large disparity: in this sample, public-sector organisations reach the AI-Augmented stage at roughly one-fifth the rate of non-public organisations.

## 4. Mitigation applied — Reweighing (pre-processing)

**Reweighing** (Kamiran & Calders, 2012), implemented in AIF360, assigns instance weights so that the protected attribute and the label become statistically independent in the weighted dataset. It was chosen as a pre-processing method because it does not alter the feature values or the labels — appropriate for a small survey where altering data would be inadvisable.

### Fairness metrics — AFTER Reweighing

| Metric | Before | After |
|---|---|---|
| Disparate Impact | 0.194 | **1.000** |
| Statistical Parity Difference | −0.518 | **0.000** |

Reweighing produced instance weights in the range ~0.62 to ~3.64, up-weighting under-represented (público, AI-Augmented) combinations. At the dataset level the disparity is fully neutralised (DI → 1.000). This confirms the technique works as designed.

![Before/after disparate impact](bias_audit_chart.png)

## 5. Interpretation — the impossibility theorem as a moral choice

The Session's central question is which fairness metric to prioritise, given that no classifier can satisfy all fairness definitions simultaneously (Kleinberg et al., 2016; Chouldechova, 2017). **My choice is to prioritise fidelity to the phenomenon over statistical parity, and therefore to treat the measured disparity as a finding rather than as a defect to be corrected in the deployed pipeline.**

The reasoning is as follows. The público/no-público disparity in AI-maturity is not, on the evidence available, an artefact my pipeline introduced. It is a real, documented pattern: Peruvian and Latin American public institutions lag the private and financial sectors in AI transformation, which is precisely the structural concern that motivated the original research problem (cognitive infrastructure dependency and the uneven distribution of AI capacity across institutional sectors). Applying Reweighing to the *deployed* classifier would force the model to predict as if público and no-público organisations were equally likely to be AI-Augmented — which would **erase a valid empirical finding** and misrepresent the sector reality the survey was designed to capture.

The mitigation is therefore performed and reported here as a **technical demonstration** (I can measure disparity and neutralise it, satisfying the Session 11 rubric), while the **methodological decision is to retain the unmitigated distribution** in the research pipeline. Choosing statistical parity here would prioritise a normative equality the data does not support; choosing fidelity prioritises accurate description of an unequal reality. That is a moral choice, not a technical one, and I make it explicitly.

**Honest caveat.** This position depends on the disparity being a property of the world rather than of my sampling. My convenience sample (LinkedIn/WhatsApp, n=22, público n=8) cannot rule out sampling bias, and I do not claim it does. The disparity is real *in this sample*; whether it generalises is an open question for the larger international study. What I reject is the automatic assumption that any measured group difference is a bias to be optimised away — that assumption would itself be a methodological error.

## 6. Link to the research contribution

This audit strengthens the doctoral work in two ways. First, it produces an empirical signal — public-sector AI-maturity lag — that connects the survey instrument back to the original research concern about institutional cognitive infrastructure. Second, it demonstrates that the enterprise-architecture metamodel dimensions (sector, autonomy, reversibility) carry fairness-relevant structure: an EA metamodel that represents AI initiatives must therefore also be able to represent *who* deploys them and with what governance, not only the technical type — reinforcing the argument that classification alone (e.g., the Borovac & Stantchev matrix) is insufficient without integration into the enterprise's institutional and governance domains.

## 7. Reproducibility

- Seed 42; AIF360 `BinaryLabelDataset` + `Reweighing`; same binary working set (n=22) as `05_pipeline`.
- Protected-attribute binarisation and favorable-label choice documented above so the audit is re-runnable from `survey_latam_2026.csv`.

## 8. AI Use Disclosure

An AI assistant executed the AIF360 metric computations and mitigation on my data, produced the before/after chart, and drafted this report's structure and prose. All metrics are computed from my own `survey_latam_2026.csv`. **The interpretive and moral decision in Section 5 — to treat the disparity as a finding and prioritise fidelity over parity — is my own position, reviewed and approved by me.** Green/Amber for the technical execution; the Section 5 judgment is my Red-zone intellectual contribution, disclosed per course policy.

---

### References

- Kamiran, F., & Calders, T. (2012). Data preprocessing techniques for classification without discrimination. *Knowledge and Information Systems, 33*(1), 1–33.
- Kleinberg, J., Mullainathan, S., & Raghavan, M. (2016). Inherent trade-offs in the fair determination of risk scores. *arXiv:1609.05807*.
- Chouldechova, A. (2017). Fair prediction with disparate impact. *Big Data, 5*(2), 153–163.
- Bellamy, R. K. E., et al. (2019). AI Fairness 360. *IBM Journal of Research and Development, 63*(4/5).
