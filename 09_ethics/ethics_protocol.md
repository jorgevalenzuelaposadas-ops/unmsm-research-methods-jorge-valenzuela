# Ethics Protocol — AI Architecture Maturity Survey (LatAm 2026)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 9 — Research Ethics in AI: Principles, IRBs & Case Studies
**Deliverable:** `09_ethics/ethics_protocol.md`
**Basis:** Belmont Report (1979) principles + CONCYTEC/UNMSM research-integrity requirements

---

## 1. Study overview

The study collects, via an anonymous online questionnaire, organisational descriptions of AI initiatives across Latin American sectors, to empirically ground a doctoral research question on extending enterprise-architecture metamodels to represent AI initiatives. The human-subjects footprint is limited: respondents describe *organisational* AI deployments, not personal data, and participation is voluntary and anonymous.

## 2. Belmont principles applied

### 2.1 Respect for persons (autonomy)

- **Voluntary participation.** The survey was distributed through professional networks (LinkedIn, WhatsApp); no respondent was obligated, incentivised, or coerced. Completion is itself the act of consent.
- **Informed consent.** The form stated its research purpose and stated that the optional email field (for receiving an aggregate benchmark report) would be **managed separately from responses to preserve analytical anonymity and used for no other purpose.** Respondents could complete the survey without providing an email.
- **Right to withdraw.** Because responses are anonymous and no identifier links a person to a row, a respondent may decline any question or abandon the form at any point without consequence.

### 2.2 Beneficence (maximise benefit, minimise harm)

- **Benefits.** Respondents who opted in receive an aggregate benchmark of their sector; the field benefits from evidence on AI-maturity distribution across LatAm sectors.
- **Risks and minimisation.** The principal risk is inadvertent identification of a respondent or their organisation. This is minimised by: collecting no organisation name, no role title, and no personal identifiers in the analytical set; dropping the optional email column before analysis; and reporting only aggregate statistics (n=23 total), never individual rows.
- **Small-sample disclosure risk.** With n=23 and some sectors small (academic n=1), there is a residual re-identification risk if raw rows were published. Mitigation: the raw dataset is **not** published; only aggregate results and the de-identified analytical file (no email) are retained, tracked privately via DVC.

### 2.3 Justice (fair distribution of burdens and benefits)

- **Equitable recruitment.** No sector was excluded; the sampling frame aimed to reach public, private, financial, and academic organisations. The observed skew toward non-public respondents (n=14 vs. público n=8) is acknowledged as a limitation of convenience sampling, not a deliberate exclusion, and is itself examined in the Session 11 bias audit.
- **Benefit sharing.** The aggregate report is offered to all opt-in respondents regardless of sector.

## 3. CONCYTEC / UNMSM alignment

- The study adheres to CONCYTEC's national code of scientific integrity: honest data collection, no fabrication or falsification, transparent disclosure of AI-tool assistance (see `12_integrity/ai_use_policy.md`), and accurate reporting including of negative or limiting findings (e.g., the small sample and the public-sector disparity are reported, not hidden).
- The study involves no vulnerable populations, no minors, no health data, and no biometric data; it is low-risk under UNMSM human-subjects considerations. Should the doctoral work later involve institutional interviews (CIOs, regulators), a separate, fuller ethics protocol with signed informed consent will be prepared.

## 4. Data-protection linkage

Personal-data handling (the optional email), anonymisation strategy, and legal compliance (Peru Law 29733, GDPR where relevant) are specified in the Data Management Plan (`10_data_mgmt/data_management_plan.md`). In brief: the email field was collected separately in intent, was blank for 19 of 23 respondents, and was removed entirely from the analytical dataset.

## 5. Risks specific to AI research

- **Re-identification via inference.** Even without direct identifiers, a rich combination of categorical answers could in principle narrow down a respondent. Mitigation: no publication of raw rows; aggregate-only reporting.
- **Secondary use.** The dataset will not be repurposed beyond the stated research aim, nor merged with the future international survey (a separate instrument and consent context).

## 6. Anticipated ethical tension (for reflective log)

The sharpest tension surfaced by this protocol is between **transparency of findings** and **protection of small sectors**: reporting the público/no-público disparity (a genuine, policy-relevant finding) requires care that no público respondent — of which there are only 8 — becomes identifiable through disaggregated reporting. The resolution adopted is to report the disparity only at the aggregate metric level (disparate impact ratio), never as individual sector-by-organisation breakdowns.

## 7. AI Use Disclosure

This protocol was drafted with AI assistance to structure the Belmont/CONCYTEC content and to align it with the study's actual data-handling. The consent wording reflects the actual survey form; the ethical judgments and risk assessments are the author's, reviewed and approved. Green/Amber zone; disclosed per course policy.
