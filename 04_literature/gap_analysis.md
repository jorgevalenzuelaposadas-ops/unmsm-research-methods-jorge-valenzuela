# Gap Analysis

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies – UNMSM
**Author:** Jorge M. Valenzuela P.
**Deliverable:** `04_literature/gap_analysis.md` — Session 4

---

## 1. Purpose of this Document

This gap analysis identifies the specific research gap this doctoral study addresses. It uses the structured literature review conducted by Stantchev and Borovac (2026) as its primary analytical base, supplemented by adjacent work in enterprise architecture documentation and EA metamodeling. The analysis follows a two-layer logic: first, it characterizes the gap that Stantchev and Borovac identified and addressed; second, it characterizes the residual gap that their solution leaves open — which is the gap this research targets.

---

## 2. Literature Streams Reviewed

Stantchev and Borovac (2026) conducted a PRISMA 2020 structured literature review across 24,223 records from six information sources, selecting 28 anchor works for narrative synthesis. Their review organized the existing literature into three streams, each with a distinct unit of analysis and a distinct classification question.

### Stream A — Automation and Autonomy Foundations

This stream originates in human–machine systems research, beginning with Sheridan and Verplank's (1978) ten-level scale of automation and extended by Parasuraman, Sheridan, and Wickens (2000), who introduced a two-dimensional model pairing types of cognitive processing with levels of automation. Subsequent work includes the Levels of AGI framework (Morris et al., 2023), the user-role-based agent autonomy model (Feng, McDonald, and Zhang, 2024), the eight-dimensional INSYTE framework (Porter et al., 2025), and the SAE J3016 driving-automation taxonomy (2021). Across all these contributions, the unit of analysis is consistently the **individual AI system**, not the enterprise. The stream characterizes the autonomy and structural properties of a single system in depth, but does not extend to classifying AI across an organization's functional domains.

### Stream B — AI Taxonomies and Capability Classifications

This stream comprises classifications of AI as a technology class, produced primarily by policy research institutions. Key contributions include the EIT Cross-KIC taxonomy of the European AI ecosystem (eight capability categories), the JRC AI Watch operational definition (five core domains, three transversal domains), and NIST AI 200-1 (sixteen human–AI activities). Management-oriented taxonomies include Davenport and Ronanki's three-category framework (process automation, cognitive insight, cognitive engagement) and the Suitability for Machine Learning rubric by Brynjolfsson and Mitchell (2017). These frameworks classify **what AI is and what it does**, but none pairs those categories with autonomy levels or enterprise deployment contexts.

### Stream C — Enterprise and Generative AI Frameworks

This stream addresses the **enterprise as a deployer of AI**, covering structural taxonomies, agentic architectures, maturity models, and standards. Key contributions include Herrmann's (2021) unified AI framework for enterprise applications, Bashir's Strategic Enterprise AI hierarchy, Stein's (2024) generative AI complexity ladder, Sapkota, Roumeliotis, and Karkee's (2024) agent–agentic taxonomy, Panigrahy's (2024) multi-agentic systems architecture, the MIT CISR four-stage enterprise AI maturity model (Weill, Woerner, and Sebastian, 2022), Iansiti and Lakhani's AI factory concept, and AI management standards ISO/IEC 42001:2023 and NIST AI RMF 1.0. The stream typically classifies enterprise AI along a **single axis** — structural categories, complexity ladders, or staged maturity progressions — without integrating AI technology types with autonomy levels.

---

## 3. Gap Identified by Stantchev and Borovac (2026)

Stantchev and Borovac (2026) identify a structural gap that cuts across all three streams. Each stream addresses a different question:

- Stream A asks: *how autonomous is a given system?*
- Stream B asks: *what type of AI technology does it represent?*
- Stream C asks: *at what stage of adoption maturity does the enterprise sit?*

No framework across all three streams answers the integrated question that a board commissioning AI transformation actually asks: **which AI technology types, at which autonomy levels, with what concrete applications across enterprise functional areas?**

To address this gap, they propose the Enterprise AI Classification Framework — a 6×6 matrix combining six AI technology types (Decision, Predictive, Generative, Conversational, Visual, and Physical AI) with six levels of human–AI authority and coordination (L1 Assistive through L5 Autonomous, plus L6 Orchestrated). Each of the 36 cells corresponds to concrete enterprise business applications. A computational pilot study with 20 adjudicated cases and 12 LLM-simulated personas across 30 vignettes provides preliminary reliability evidence (α ≥ 0.70). Full empirical validation across approximately 250 decision-makers from 20 industries is in preparation.

Their contribution resolves the classification gap at the **management decision-making level**: it gives boards, functional leaders, and technical teams a shared vocabulary for describing which AI they are deploying and at what degree of autonomy.

---

## 4. The Residual Gap: What Stantchev and Borovac (2026) Do Not Address

The Stantchev and Borovac framework is a significant contribution to enterprise AI classification. However, it operates at the **management classification layer** and explicitly excludes adjacent domains. The authors state that AI governance — including risk management, accountability structures, and compliance frameworks — is complementary to classification but methodologically distinct, and is not integrated into their study. Enterprise architecture is not mentioned as a domain of application or extension.

Three structural limitations create the residual gap that this doctoral research addresses.

### 4.1 No Connection to Existing Architectural Domains

The 6×6 matrix classifies AI deployments as standalone objects — by type and autonomy level — but does not connect them to the architectural domains that already exist in an organization: the business layer (capabilities, processes, roles), the application layer (services, interfaces, components), the data layer (datasets, data objects, flows), and the technology layer (infrastructure nodes, platforms, networks). 

When an enterprise deploys a Predictive AI system at L3 (Supervised) for credit scoring, that deployment has architectural consequences: it changes how the credit assessment business capability is executed, which application services are involved, what data is consumed and produced, and what infrastructure it runs on. These cross-domain consequences are invisible in Stantchev's matrix. An EA practitioner using the 6×6 framework cannot trace those consequences to the organization's existing architectural models or assess the full transformation impact of an AI initiative portfolio.

### 4.2 No Roadmap Modeling Support

The framework produces a static snapshot: a classification of AI deployments at a given point in time. It does not support the modeling of transformation trajectories — the transition from a current state (AS-IS), in which business capabilities are executed by human processes or legacy applications, through an intermediate state (AI-augmented), in which AI assists human decision-making, toward a target state (AI-native), in which AI systems constitute the core execution layer of business capabilities.

Enterprise architecture practice relies on the ability to model both the current and target states of an organization's architecture and to define a transformation roadmap with explicit transition plateaus and work packages. Stantchev's framework has no constructs for this temporal dimension of AI transformation.

### 4.3 No Formal Modeling Notation

The 6×6 matrix is a management classification instrument, not a formal architectural modeling construct. It does not integrate with the notation standards that EA practitioners use — specifically ArchiMate 3.2, the Open Group's open notation standard for enterprise architecture modeling. ArchiMate currently lacks native element types for AI models, AI agents, training datasets, knowledge bases, AI provider dependencies, and the relationship types needed to represent cognitive delegation, AI-mediated automation, or data lineage. The Stantchev framework does not address this absence and was not designed to do so.

A separate but adjacent contribution, RAD-AI (Ntentos, Zdun, and Rinderle-Ma, 2026), extends the arc42 and C4 software architecture documentation frameworks for AI-augmented ecosystems, focused on EU AI Act compliance at the **code architecture level**. This work addresses software architecture (system level) rather than enterprise architecture (organizational level), and does not provide transformation roadmap support or business capability integration.

---

## 5. Gap Summary Table

| Dimension | Stantchev & Borovac (2026) | RAD-AI / Ntentos et al. (2026) | **This research** |
|---|---|---|---|
| AI technology type classification | Yes (6 types) | Partial (system level) | Yes (reuses Stantchev taxonomy) |
| AI autonomy level classification | Yes (6 levels) | Partial (system level) | Yes (reuses Stantchev levels) |
| Integration with EA domains (business, app, data, tech) | No | No | **Yes** |
| ArchiMate metamodel extension | No | No (arc42/C4) | **Yes** |
| AS-IS → TO-BE roadmap modeling | No | No | **Yes** |
| Business capability lens | No | No | **Yes** |
| Empirical context | Global (20 industries, in preparation) | European (EU AI Act) | Latin America / Peru |

---

## 6. Research Gap Statement

No existing work extends an enterprise architecture metamodel with constructs that simultaneously:

1. Represent AI initiatives by AI technology type and autonomy level — incorporating the classification logic of Stantchev and Borovac (2026) — as first-class architectural elements;
2. Connect those AI elements to existing architectural domains (business, application, data, technology) through formally defined relationship types, enabling cross-domain traceability of AI initiative portfolios; and
3. Support the explicit definition of transformation roadmaps — using existing EA metamodel constructs for plateaus and gaps — that map the organizational transition from traditional operating models through AI-augmented configurations toward AI-native structures.

This triple absence constitutes the research gap this doctoral study addresses. The gap is structural: it cannot be resolved by extending Stantchev's management classification matrix, because the missing layer is architectural modeling formalism, not management taxonomy. And it cannot be resolved by extending software architecture documentation frameworks such as arc42 or C4, because the missing layer is enterprise-level integration with business capabilities and organizational transformation roadmaps, not system-level technical documentation.

---

## 7. Implications for Research Design

The gap analysis confirms the research question and the Design Science Research methodology.

The research question directly targets the triple absence: how should an enterprise architecture metamodel be extended to represent AI initiatives — in their dimensions of AI technology type and autonomy level — integrated with existing architectural domains, to support explicit definition of a transformation roadmap toward AI-augmented and AI-native organizations?

The DSR methodology is appropriate because the gap requires the creation of a formal artifact — a metamodel extension — not merely an empirical study or a theoretical model. Stantchev and Borovac's framework provides the semantic foundation for the AI type and autonomy level dimensions of that artifact; the doctoral contribution consists in formalizing those dimensions as ArchiMate stereotypes and relationship types, integrating them with existing EA domains, and demonstrating their utility in transformation roadmap modeling.

---

## 8. References

Davenport, T. H., & Ronanki, R. (2018). Artificial intelligence for the real world. *Harvard Business Review, 96*(1), 108–116.

Herrmann, A. (2021). A unified framework for artificial intelligence in enterprise applications. *Proceedings of the 29th European Conference on Information Systems (ECIS 2021)*.

Iansiti, M., & Lakhani, K. R. (2020). *Competing in the Age of AI: Strategy and Leadership When Algorithms and Networks Run the World*. Harvard Business Review Press.

Morris, M. R., Sohl-Dickstein, J., Fiedel, N., Warkentin, T., Dafoe, A., Faust, A., Farabet, C., & Legg, S. (2023). Levels of AGI: Operationalizing progress on the path to AGI. *arXiv preprint arXiv:2311.02462*.

NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.

Ntentos, E., Zdun, U., & Rinderle-Ma, S. (2026). RAD-AI: Rethinking architecture documentation for AI-augmented ecosystems. *Proceedings of the IEEE International Conference on Software Architecture (ICSA 2026)*.

Open Group. (2023). *ArchiMate 3.2 Specification*. The Open Group.

Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics – Part A: Systems and Humans, 30*(3), 286–297.

SAE International. (2021). *Taxonomy and Definitions for Terms Related to Driving Automation Systems for On-Road Motor Vehicles (SAE J3016_202104)*. SAE International.

Sheridan, T. B., & Verplank, W. L. (1978). *Human and Computer Control of Undersea Teleoperators*. MIT Man–Machine Systems Laboratory Technical Report.

Stantchev, V., & Borovac, D. (2026). A novel enterprise AI classification framework for business transformation: A structured literature review and integration of AI types and autonomy levels. *Information, 17*(7), 646. https://doi.org/10.3390/info17070646

Weill, P., Woerner, S. L., & Sebastian, I. M. (2022). *Building Enterprise AI Maturity*. MIT Center for Information Systems Research (MIT CISR).

---

## AI Use Disclosure

AI tools were used for literature synthesis, structure organization, and language refinement in the preparation of this document. The gap identification, the three-layer residual gap argument (no EA domain integration, no roadmap modeling, no formal notation), and the gap summary table represent the author's original analytical contribution developed through the research sessions and prior course deliverables.
