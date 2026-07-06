# Method Fit Matrix

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies – UNMSM
**Author:** Jorge M. Valenzuela P.

---

## 1. Research Problem

Enterprise architecture metamodels — including the most widely adopted open notation standard — do not provide native constructs for representing AI initiatives, their technological characteristics, or their varying degrees of operational autonomy. As a result, EA practitioners cannot model AI initiatives with the same architectural precision applied to traditional application components, data assets, or technology infrastructure.

This absence creates a structural gap with two concrete consequences. First, organizations cannot diagnose their current AI adoption state in architectural terms. Second, they cannot define integrated, cross-domain transformation roadmaps that connect AI initiative portfolios to existing business, application, data, and technology layers.

The research seeks to address this gap by extending an enterprise architecture metamodel with new stereotypes, relationship types, and viewpoints for AI initiatives — formally specified and instantiated in ArchiMate — and by leveraging existing metamodel constructs to support the explicit definition of transformation roadmaps toward AI-augmented and AI-native organizational states.

---

## 2. Candidate Research Methods

The following methodological alternatives were evaluated against the research problem.

---

### Method A: Design Science Research (DSR)

**Purpose:** To design and evaluate an artifact capable of solving a recognized and consequential real-world problem.

**Potential Contribution:** Construction and evaluation of a formal EA metamodel extension — new stereotypes, relationship types, viewpoints, and an ArchiMate profile — enabling practitioners to model AI initiative portfolios and transformation roadmaps.

**Strengths:**
- The artifact IS the research contribution — directly aligned with the objective of producing a deployable modeling extension.
- Supports iterative construction and refinement cycles.
- Strong precedent in Information Systems and Enterprise Architecture research.
- Evaluation criteria (utility, novelty, rigor, applicability) match the type of contribution being made.

**Limitations:**
- Requires empirical validation beyond formal specification.
- Evaluation of utility depends on practitioner judgment, introducing interpretive elements.

---

### Method B: Case Study Research

**Purpose:** To investigate a phenomenon within its real-world institutional context.

**Potential Contribution:** Understanding how organizations currently model (or fail to model) AI initiatives in their architecture practice, and what modeling capabilities practitioners actually need.

**Strengths:**
- Rich contextual understanding of practitioner needs and organizational constraints.
- Suitable for demonstration of the metamodel extension in realistic settings.
- Enables evidence-based requirements derivation from real EA programs.

**Limitations:**
- Does not produce a formal metamodel specification.
- Limited generalizability across organizational contexts.
- Supports the research but cannot be the primary method.

---

### Method C: Grounded Theory

**Purpose:** To generate theory from empirical observations.

**Potential Contribution:** A theoretical explanation of why EA metamodels fail to represent AI initiatives and how practitioners adapt informally.

**Strengths:**
- Appropriate for emergent phenomena with limited prior theorization.
- Supports theory generation from practitioner experience.

**Limitations:**
- Does not produce a formal metamodel artifact.
- Not aligned with the primary objective of designing a reusable modeling extension.
- Time-intensive relative to the contribution it would make to this specific problem.

---

### Method D: Mixed Methods Research

**Purpose:** To integrate quantitative and qualitative evidence within a single research design.

**Potential Contribution:** Combining formal metamodel requirements analysis (analytical/quantitative) with interpretive practitioner validation (qualitative), enabling both rigorous specification and contextual evaluation.

**Strengths:**
- Comprehensive: supports requirements derivation, artifact construction, and evaluation in an integrated design.
- Enables triangulation between formal analysis and expert judgment.
- Aligns with a pragmatic epistemological stance.

**Limitations:**
- More complex research design.
- Requires coordination across multiple data collection strategies and analytical approaches.

---

## 3. Method Evaluation Matrix

| Evaluation Criterion                         | DSR    | Case Study | Grounded Theory | Mixed Methods |
| -------------------------------------------- | ------ | ---------- | --------------- | ------------- |
| Establish metamodel extension requirements   | Medium | High       | Medium          | High          |
| Formally specify new constructs and relations| High   | Low        | Low             | Medium        |
| Demonstrate applicability in real contexts   | High   | High       | Low             | High          |
| Validate utility with EA practitioners       | High   | Medium     | Low             | High          |
| Produce deployable modeling artifact         | High   | Low        | Low             | Medium        |
| Alignment with research problem              | High   | Medium     | Low             | High          |
| Doctoral-level contribution                  | High   | Medium     | High            | High          |

---

## 4. Selected Methodological Approach

The research adopts a combination of:

- **Pragmatism** (research paradigm)
- **Design Science Research** (primary methodology)
- **Mixed Methods Research** (evaluative and empirical complement)

No single methodology is sufficient to address the research problem in full.

**Design Science Research** enables:
- Construction of the core artifact — the formal metamodel extension.
- Iterative design and refinement cycles.
- Evaluation using established DSR quality criteria (utility, novelty, rigor, applicability).

**Mixed Methods Research** enables:
- Requirements derivation through systematic literature review (analytical) and expert interviews (qualitative).
- Demonstration of the artifact via institutional case studies.
- Triangulation between formal metamodel evaluation and practitioner-based utility assessment.

This combination allows the research to move from problem diagnosis through formal specification to demonstrated applicability — covering all three dimensions that a doctoral-level DSR contribution requires.

---

## 5. Proposed Research Design

### Phase 1 — Literature Review and Gap Analysis

**Activities:**
- Systematic literature review (PRISMA 2020) of EA metamodeling, AI classification frameworks, and enterprise AI governance.
- Analysis of ArchiMate 3.2 specification to identify existing constructs and extension points.
- Comparative analysis of adjacent work (Stantchev & Borovac, 2026; Ntentos et al., 2026).

**Expected Output:**
- Documented evidence of the metamodel gap.
- Initial set of metamodel extension requirements.

---

### Phase 2 — Metamodel Design and Formalization

**Activities:**
- Derivation of new stereotype types, property types, and relationship types from Phase 1 requirements.
- Formal specification of the metamodel extension using ArchiMate's profile mechanism.
- Definition of new viewpoints for AI initiative portfolio mapping and transformation roadmap modeling.

**Expected Output:**
- Formal metamodel extension specification (v1.0).
- ArchiMate profile documentation.

---

### Phase 3 — Demonstration via Institutional Case Studies

**Activities:**
- Application of the metamodel extension to real organizational scenarios in Peruvian public institutions and regulated financial entities.
- Modeling of AS-IS (current state), intermediate (AI-augmented), and TO-BE (AI-native) architectural states.
- Documentation of modeling patterns and roadmap definitions.

**Expected Output:**
- Two institutional case study models demonstrating the artifact's applicability.
- Identified refinements to the metamodel extension.

---

### Phase 4 — Expert Evaluation and Refinement

**Activities:**
- Expert panel review with EA practitioners and AI architects using DSR evaluation criteria.
- Utility assessment: can the extension support the modeling scenarios practitioners actually face?
- Iterative refinement of the metamodel extension based on evaluation findings.

**Expected Output:**
- Validated metamodel extension (v2.0).
- Evaluation report and governance recommendations for EA practitioners.

---

## 6. Final Methodological Decision

The selected methodological strategy is:

**Pragmatic Mixed Methods Research implemented through Design Science Research.**

This combination provides the strongest alignment with the research objective: to extend an enterprise architecture metamodel with formal constructs for AI initiatives and to demonstrate and evaluate that extension in real organizational contexts. DSR produces the artifact; Mixed Methods ensures its requirements are grounded in evidence and its utility is validated through expert and case-based assessment.

---

## References

Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6th ed.). SAGE.

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105.

Ntentos, E., Zdun, U., & Rinderle-Ma, S. (2026). RAD-AI: Rethinking architecture documentation for AI-augmented ecosystems. *Proceedings of the IEEE International Conference on Software Architecture (ICSA 2026)*.

Open Group. (2023). *ArchiMate 3.2 Specification*. The Open Group.

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77.

Stantchev, V., & Borovac, D. (2026). A novel enterprise AI classification framework for business transformation: A structured literature review and integration of AI types and autonomy levels. *Information, 17*(7), 646. https://doi.org/10.3390/info17070646

Yin, R. K. (2018). *Case Study Research and Applications: Design and Methods* (6th ed.). SAGE.
