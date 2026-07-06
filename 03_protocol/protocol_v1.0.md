# Research Protocol Outline (v1.0)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies – UNMSM
**Author:** Jorge M. Valenzuela P.
**Status:** Complete first draft — updated from v0.1 (Session 3) to reflect revised research topic; all sections developed, some rough — Session 13 deliverable

---

## 1. Title

Extending Enterprise Architecture Metamodels for AI Initiative Mapping: A Design Science Research Approach Toward AI-Augmented and AI-Native Organizations.

---

## 2. Abstract

Enterprise architecture metamodels — including ArchiMate 3.2, the most widely adopted open notation standard — lack native constructs for representing AI initiatives, their technological characteristics, and their varying degrees of operational autonomy. This absence prevents organizations from diagnosing their current AI adoption state in architectural terms and from defining integrated, cross-domain transformation roadmaps toward AI-augmented or AI-native operating models.

This protocol proposes a formal extension of enterprise architecture metamodels to represent AI initiatives — encompassing predictive AI, generative AI, and autonomous AI agents — integrated across the existing business, application, data, and technology architectural domains. Using a Pragmatic Mixed-Methods paradigm implemented through Design Science Research (DSR), the study proceeds through four phases: systematic literature review and gap analysis; formal metamodel design and ArchiMate profile construction; demonstration via institutional case studies in Peruvian public and financial sector organizations; and expert evaluation using established DSR quality criteria.

The primary artifact is a formal EA metamodel extension specifying new stereotypes, relationship types, and viewpoints for AI initiatives, together with an ArchiMate profile enabling practitioners to model AI initiative portfolios and transformation roadmaps — from traditional operating models through AI-augmented configurations toward AI-native organizational states. The research addresses a documented gap at the intersection of enterprise architecture theory and AI governance practice, where the tools used to plan enterprise transformation do not represent the technology that is driving it.

---

## 3. Problem

Enterprise architecture practice relies on metamodels — formal specifications of element types, relationship types, and modeling constraints — to ensure that architectural models are consistent, interoperable, and communicable across organizational and technical domains. ArchiMate 3.2, the standard maintained by the Open Group, defines the current vocabulary of enterprise architecture modeling across business, application, data, and technology layers.

However, none of the element types or relationship types defined in ArchiMate 3.2 — or in any other published EA metamodel — are specific to AI initiatives. There are no native stereotypes for AI models, autonomous agents, training datasets, knowledge bases, orchestration mechanisms, or external AI provider dependencies. There are no relationship types to represent cognitive delegation, AI-mediated automation, or training data lineage. As a result, EA practitioners who model AI-driven transformation programs must either repurpose existing generic constructs — losing semantic precision — or abandon formal modeling altogether for AI-specific decisions.

This absence creates two concrete, consequential gaps. First, organizations cannot diagnose their current AI adoption state using the same architectural rigor applied to their application portfolios, data assets, or technology infrastructure. Second, they cannot define transformation roadmaps that connect AI initiative portfolios to existing architectural domains, making it impossible to formally plan the transition from traditional operating models through AI-augmented configurations toward AI-native structures.

Recent work has begun to address adjacent problems. Stantchev and Borovac (2026) propose a classification matrix of AI technology types and autonomy levels for enterprise contexts, but without connection to architectural modeling or integration with existing EA domains. Ntentos et al. (2026) extend the arc42 and C4 software architecture documentation frameworks for AI-augmented systems with a focus on EU AI Act compliance, but at the code architecture level rather than the enterprise level. No existing work closes the gap this research targets: an EA metamodel extension that is simultaneously integrated across existing architectural domains and capable of supporting explicit transformation roadmap definition.

---

## 4. Literature Review (preliminary)

A rapid literature review prior to the full PRISMA-guided systematic review (Session 4 deliverable) identified three relevant streams and their respective limitations.

**Enterprise architecture metamodeling.** The ArchiMate 3.2 specification (Open Group, 2023) defines the current metamodel. Academic work on EA metamodel extensions exists for cloud computing, IoT, and service-oriented architectures, but none for AI initiatives. Kotusev (2021) provides a comprehensive review of EA practice that confirms the absence of AI-specific modeling conventions in the field.

**AI classification and enterprise AI frameworks.** Stantchev and Borovac (2026) propose the most recent and relevant AI classification framework for enterprise contexts — a structured matrix of AI technology types (machine learning, natural language processing, computer vision, robotic process automation, knowledge-based systems, generative AI) crossed with six levels of autonomy. This is the closest existing work to the research problem, but it produces a management classification rather than an architectural modeling extension. Davenport and Ronanki (2018) provide an earlier three-category taxonomy (process automation, cognitive insight, cognitive engagement) that influenced subsequent enterprise AI frameworks.

**Architecture documentation for AI systems.** Ntentos et al. (2026) propose RAD-AI, extending arc42 and C4 for AI-augmented ecosystems with eight AI-specific sections and compliance mapping to EU AI Act Annex IV. This is the closest existing work in the architectural documentation space, but targets software architecture (system level) rather than enterprise architecture (organizational level), and does not address transformation roadmap support.

The full PRISMA 2020 systematic review (Session 4) will search Scopus, IEEE Xplore, and the ACM Digital Library using search strings combining EA metamodeling, AI initiative modeling, enterprise AI governance, and transformation roadmap terms, and will produce a 10-paper minimum synthesis with a gap analysis table.

---

## 5. Research Question

**Primary research question:**

> How should an enterprise architecture metamodel be extended to represent AI initiatives — in their dimensions of AI technology type and autonomy level — integrated with existing architectural domains, to support the explicit definition of a transformation roadmap toward AI-augmented and AI-native organizations?

**Subsidiary questions:**

1. What new element types, relationship types, and viewpoints are required to represent AI initiatives across the business, application, data, and technology layers of an EA metamodel?
2. How should these new constructs connect to existing architectural elements to enable cross-domain traceability of AI initiative portfolios?
3. How should the extended metamodel leverage existing Implementation & Migration constructs (plateaus, gaps) to support the definition of AS-IS, AI-augmented, and AI-native transformation states?

As a Design Science Research study, the protocol works with an evolving research question refined through iterative artifact development rather than a falsifiable hypothesis.

---

## 6. Methods

The research adopts a **Pragmatic Mixed-Methods paradigm implemented through Design Science Research**, selected via the 5-criterion method-fit matrix from Session 2 over Case Study, Grounded Theory, and Mixed Methods alone.

### Design Science Research methodology

Following Hevner et al. (2004) and Peffers et al. (2007), the research proceeds through five DSR phases with an explicit refinement loop from evaluation back to design:

**Phase 1 — Problem identification and motivation (months 1–3)**

*Activities:*
- Systematic literature review (PRISMA 2020) across Scopus, IEEE Xplore, and ACM Digital Library.
- Analysis of ArchiMate 3.2 specification to identify existing constructs and formal extension points.
- Comparative analysis of adjacent work (Stantchev & Borovac, 2026; Ntentos et al., 2026).

*Output:* Documented evidence of the metamodel gap; initial metamodel extension requirements.

**Phase 2 — Solution objectives and design (months 4–8)**

*Activities:*
- Derivation of new stereotype types, property types, and relationship types from Phase 1 requirements.
- Formal specification of the metamodel extension using ArchiMate's profile mechanism.
- Definition of new viewpoints for AI initiative portfolio mapping and transformation roadmap modeling.
- Expert interviews with EA practitioners and AI architects for requirements validation.

*Output:* Formal metamodel extension specification (v1.0); ArchiMate profile documentation.

**Phase 3 — Demonstration (months 9–12)**

*Activities:*
- Application of the metamodel extension to two institutional cases: one Peruvian public institution and one regulated financial entity (access confirmed).
- Modeling of AS-IS, AI-augmented, and AI-native architectural states for each case.
- Documentation of modeling patterns, cross-domain dependency chains, and roadmap definitions.

*Output:* Two institutional case study models; refined metamodel extension (v1.5).

**Phase 4 — Evaluation (months 13–18)**

*Activities:*
- Expert panel review (EA practitioners and AI architects) using DSR quality criteria: utility, novelty, rigor, and applicability.
- Utility assessment: can practitioners apply the extension to scenarios they actually face?
- Iterative refinement based on evaluation findings.

*Output:* Validated metamodel extension (v2.0); evaluation report.

**Phase 5 — Communication (months 19–24)**

*Activities:*
- Doctoral thesis writing.
- Target venue: Journal of Enterprise Architecture, Information Systems Frontiers, or IEEE EDOC.
- Contribution of ArchiMate profile to Open Group community.

### Data sources

| Source | Type | Phase |
|--------|------|-------|
| ArchiMate 3.2 specification | Document analysis | 1–2 |
| Peer-reviewed literature (SLR) | Secondary | 1 |
| Expert interviews (EA practitioners, AI architects) | Primary qualitative | 2, 4 |
| Institutional case study material (public + financial) | Primary qualitative | 3 |
| Expert panel evaluation | Primary qualitative | 4 |

### Mixed Methods integration

Mixed Methods complements DSR by enabling requirements to be grounded in both formal analysis (systematic literature review) and practitioner knowledge (expert interviews), and by providing triangulated evidence of utility across formal specification, case-based demonstration, and expert judgment.

---

## 7. Ethics

The primary ethical considerations anticipated for this research are as follows.

**Informed consent and confidentiality.** Expert interviews and expert panel evaluation will require informed consent from all participants. Participants will be informed of the research purpose, their right to withdraw, and the anonymization protocols applied to their contributions. No participant will be identified in publications without explicit permission.

**Institutional data sensitivity.** Case study material from Peruvian public institutions and regulated financial entities may include architecturally sensitive information about AI systems, procurement decisions, and technology dependencies. Data collection will be limited to what is necessary for metamodel demonstration; raw institutional data will be anonymized before inclusion in research outputs.

**Legal compliance.** All data collection and processing will comply with Peru's Ley 29733 (Ley de Protección de Datos Personales) and, where applicable, applicable sectoral regulatory requirements for the financial entities participating as case study sites.

**Research transparency.** The research purpose — academic, with no commercial intent — will be disclosed to all participating institutions and individuals. Any potential conflict of interest arising from the author's professional role as an EA consultant will be declared.

A full ethics protocol applying the Belmont principles (respect for persons, beneficence, justice) and CONCYTEC requirements will be drafted in Session 9 and will supersede this preliminary section.

---

## 8. Expected Results / Contribution

The research is expected to produce four distinct contributions:

1. **Conceptual contribution:** a formal taxonomy of AI initiative element types, property types, relationship types, and viewpoints for enterprise architecture metamodels — constituting a new theoretical layer at the intersection of EA metamodeling theory and AI governance practice.

2. **Methodological contribution:** a replicable DSR process for extending EA metamodels to accommodate emerging technology classes, applicable beyond AI to future technology waves (quantum computing, neuromorphic systems, etc.).

3. **Practical contribution:** an ArchiMate profile — deployable in standard EA tools such as Archi or Sparx Enterprise Architect — enabling practitioners to model AI initiative portfolios, cross-domain dependency chains, and transformation roadmaps spanning AS-IS, AI-augmented, and AI-native organizational states.

4. **Empirical contribution:** case study evidence from Peruvian public institutions and regulated financial entities demonstrating the artifact's utility in real organizational contexts, providing the first documented application of a formal EA metamodel extension to AI transformation roadmapping in the Latin American institutional context.

---

## 9. Timeline (provisional)

| Phase | Activities | Months | Key Output |
|-------|------------|--------|------------|
| 1 — Problem identification | SLR, gap analysis, ArchiMate audit | 1–3 | Requirements document |
| 2 — Design | Metamodel spec, expert interviews | 4–8 | Metamodel extension v1.0 |
| 3 — Demonstration | Two institutional case studies | 9–12 | Modeled roadmaps |
| 4 — Evaluation | Expert panel, refinement | 13–18 | Validated metamodel v2.0 |
| 5 — Communication | Thesis writing, publication | 19–24 | Thesis + journal submission |

The refinement loop between Phase 4 (evaluation) and Phase 3–2 (design) means the timeline is iterative, not strictly linear. Phases 3 and 4 may partially overlap depending on evaluation findings.

Known timeline risks not yet stress-tested: (1) ethics approval lead time for institutional access, (2) availability of EA practitioners for expert panel, (3) institutional willingness to share architectural documentation. Mitigation strategies will be specified in the full ethics protocol (Session 9) and data management plan (Session 10).

---

## 10. Bibliography

Business Architecture Guild. (2019). *A Guide to the Business Architecture Body of Knowledge (BIZBOK Guide)*. Business Architecture Guild.

Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6th ed.). SAGE.

Davenport, T. H., & Ronanki, R. (2018). Artificial intelligence for the real world. *Harvard Business Review, 96*(1), 108–116.

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105.

Kotusev, S. (2021). *The Practice of Enterprise Architecture: A Modern Approach to Business and IT Alignment*. SK Publishing.

Ntentos, E., Zdun, U., & Rinderle-Ma, S. (2026). RAD-AI: Rethinking architecture documentation for AI-augmented ecosystems. *Proceedings of the IEEE International Conference on Software Architecture (ICSA 2026)*.

Open Group. (2023). *ArchiMate 3.2 Specification*. The Open Group.

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77.

Stantchev, V., & Borovac, D. (2026). A novel enterprise AI classification framework for business transformation: A structured literature review and integration of AI types and autonomy levels. *Information, 17*(7), 646. https://doi.org/10.3390/info17070646

Yin, R. K. (2018). *Case Study Research and Applications: Design and Methods* (6th ed.). SAGE.

---

## AI Use Disclosure

AI tools were used for brainstorming, literature identification, outlining, language refinement, and structural organization in the preparation of this document. Sections 1, 3, 5, 6, and 8 consolidate and formalize intellectual decisions made by the author across prior course deliverables (`paradigm_justification.md`, `method_fit_matrix.md`) and research development sessions. Sections 2, 4, 7, 9, and 10 contain drafting that extended beyond direct restatement of prior decisions and involved a higher degree of AI assistance; these sections should be reviewed, revised into the author's own voice, and logged before the final commit. All paradigm selection, research question formulation, methodological decisions, and contribution framing represent the author's original intellectual contribution.
