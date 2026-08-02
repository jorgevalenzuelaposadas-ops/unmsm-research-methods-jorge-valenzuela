# Research Methods & Scientific Integrity in AI — Capstone

**Program:** Doctoral Program in Deep Technologies — UNMSM
**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Instructor:** Dr. Loveleen Gaur
**Author:** Jorge M. Valenzuela P.

---

## Overview

This repository is a single, version-controlled research artifact built across the 16 sessions of the course. It tells one coherent story: a research problem is defined, a paradigm and method are chosen for it, the literature is reviewed, a small reproducible ML pipeline is built and audited, ethics/data/bias are handled responsibly, a protocol is drafted and refined, and the process is reflected on.

**Research focus.** The doctoral work asks *how an enterprise-architecture (EA) metamodel should be extended to represent AI initiatives — in their dimensions of AI technology type and autonomy level — integrated with existing architectural domains, to support an explicit transformation roadmap toward AI-augmented and AI-native organisations.*

**The empirical artifact.** The reproducible pipeline operationalises an original survey — the **"AI Architecture Maturity Snapshot" (LatAm 2026, n=23)** — that maps real organisational AI initiatives onto the EA metamodel dimensions under study. It replaces the pedagogical stand-in dataset with the author's own primary research data.

---

## Repository structure

```
├── README.md                      # this file
├── Dockerfile                     # environment (python:3.11-slim base)
├── requirements.txt               # pinned dependencies
├── .dvc/                          # DVC config
│
├── 01_paradigm/                   # Session 1 — paradigm justification
│   └── paradigm_justification.md
├── 02_method/                     # Session 2 — method-fit matrix
│   └── method_fit_matrix.md
├── 03_protocol/                   # Sessions 3, 13, 15 — protocol versions
│   └── protocol_v0.1.md
├── 04_literature/                 # Session 4 — systematic review (PRISMA)
│
├── 05_pipeline/                   # Session 5 — the reproducible artifact
│   ├── notebook.ipynb            # survey-based binary classifier
│   ├── src/preprocess.py         # data prep module
│   ├── data/
│   │   ├── survey_latam_2026.csv         # analytical data (DVC-tracked)
│   │   └── raw/survey_latam_2026_raw.xlsx # original export (DVC-tracked)
│   └── *.png                      # visualizations
├── 06_repro_audit/                # Session 6 — reproducibility audit
│   └── reproducibility_audit.md   # audit of Borovac & Stantchev (2026)
├── 07_model_card/                 # Session 7 — documentation
│   ├── model_card.md
│   └── datasheet.md
│
├── 09_ethics/                     # Session 9 — ethics protocol
│   └── ethics_protocol.md
├── 10_data_mgmt/                  # Session 10 — data management plan
│   └── data_management_plan.md
├── 11_bias_audit/                 # Session 11 — bias audit (AIF360)
│   ├── bias_audit_report.md
│   └── bias_audit_chart.png
├── 12_integrity/                  # Session 12 — integrity
│   ├── retracted_paper_analysis.md
│   └── ai_use_policy.md
│
└── reflections/                   # reflective writing (author's own work)
    └── reflective_log.md
```

---

## The reproducible pipeline (`05_pipeline/`)

A small, honest, reproducible ML study — the point is rigor, not scale.

- **Data:** 23 survey responses; binary modelling working set of 22 after excluding one `AI-Native` response (n=1, insufficient for classification — documented as a boundary-case finding).
- **Task:** classify an organisation's transformation stage as **Traditional** vs **AI-Augmented** from 9 architectural/operational survey dimensions.
- **Models:** LogisticRegression and RandomForest, compared via 5-fold stratified cross-validation (the small sample makes the hold-out test set illustrative only).
- **Protected attribute:** `sector` (Q1), carried into the Session 11 bias audit.
- **Stack:** Git + DVC + MLflow + Docker; seed=42 set for Python/NumPy/scikit-learn.

> **Interpretation note.** With n=22, reported metrics are pilot-scale signals, not findings. Cross-validation mean ± std is the metric of record; any test accuracy of 1.0 on the 5-row hold-out is **not** a generalisation claim.

---

## Reproducing this study (the "stranger test")

```bash
# 1. Clone the repository
git clone <repo-url>
cd <repo>

# 2. Pull the DVC-tracked data
dvc pull

# 3. Build the environment
docker build -t unmsm-capstone .

# 4. Run the pipeline
docker run -it --rm -v "$(pwd):/project" unmsm-capstone jupyter lab
#    then open 05_pipeline/notebook.ipynb and run all cells

# 5. (optional) view experiment tracking
mlflow ui --backend-store-uri sqlite:///mlruns/mlruns.db
```

> **Current limitation:** the DVC remote is configured as a **local** store, so `dvc pull` works for the author but not yet for an external grader. A grader-accessible remote will be configured before final submission.

---

## Data & ethics notes

- The survey data contains **no personal identifiers** in the analytical set; the optional email field was removed before analysis to preserve analytical anonymity.
- Only aggregate statistics are reported — no raw rows are published — given small sector strata (académico n=1, público n=8).
- Full details: `09_ethics/ethics_protocol.md` and `10_data_mgmt/data_management_plan.md`.
- The LatAm dataset and the planned international English-language dataset are **separate comparative strata and must never be merged.**

---

## AI use & integrity

All AI-tool assistance in this repository follows the course Green/Amber/Red policy defined in `12_integrity/ai_use_policy.md`. Each document carries an AI Use Disclosure footnote. Red-zone content — research questions, core methodology, evaluative judgments, and the reflective log — is the author's own work. The incremental commit history is part of the reproducibility and integrity evidence.

---

## Status

| Deliverable | Session | Status |
|---|---|---|
| Paradigm justification | 1 | ✅ |
| Method-fit matrix | 2 | ✅ |
| Protocol v0.1 | 3 | ✅ |
| Systematic review (PRISMA) | 4 | ⬜ pending |
| Reproducible pipeline | 5 | ✅ |
| Reproducibility audit | 6 | ✅ |
| Model card + datasheet | 7 | ✅ |
| Ethics protocol | 9 | ✅ |
| Data management plan | 10 | ✅ |
| Bias audit | 11 | ✅ |
| Retracted paper analysis + AI policy | 12 | ✅ |
| Protocol v1.0 → v2.0 | 13–15 | ⬜ pending |
| Reflective log | 1–16 | ⬜ author's own work, in progress |
```
