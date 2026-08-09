# Paradigm Justification Statement

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies – UNMSM
**Author:** Jorge M. Valenzuela P.
**Title:** Extending Enterprise Architecture Metamodels to Represent AI Initiatives: An ArchiMate Profile for AI Technology Type, Autonomy Level, and Transformation Roadmaps Toward AI-Native Organizations
---

## 1. Research Topic & Context

The accelerated adoption of artificial intelligence in organizations — encompassing predictive AI, generative AI, and autonomous AI agents — is reshaping how enterprises design, operate, and govern their business capabilities. Enterprise architects are increasingly required to support AI transformation strategies: mapping the current state of AI adoption, defining target architectures, and producing integrated roadmaps that align AI initiatives with existing organizational structures, processes, and technology assets.

However, existing enterprise architecture (EA) metamodels and notation frameworks provide no native constructs for representing AI initiatives, their distinct technological characteristics, or their varying degrees of operational autonomy. EA practitioners today cannot model AI initiatives with the same architectural precision applied to traditional application components, data assets, or technology infrastructure. This absence prevents organizations from diagnosing their current AI adoption state in architectural terms and from defining cross-domain transformation roadmaps toward AI-augmented or AI-native operating models.

This gap is particularly acute in organizations undergoing deliberate AI transformation programs — specifically, the transition from traditional operating models through AI-augmented configurations toward AI-native organizations, in which AI systems constitute the core execution layer of business capabilities. Without adequate metamodel support, these transitions cannot be formally modeled, analyzed, or communicated using the established tools of enterprise architecture practice.

The research is grounded in the professional context of enterprise architecture consulting for AI transformation, and is applicable to organizations in sectors undergoing accelerated AI adoption — including public institutions and regulated financial entities in Peru and Latin America, where AI is increasingly integrated into credit scoring, fraud detection, resource allocation, policy prioritization, and strategic forecasting.

## 2. Research Gap

Current enterprise architecture metamodels — including ArchiMate 3.2, the most widely adopted open EA notation standard — do not include native element types or relationship types specific to AI initiatives. While ArchiMate supports modeling of application components, data objects, technology nodes, and process flows, it provides no stereotypes for AI models, autonomous agents, training datasets, knowledge bases, orchestration mechanisms, or external AI provider dependencies. It also provides no relationship types to represent cognitive delegation, AI-mediated automation, or training data lineage.

Recent work has begun to address adjacent gaps: Stantchev and Borovac (2026) propose a classification matrix of AI technology types and autonomy levels for enterprise contexts, but without connection to architectural modeling or integration with existing EA domains. Ntentos et al. (2026) extend the arc42 and C4 software architecture documentation frameworks for AI-augmented ecosystems with a focus on EU AI Act compliance, but do not address enterprise-level EA metamodels. No existing work extends an enterprise architecture metamodel with AI-specific constructs that are simultaneously integrated across existing architectural domains and capable of supporting the explicit definition of AI-driven transformation roadmaps.

This creates a structural gap at the intersection of enterprise architecture theory and AI governance practice: the tools used to plan and communicate enterprise transformation do not represent the technology that is driving that transformation.

## 3. Research Question

> How should an enterprise architecture metamodel be extended to represent AI initiatives — in their dimensions of AI technology type and autonomy level — integrated with existing architectural domains, to support the explicit definition of a transformation roadmap toward AI-augmented and AI-native organizations?

This primary question encompasses three subsidiary questions:

- What new element types, relationship types, and viewpoints are required to represent AI initiatives across the business, application, data, and technology layers of an EA metamodel?
- How should these new constructs connect to existing architectural elements to enable cross-domain traceability of AI initiative portfolios?
- How should the extended metamodel support the definition of transformation roadmaps — including the mapping of current-state (AS-IS), intermediate (AI-augmented), and target-state (AI-native) plateaus?

## 4. Chosen Paradigm & Justification

This research adopts a **Pragmatic Mixed-Methods paradigm implemented through a Design Science Research (DSR) orientation**.

Design Science Research is the appropriate primary methodology because the research objective is to produce and evaluate an artifact — a formal metamodel extension — that solves a recognized and consequential problem in EA practice. Following Hevner et al. (2004), design science is appropriate when the research contribution is an innovative artifact evaluated through utility, novelty, and rigor, rather than a proposition verified through observation alone. The proposed metamodel extension is precisely such an artifact: a formal specification that did not previously exist and whose value is measured by its applicability to real organizational modeling scenarios.

Pragmatism is appropriate as the overarching epistemological stance because the research is problem-driven rather than paradigm-driven. The goal is to produce actionable metamodel constructs that can be used by EA practitioners in real transformation programs, not to confirm or refute a theoretical position. Pragmatism permits the integration of formal specification methods with qualitative evaluation approaches.

The research combines three methodological strands:

- **Formal/analytical:** systematic literature review to establish the gap, derive metamodel requirements, and specify new element types and relationships.
- **Constructive:** iterative design and formalization of the metamodel extension as an ArchiMate profile, following the DSR phases of design, development, and demonstration.
- **Evaluative:** expert validation and case-based demonstration using institutional scenarios from Peruvian public and financial sector organizations.

A purely positivist paradigm is insufficient because the utility and validity of a metamodel extension cannot be established through statistical testing alone — it requires interpretive assessment by practitioners with domain expertise in both enterprise architecture and AI implementation. A purely interpretivist paradigm is insufficient because metamodel design is a formal specification exercise requiring analytical rigor, structural completeness, and verifiable consistency with existing metamodel specifications.

## 5. Implications and Expected Contribution

The selected paradigm implies the use of multiple data sources:

- **Primary:** ArchiMate 3.2 specification and Open Group documentation as the formal basis for the metamodel extension.
- **Primary:** Expert interviews with EA practitioners, AI architects, and enterprise transformation leaders for requirements derivation and validation.
- **Primary:** Institutional case study material from Peruvian public institutions and regulated financial entities for demonstration.
- **Secondary:** Systematic literature review of EA metamodeling, AI classification frameworks, and enterprise AI governance.

The methodological approach combines:

- Design Science Research (Hevner et al., 2004; Peffers et al., 2007)
- Systematic Literature Review with PRISMA 2020
- Institutional Case Studies (Yin, 2018)
- Expert evaluation using DSR quality criteria (utility, novelty, rigor, applicability)

The expected contributions are:

1. **Conceptual:** a formal taxonomy of AI initiative stereotypes, property types, and relationship types for enterprise architecture metamodels, grounded in existing EA theory.
2. **Methodological:** a replicable DSR process for extending EA metamodels to accommodate emerging technology classes, applicable beyond AI to future technology waves.
3. **Practical:** an ArchiMate profile — deployable in standard EA tools — enabling practitioners to model AI initiative portfolios, cross-domain dependencies, and transformation roadmaps spanning AS-IS, AI-augmented, and AI-native organizational states.
4. **Empirical:** case study evidence from Peruvian public and financial institutions demonstrating the artifact's utility and applicability in real organizational contexts.

## 6. Alignment with Doctoral Research Agenda

This work constitutes the methodological and formal foundation of a broader doctoral research agenda in AI architecture for enterprise transformation. It addresses a gap whose practical consequences are visible daily in the inability of EA practitioners to model, plan, and govern AI-driven transformation with the precision that established EA practice affords for other technological domains.

Future research phases aligned with this foundation may include:

- Empirical validation of the metamodel extension across multiple organizational contexts and sectors in Latin America.
- Development of AI transformation readiness assessment instruments grounded in the metamodel's dimensions.
- A governance reference architecture for AI-mediated organizations, extending the metamodel into prescriptive design guidance.
- Contributions to the Open Group's ArchiMate standard-setting process, based on the research findings.

The research is aligned with doctoral-level inquiry because it addresses a formal gap in the theoretical infrastructure of enterprise architecture — a gap with direct practical consequences for organizations attempting to govern AI transformation rigorously and sustainably.

## 7. One Core Doubt or Tension

The central tension concerns the balance between metamodel generality and practical specificity. A metamodel extension must be general enough to apply across organizational types, sectors, and AI initiative categories without constant customization — otherwise it becomes a one-off modeling convention rather than a reusable contribution to EA theory. However, extensions that are too abstract risk being impractical: practitioners may be unable to apply them to concrete scenarios without losing the precision that makes architectural modeling valuable.

A provisional resolution is to define the extension at two levels: a core metamodel layer (generic stereotypes and relationships applicable across EA frameworks) and an instantiation layer (ArchiMate-specific profile, viewpoints, and modeling patterns). This separation allows the theoretical contribution to remain framework-independent while the practical artifact is grounded in a deployable, standard-conformant notation.

A second tension concerns evaluation scope. The utility of a metamodel extension is ultimately demonstrated through adoption by practitioners in real transformation programs — a process that extends beyond the time horizon of a doctoral evaluation cycle. Expert panel evaluation and case-based demonstration provide credible but necessarily partial evidence. This limitation will be addressed through the design of evaluation criteria that assess utility prospectively — whether practitioners judge the extension capable of supporting the modeling scenarios they actually face — rather than requiring longitudinal adoption evidence.

## 8. AI Use Disclosure

AI tools were used for brainstorming, literature identification, outlining, and grammar and language refinement in the preparation of this document. The research problem definition, paradigm selection, theoretical framing, methodological decisions, and final intellectual position represent the author's original contribution, developed through the research methods course sessions and independent scholarly work.

---

## References

Business Architecture Guild. (2019). *A Guide to the Business Architecture Body of Knowledge (BIZBOK Guide)*. Business Architecture Guild.

Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6th ed.). SAGE.

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105.

Ntentos, E., Zdun, U., & Rinderle-Ma, S. (2026). RAD-AI: Rethinking architecture documentation for AI-augmented ecosystems. *Proceedings of the IEEE International Conference on Software Architecture (ICSA 2026)*.

Open Group. (2023). *ArchiMate 3.2 Specification*. The Open Group.

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77.

Stantchev, V., & Borovac, D. (2026). A novel enterprise AI classification framework for business transformation: A structured literature review and integration of AI types and autonomy levels. *Information, 17*(7), 646. https://doi.org/10.3390/info17070646

Yin, R. K. (2018). *Case Study Research and Applications: Design and Methods* (6th ed.). SAGE.
