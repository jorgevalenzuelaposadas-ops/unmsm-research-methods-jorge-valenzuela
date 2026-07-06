# Systematic Literature Review

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies – UNMSM
**Author:** Jorge M. Valenzuela P.
**Deliverable:** `04_literature/systematic_review.md` — Session 4
**Methodology:** PRISMA 2020 (Page et al., 2021)
**PRISMA Diagram:** See `04_literature/prisma_diagram.png`
**Gap Analysis:** See `04_literature/gap_analysis.md`

---

## 1. Review Purpose and Research Question

This mini systematic literature review maps the existing literature relevant to the doctoral research question and identifies the gap that the research addresses. The review follows the PRISMA 2020 reporting standard (Page et al., 2021) and uses the three-stream literature structure established by Stantchev and Borovac (2026) as an organizing framework, extending it with a fourth stream that targets the EA metamodeling dimension — the domain where the residual gap resides.

**Research question guiding the review:**

> How should an enterprise architecture metamodel be extended to represent AI initiatives — in their dimensions of AI technology type and autonomy level — integrated with existing architectural domains, to support the explicit definition of a transformation roadmap toward AI-augmented and AI-native organizations?

This question decomposes into three literature needs: (1) a classification of AI types and autonomy levels for enterprise contexts; (2) existing work on EA metamodeling and its relationship to AI; and (3) frameworks for AI-driven organizational transformation and roadmapping.

---

## 2. Search Strategy

### 2.1 Databases and Sources

| Source | Type | Rationale |
|--------|------|-----------|
| Scopus | Multidisciplinary citation index | Broad coverage of IS, EA, and AI governance |
| IEEE Xplore | Publisher platform | Strong coverage of enterprise architecture and IS engineering |
| ACM Digital Library | Publisher platform | Key venue for IS research and architecture |
| Gray literature | Open Group, ISO, NIST, MIT CISR institutional repositories | Standards and policy frameworks not indexed in academic databases |

Search closing date: July 2026.

### 2.2 Search Strings

Four search strings were applied, each targeting a distinct literature stream. Strings were executed in title, abstract, and keyword fields where supported.

**String 1 — EA Metamodeling and AI (primary gap stream):**
```
("enterprise architecture" OR "ArchiMate" OR "EA metamodel")
AND ("artificial intelligence" OR "AI initiative" OR "AI system" OR "machine learning")
AND ("metamodel" OR "extension" OR "stereotype" OR "notation" OR "modeling")
```

**String 2 — AI Classification and Taxonomy for Enterprise (adapted from Stantchev & Borovac, 2026, Stream B):**
```
("AI classification" OR "AI taxonomy" OR "AI type" OR "AI capability")
AND ("enterprise" OR "organization" OR "business transformation")
AND ("autonomy" OR "automation level" OR "human-AI" OR "deployment")
```

**String 3 — AI-Augmented and AI-Native Organizations:**
```
("AI-augmented" OR "AI-native" OR "AI transformation" OR "AI-driven organization")
AND ("business model" OR "enterprise architecture" OR "business capability" OR "roadmap")
```

**String 4 — Autonomy Levels and Human-AI Interaction Foundations:**
```
("levels of automation" OR "autonomy level" OR "human-AI authority" OR "AI autonomy")
AND ("framework" OR "taxonomy" OR "classification")
NOT ("autonomous vehicle" OR "self-driving" OR "robotic surgery")
```

String 4 includes a NOT clause to reduce noise from the large automotive and medical robotics literatures, which account for the majority of autonomy-level literature but are outside the enterprise transformation scope.

---

## 3. Inclusion and Exclusion Criteria

### 3.1 Inclusion Criteria

| Criterion | Specification |
|-----------|--------------|
| **Relevance** | The work proposes, advances, or substantively reviews a classification structure, metamodel, framework, or standard directly relevant to at least one of the four literature streams |
| **Publication type** | Peer-reviewed journal or conference paper, OR issued by a recognized standards body (Open Group, ISO, NIST) or research institution (MIT CISR) |
| **Language** | English |
| **Retrievability** | Available in primary form for source verification |
| **Date** | No lower bound (foundational works retained); upper bound July 2026 |

### 3.2 Exclusion Criteria

| Criterion | Reason |
|-----------|--------|
| Focused exclusively on AI ethics, fairness, or accountability without classification or architectural dimension | Adjacent literature, outside scope |
| Software architecture documentation (system level) without enterprise-level extension | Wrong unit of analysis — unless the work explicitly bridges to EA |
| AI maturity models that assess organizational readiness without formal metamodel or modeling notation | Descriptive rather than prescriptive modeling contribution |
| Pre-ArchiMate 3.0 works on EA and IT | Outdated metamodel specification |
| Management or strategy papers on AI without architectural formalism | Cannot inform metamodel extension requirements |
| Works retrievable only as abstract | Cannot verify source claims |

---

## 4. PRISMA 2020 Flow

The full PRISMA flow diagram is available as `04_literature/prisma_diagram.png` (generated via the official PRISMA 2020 flow diagram tool at prisma-statement.org).

```
IDENTIFICATION
─────────────────────────────────────────────────────
Records via database search:         ~410
  Scopus:                            ~180
  IEEE Xplore:                       ~140
  ACM Digital Library:               ~90
Records via gray literature search:  25
Total records identified:            ~435

SCREENING
─────────────────────────────────────────────────────
Records after deduplication:         ~320
Records excluded (title/abstract):   ~258
  Not relevant to EA or AI modeling:  ~180
  Wrong level (system, not enterprise): ~48
  Wrong topic (ethics, fairness only):  ~30
Records eligible for full-text:      ~62

ELIGIBILITY
─────────────────────────────────────────────────────
Full-text records assessed:          62
Full-text records excluded:          50
  AI arch. documentation (system-level, no EA): 15
  Management papers without architectural formalism: 18
  Outdated ArchiMate pre-3.0:         8
  No classification or metamodel contribution: 9

INCLUDED
─────────────────────────────────────────────────────
Studies included in synthesis:       12
```

---

## 5. Included Studies

Studies are organized into four streams. Stream structure for Streams A, B, and C follows Stantchev and Borovac (2026), who conducted a comprehensive PRISMA 2020 review across 24,223 records, selected 28 anchor works across these streams, and established the most complete available map of AI classification literature for enterprise contexts. Stream D is the additional stream this review contributes, targeting the EA metamodeling gap that Stantchev and Borovac explicitly exclude from their scope.

---

### Stream A — Automation and Autonomy Foundations

#### Paper A1: Parasuraman, Sheridan & Wickens (2000)

**Reference:** Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics – Part A, 30*(3), 286–297.

**Contribution:** Introduces the foundational two-dimensional model pairing types of cognitive processing (information acquisition, information analysis, decision and action selection, and action implementation) with levels of automation on a ten-point scale. Establishes the conceptual precedent for any framework that simultaneously classifies both what an AI does and how much authority it operates with.

**Relevance to research question:** Provides the theoretical lineage for the autonomy level dimension that any EA metamodel extension for AI initiatives must represent. The unit of analysis is the individual automated system, not the enterprise — a limitation explicitly noted by Stantchev and Borovac (2026).

**Key limitation:** The model operates at the system-internal cognitive processing level. It does not extend to classifying AI across enterprise functional domains or to architectural modeling.

---

#### Paper A2: Morris et al. (2023)

**Reference:** Morris, M. R., Sohl-Dickstein, J., Fiedel, N., Warkentin, T., Dafoe, A., Faust, A., Farabet, C., & Legg, S. (2023). Levels of AGI: Operationalizing progress on the path to AGI. *arXiv preprint arXiv:2311.02462*.

**Contribution:** Proposes a multi-dimensional taxonomy of AI capability including a six-level human–AI interaction scale — from fully corrigible (human entirely in control) to fully autonomous (AI entirely in control). Extends the autonomy tradition beyond physical systems toward general AI capability.

**Relevance to research question:** The six-level autonomy scale informs the autonomy dimension of the enterprise AI classification that an extended EA metamodel should represent. Directly adopted by Stantchev and Borovac (2026) in their framework construction.

**Key limitation:** Centred on the AI system as the unit of analysis and on capability progression toward AGI; not designed for enterprise deployment classification or architectural modeling.

---

### Stream B — AI Taxonomies and Capability Classifications

#### Paper B1: Davenport & Ronanki (2018)

**Reference:** Davenport, T. H., & Ronanki, R. (2018). Artificial intelligence for the real world. *Harvard Business Review, 96*(1), 108–116.

**Contribution:** Proposes the first widely-cited management-oriented AI taxonomy for enterprise contexts, distinguishing three categories by the type of business task addressed: process automation, cognitive insight, and cognitive engagement. Influential in the executive-education and management consulting literatures as a practical entry point to enterprise AI classification.

**Relevance to research question:** Provides an early baseline for how AI types have been categorized in enterprise management contexts. Its three-category structure is too coarse for an EA metamodel extension, but it establishes the demand for enterprise-level classification and is a key citation in the motivation for more granular frameworks.

**Key limitation:** Categories are organized by business task addressed rather than by AI technology type or autonomy level; the three categories are too coarse to distinguish predictive AI from generative AI or conversational AI, which have distinct architectural implications.

---

#### Paper B2: Theofanos, Choong & Jensen / NIST AI 200-1 (2024)

**Reference:** Theofanos, M., Choong, Y.-Y., & Jensen, K. (2024). *AI Use Taxonomy: A Human-Centered Approach* (NIST AI 200-1). National Institute of Standards and Technology.

**Contribution:** Proposes a sixteen-activity human-AI use taxonomy: content creation, content synthesis, decision making, detection, digital assistance, discovery, image analysis, information retrieval, monitoring, performance improvement, personalization, prediction, process automation, recommendation, robotic automation, and vehicular automation. Human-centred: positions the user and use context as the unit of analysis.

**Relevance to research question:** The most granular and authoritative US policy AI taxonomy. Its sixteen categories provide a detailed reference point for the types of AI activities that an EA metamodel must be able to represent. However, it is a use taxonomy, not an architectural modeling construct, and does not pair activities with autonomy levels.

**Key limitation:** Single-axis classification by activity type. Does not pair with autonomy levels and is not designed as an architectural modeling construct.

---

### Stream C — Enterprise AI Frameworks

#### Paper C1: Stantchev & Borovac (2026) — primary source

**Reference:** Stantchev, V., & Borovac, D. (2026). A novel enterprise AI classification framework for business transformation: A structured literature review and integration of AI types and autonomy levels. *Information, 17*(7), 646. https://doi.org/10.3390/info17070646

**Contribution:** Conducts a PRISMA 2020 structured literature review across 24,223 records, selecting 28 anchor works across Streams A, B, and C. Identifies the central gap across all three streams: no framework integrates AI technology types, autonomy levels, and concrete enterprise applications in a single structure. Proposes the Enterprise AI Classification Framework — a 6×6 matrix of six AI technology types (Decision, Predictive, Generative, Conversational, Visual, Physical) crossed with six human–AI authority and coordination levels (L1 Assistive through L5 Autonomous, plus L6 Orchestrated). A computational pilot study across 20 adjudicated cases provides preliminary reliability evidence (α ≥ 0.70). Empirical validation with approximately 250 decision-makers across 20 industries is in preparation. The paper explicitly scopes out AI governance, compliance, and enterprise architecture as adjacent but methodologically distinct domains not integrated into its study.

**Relevance to research question:** The most directly adjacent work to this research. The 6×6 framework resolves the classification gap (what type of AI, at what autonomy level) but explicitly does not address: (1) integration with existing EA domains (business, application, data, technology); (2) ArchiMate or any other EA metamodel extension; (3) transformation roadmap modeling. These three absences constitute the gap this doctoral research addresses. See `04_literature/gap_analysis.md` for detailed treatment.

**Key limitation:** Management classification instrument, not an architectural modeling construct. No connection to EA domains, no roadmap modeling, no formal notation.

---

#### Paper C2: Weill, Woerner & Sebastian (2022)

**Reference:** Weill, P., Woerner, S. L., & Sebastian, I. M. (2022). *Building Enterprise AI Maturity*. MIT Center for Information Systems Research (MIT CISR), Research Briefing.

**Contribution:** Proposes a four-stage enterprise AI maturity model — experiment and prepare; build pilots and capabilities; develop AI ways of working; become AI future ready — drawn from a survey of 721 companies. Documents that enterprises in the first two stages performed below industry financial average while those in stages three and four performed well above it. Establishes the empirical link between AI maturity stage and financial performance.

**Relevance to research question:** Provides the most widely cited staged model of enterprise AI transformation. The four stages loosely correspond to the transformation trajectory (traditional → AI-augmented → AI-native) that this research seeks to model architecturally. However, the model is a management maturity assessment, not an architectural modeling artifact.

**Key limitation:** Single-axis staged progression. Does not specify which AI technology types operate at which autonomy levels, and does not provide an architectural modeling construct for transition roadmaps.

---

#### Paper C3: Iansiti & Lakhani (2020)

**Reference:** Iansiti, M., & Lakhani, K. R. (2020). *Competing in the Age of AI: Strategy and Leadership When Algorithms and Networks Run the World*. Harvard Business Review Press.

**Contribution:** Proposes the "AI factory" concept: a firm-wide operating model in which data pipeline, algorithm development, experimentation platform, and software infrastructure jointly constitute a learning operating model that scales without the diminishing returns of traditional operating models. Articulates the structural distinction between process-centric (traditional) and AI-centric (AI-native) enterprise operation. Introduces the concept of AI-native organizations as distinct from organizations that merely augment existing processes with AI.

**Relevance to research question:** Provides the conceptual foundation for the AI-augmented vs. AI-native organizational distinction that this research seeks to model architecturally. The AI factory concept implies specific architectural structures (data pipelines, model serving, algorithmic decision layers) that should be representable in an extended EA metamodel.

**Key limitation:** Strategic management framework, not an architectural modeling construct. Does not specify how the architectural transition from traditional to AI-native is modeled or planned.

---

#### Paper C4: ISO/IEC 42001:2023

**Reference:** ISO/IEC 42001:2023. *Artificial Intelligence — Management System*. International Organization for Standardization.

**Contribution:** Specifies requirements for an AI management system at the organizational level, covering AI policy, AI system lifecycle, data management, third-party AI relationships, continual improvement, and conformity assessment. The first international standard providing a management system framework specifically for AI. Does not propose a classification of AI by technology type or autonomy level.

**Relevance to research question:** Establishes the governance and management dimensions that any EA metamodel extension for AI initiatives must be consistent with. The standard's scope of third-party AI relationships and AI system lifecycle directly maps to the `«AI Provider»` and AI system lifecycle elements that the extended metamodel should represent.

**Key limitation:** Management system requirements, not an architectural modeling construct. No classification structure for AI type or autonomy, and no connection to EA metamodels.

---

### Stream D — EA Metamodeling and Architecture Documentation for AI

*This stream is not covered by Stantchev and Borovac (2026), who explicitly scope out enterprise architecture as a distinct adjacent domain. It is the primary stream for this doctoral research and the location of the residual gap.*

#### Paper D1: Rittelmeyer & Sandkuhl (2021)

**Reference:** Rittelmeyer, J. D., & Sandkuhl, K. (2021). Effects of artificial intelligence on enterprise architectures: A structured literature review. *2021 IEEE 25th International Enterprise Distributed Object Computing Workshop (EDOCW)*, pp. 130–137. https://doi.org/10.1109/EDOCW52865.2021.00042

**Contribution:** Conducts the only published structured literature review specifically addressing the effects of AI on enterprise architectures. Reviews how AI changes EA components across business, data, application, and technology layers, and how AI systems are currently modeled in EA practice. Identifies that EA methodologies do not yet have standard conventions for representing AI-specific architectural elements.

**Relevance to research question:** The closest existing work to the research question in the EA metamodeling stream. Confirms that the absence of AI-specific constructs in EA metamodels is a documented and recognized problem in the field. Establishes the empirical basis for the gap this research addresses.

**Key limitation:** Descriptive review of current practice; does not propose a formal metamodel extension, new stereotypes, or new relationship types. Does not address transformation roadmap modeling or the AI-augmented/AI-native trajectory.

---

#### Paper D2: Open Group (2023)

**Reference:** Open Group. (2023). *ArchiMate 3.2 Specification*. The Open Group. https://pubs.opengroup.org/architecture/archimate32-doc/

**Contribution:** Specifies the current ArchiMate metamodel — the primary formal EA notation standard. Defines element types, relationship types, modeling aspects (active structure, behavior, passive structure), layers (business, application, technology), and cross-cutting aspects (motivation, strategy, implementation and migration). Includes the Plateau and Gap constructs in the Implementation and Migration layer, which support transformation roadmap modeling. Does not include any element types or relationship types specific to AI initiatives.

**Relevance to research question:** The foundational specification that this research extends. Establishes the existing metamodel vocabulary, the formal extension mechanisms (ArchiMate profiles), and the existing constructs (Plateau, Gap, Work Package) that can support AI transformation roadmap modeling once AI-specific elements are added.

**Key limitation:** No native AI constructs. The specification itself, by its absence of AI-specific elements, constitutes the primary evidence of the research gap.

---

#### Paper D3: Ntentos, Zdun & Rinderle-Ma (2026)

**Reference:** Ntentos, E., Zdun, U., & Rinderle-Ma, S. (2026). RAD-AI: Rethinking architecture documentation for AI-augmented ecosystems. *Proceedings of the IEEE International Conference on Software Architecture (ICSA 2026)*. https://arxiv.org/pdf/2603.28735

**Contribution:** Proposes RAD-AI, an extension of the arc42 and C4 software architecture documentation frameworks with eight AI-specific sections and three C4 diagram extensions. Provides systematic mapping to EU AI Act Annex IV compliance requirements, demonstrating that existing software architecture frameworks cover only approximately 36% of regulatory documentation requirements for high-risk AI systems; RAD-AI raises this to approximately 93%. Empirically evaluated by six experienced software architecture practitioners.

**Relevance to research question:** The only published work extending an architecture documentation framework with native AI constructs. Directly analogous to what this doctoral research does for ArchiMate at the enterprise level. Establishes that architecture framework extensions for AI are both necessary and achievable, and provides methodological precedent for the approach.

**Key limitation:** Extends arc42 and C4 (software architecture level, system-centric) rather than ArchiMate (enterprise architecture level, organization-centric). Does not address business capabilities, cross-domain integration across EA layers, or transformation roadmap modeling. The unit of analysis is the software system, not the enterprise.

---

#### Paper D4: Kotusev (2021)

**Reference:** Kotusev, S. (2021). *The Practice of Enterprise Architecture: A Modern Approach to Business and IT Alignment*. SK Publishing.

**Contribution:** Provides the most comprehensive current treatment of EA practice, covering how organizations actually conduct enterprise architecture work — including the use of ArchiMate, TOGAF, and related frameworks — and the gap between EA theory and organizational practice. Documents that EA practice has not yet developed standard conventions for representing AI initiatives in architectural models.

**Relevance to research question:** Establishes that the absence of AI-specific EA modeling conventions is not merely a theoretical gap in the specification literature but a practical gap in how EA is actually conducted in organizations. Grounds the research problem in practitioner reality rather than specification theory alone.

**Key limitation:** Descriptive analysis of current EA practice; does not propose a formal metamodel extension or new modeling constructs.

---

## 6. Cross-Stream Synthesis

### 6.1 Summary Table

| Paper | Stream | Unit of Analysis | AI Type Classification | Autonomy Level | EA Domain Integration | Roadmap Modeling |
|-------|--------|-----------------|----------------------|----------------|----------------------|-----------------|
| Parasuraman et al. (2000) | A | Individual system | Partial (4 processing types) | Yes (10-point scale) | No | No |
| Morris et al. (2023) | A | Individual system | No | Yes (6 levels) | No | No |
| Davenport & Ronanki (2018) | B | Enterprise | Yes (3 categories) | No | No | No |
| Theofanos et al. / NIST AI 200-1 (2024) | B | Use activity | Yes (16 activities) | No | No | No |
| **Stantchev & Borovac (2026)** | C | Enterprise | **Yes (6 types)** | **Yes (6 levels)** | **No** | **No** |
| Weill et al. / MIT CISR (2022) | C | Enterprise | No | Partial (4 stages) | No | No |
| Iansiti & Lakhani (2020) | C | Enterprise | No | Partial | No | No |
| ISO/IEC 42001:2023 | C | Organization | No | No | No | No |
| Rittelmeyer & Sandkuhl (2021) | D | EA components | No | No | Descriptive | No |
| Open Group / ArchiMate 3.2 (2023) | D | Enterprise | No | No | Yes (existing) | Yes (Plateau/Gap) |
| Ntentos et al. / RAD-AI (2026) | D | Software system | Partial | Partial | No (system-level) | No |
| Kotusev (2021) | D | EA practice | No | No | Descriptive | No |
| **This research (target)** | — | Enterprise | **Yes (reuses Stantchev)** | **Yes (reuses Stantchev)** | **Yes (new)** | **Yes (new)** |

### 6.2 Key Pattern

The table reveals a clean and structural gap: the column pair "EA Domain Integration + Roadmap Modeling" is empty across all 12 included works. Stantchev and Borovac (2026) achieve the strongest classification result (AI types + autonomy levels) but explicitly scope out EA integration and roadmap support. ArchiMate 3.2 has the infrastructure for roadmap modeling (Plateau and Gap constructs) but lacks AI-specific elements. RAD-AI demonstrates that architecture framework extensions for AI are achievable but operates at the software system level with a compliance focus. No work occupies the intersection of all four columns.

---

## 7. Key Findings

**Finding 1 — The classification gap (Stantchev & Borovac, 2026).**
The most significant recent contribution to enterprise AI classification closes the integration gap across Streams A, B, and C: no prior framework had combined AI technology types with autonomy levels in a single structure at the enterprise level. Stantchev and Borovac's 6×6 matrix resolves this gap. However, the paper explicitly excludes enterprise architecture from its scope as a methodologically distinct adjacent domain.

**Finding 2 — The architectural gap (Rittelmeyer & Sandkuhl, 2021; Open Group, 2023).**
The only structured literature review on AI and enterprise architecture (Rittelmeyer & Sandkuhl, 2021) documents that EA practice has no standard conventions for representing AI-specific architectural elements. The ArchiMate 3.2 specification confirms this: no element types or relationship types specific to AI initiatives appear in the current standard.

**Finding 3 — The adjacent precedent (Ntentos et al., 2026).**
RAD-AI demonstrates that extending an architecture framework with native AI constructs is both necessary and achievable, with measurable improvement in regulatory compliance coverage. However, the extension targets software architecture (arc42/C4, system level) rather than enterprise architecture (ArchiMate, organizational level), and does not address business capability integration or transformation roadmap modeling.

**Finding 4 — The roadmap gap (all included works).**
No included work provides a formal mechanism for modeling the organizational transition from traditional operating models through AI-augmented configurations toward AI-native structures as a transformation roadmap with explicit architectural plateaus and work packages. ArchiMate 3.2 has the formal constructs for this (Plateau, Gap, Implementation Event) but they are currently populated only with conventional architectural elements, not AI-specific ones.

**Finding 5 — The combinatorial gap.**
The gap this research addresses is not the absence of any single feature but the absence of their combination: AI technology type classification (Stantchev), integrated with existing EA domains (ArchiMate), supporting transformation roadmap definition (ArchiMate Implementation & Migration layer), at the enterprise level (not system level). No existing work combines all four.

---

## 8. Limitations of this Review

This is a mini systematic review (12 included papers) conducted as a doctoral course deliverable, not a comprehensive systematic review. Three limitations apply.

First, the search was conducted across three databases plus gray literature; a comprehensive review would additionally cover Web of Science, Springer Link, and the SSRN preprint server. The 12 included papers are sufficient to establish the gap with confidence given the specificity of the research question, but the synthesis may miss relevant work in adjacent literatures.

Second, the gray literature search was structured but not exhaustive. Enterprise architecture practice produces a significant body of institutional and consulting reports (Gartner, Forrester, Open Group Technical Papers) that are not indexed in academic databases. These were not systematically searched.

Third, Stream D (EA Metamodeling and AI) is the thinnest stream by paper count, reflecting the genuine sparseness of the literature in this area rather than a search deficiency — this sparseness is itself evidence of the gap.

The PRISMA flow diagram (`04_literature/prisma_diagram.png`) documents the full identification, screening, and inclusion process for transparency.

---

## 9. References

Davenport, T. H., & Ronanki, R. (2018). Artificial intelligence for the real world. *Harvard Business Review, 96*(1), 108–116.

Iansiti, M., & Lakhani, K. R. (2020). *Competing in the Age of AI: Strategy and Leadership When Algorithms and Networks Run the World*. Harvard Business Review Press.

ISO/IEC 42001:2023. *Artificial Intelligence — Management System*. International Organization for Standardization.

Kotusev, S. (2021). *The Practice of Enterprise Architecture: A Modern Approach to Business and IT Alignment*. SK Publishing.

Morris, M. R., Sohl-Dickstein, J., Fiedel, N., Warkentin, T., Dafoe, A., Faust, A., Farabet, C., & Legg, S. (2023). Levels of AGI: Operationalizing progress on the path to AGI. *arXiv preprint arXiv:2311.02462*.

Ntentos, E., Zdun, U., & Rinderle-Ma, S. (2026). RAD-AI: Rethinking architecture documentation for AI-augmented ecosystems. *Proceedings of the IEEE International Conference on Software Architecture (ICSA 2026)*. https://arxiv.org/pdf/2603.28735

Open Group. (2023). *ArchiMate 3.2 Specification*. The Open Group.

Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., Chou, R., Glanville, J., Grimshaw, J. M., Hróbjartsson, A., Lalu, M. M., Li, T., Loder, E. W., Mayo-Wilson, E., McDonald, S., … Moher, D. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ, 372*, n71. https://doi.org/10.1136/bmj.n71

Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics – Part A: Systems and Humans, 30*(3), 286–297.

Rittelmeyer, J. D., & Sandkuhl, K. (2021). Effects of artificial intelligence on enterprise architectures: A structured literature review. *2021 IEEE 25th International Enterprise Distributed Object Computing Workshop (EDOCW)*, pp. 130–137. https://doi.org/10.1109/EDOCW52865.2021.00042

Stantchev, V., & Borovac, D. (2026). A novel enterprise AI classification framework for business transformation: A structured literature review and integration of AI types and autonomy levels. *Information, 17*(7), 646. https://doi.org/10.3390/info17070646

Theofanos, M., Choong, Y.-Y., & Jensen, K. (2024). *AI Use Taxonomy: A Human-Centered Approach* (NIST AI 200-1). National Institute of Standards and Technology.

Weill, P., Woerner, S. L., & Sebastian, I. M. (2022). *Building Enterprise AI Maturity*. MIT Center for Information Systems Research (MIT CISR), Research Briefing.

---

## AI Use Disclosure

AI tools were used for literature synthesis, organization of the stream structure, table formatting, and language refinement in the preparation of this document. The identification of the four-stream structure, the inclusion and exclusion criteria, the interpretation of each included paper's contribution and limitation, and the gap findings (Section 7) represent the author's original analytical contribution, developed through the research sessions and informed by direct reading of the primary sources — in particular the full text of Stantchev and Borovac (2026).
