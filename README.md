# UNMSM Research Methods Capstone Project

## Author
Jorge M. Valenzuela P.

## Program
Doctoral Program in Deep Technologies with focus on Artificial Intelligence and Emerging Technologies.

## Course
Research Methods and Scientific Integrity in AI and Advanced Technologies.

## Project Title
Extending Enterprise Architecture Metamodels for AI Initiative Mapping: A Design Science Research Approach Toward AI-Augmented and AI-Native Organizations.

## Research Question
How should an enterprise architecture metamodel be extended to represent AI initiatives — in their dimensions of AI technology type and autonomy level — integrated with existing architectural domains, to support the explicit definition of a transformation roadmap toward AI-augmented and AI-native organizations?

## Project Description
This repository contains the reproducible mini-study and research protocol developed as the capstone project for the Research Methods and Scientific Integrity in AI and Advanced Technologies course (UNMSM Doctoral Program in Deep Technologies).

The research addresses a structural gap in existing enterprise architecture metamodels: current EA frameworks lack native constructs for representing AI initiatives — predictive AI, generative AI, and AI agents — and their connections to existing architectural domains (business, application, data, and technology). This absence prevents organizations from diagnosing their current AI adoption state in architectural terms and from defining an integrated, cross-domain transformation roadmap toward AI-augmented or AI-native operating models.

The proposed contribution is a metamodel extension for enterprise architecture that introduces new stereotypes, relationship types, and viewpoints for AI initiatives, formally specified and instantiated in ArchiMate, and that leverages the Implementation & Migration layer to support explicit roadmap definition across organizational transformation plateaus (AS-IS → AI-augmented → AI-native).

The research follows a Pragmatic Mixed-Methods paradigm implemented through Design Science Research (DSR): a systematic literature review establishes the gap and requirements (Phase 1–2); a formal metamodel extension is designed and constructed (Phase 3); the artifact is demonstrated via institutional case studies in Peruvian public and financial sectors (Phase 4); and expert evaluation assesses utility, completeness, and applicability (Phase 5).

The capstone repository integrates the full research protocol with a reproducible ML pipeline that operationalizes the metamodel's diagnostic dimensions empirically, in accordance with the technical reproducibility standards of the course.

## Repository Structure
- `01_paradigm/`: paradigm justification.
- `02_method/`: method-fit matrix.
- `03_protocol/`: research protocol versions (v0.1 → v1.0 → v2.0).
- `04_literature/`: systematic review, PRISMA diagram, and gap analysis.
- `05_pipeline/`: reproducible ML pipeline.
- `06_repro_audit/`: reproducibility audit.
- `07_model_card/`: model card and dataset datasheet.
- `09_ethics/`: ethics protocol.
- `10_data_mgmt/`: data management plan.
- `11_bias_audit/`: bias audit report.
- `12_integrity/`: retracted paper analysis and AI use policy.
- `14_peer_review/`: peer reviews.
- `reflections/`: reflective log.
- `mlruns/`: MLflow tracking output.

## Reproducibility Goal
A reviewer should be able to clone this repository, pull the dataset using DVC, build the Docker image, run the notebook, and reproduce the main results.

---
*AI assistance was used for grammar and formatting in preparing this document, consistent with the course AI Use Policy (Green zone). Core research content represents the author's original intellectual contribution.*
