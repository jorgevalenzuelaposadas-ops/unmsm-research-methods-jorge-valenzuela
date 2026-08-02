# Data Management Plan — AI Architecture Maturity Survey (LatAm 2026)

**Course:** Research Methods and Scientific Integrity in AI and Advanced Technologies
**Program:** Doctoral Program in Deep Technologies — UNMSM
**Author:** Jorge M. Valenzuela P.
**Session:** 10 — Responsible Data Management: FAIR Principles & Privacy
**Deliverable:** `10_data_mgmt/data_management_plan.md`
**Basis:** FAIR principles (Wilkinson et al., 2016) + Peru Law 29733 + GDPR where relevant

---

## 1. Dataset summary

| Attribute | Value |
|---|---|
| Dataset | AI Architecture Maturity Snapshot — LatAm 2026 |
| Instances | 23 (analytical), 22 (binary modelling working set) |
| Format | CSV (UTF-8 with BOM), raw source in XLSX |
| Sensitivity | Low — organisational descriptions, no personal identifiers in analytical set |
| Collection window | 7–23 July 2026 |
| Versioning | DVC (`survey_latam_2026.csv.dvc`, raw `survey_latam_2026_raw.xlsx.dvc`) |

## 2. FAIR principles

### Findable
- The dataset has a stable location and filename within the private research repository, tracked by a DVC pointer that records its content hash. Within the doctoral programme it is identifiable by the survey title and collection window. A public DOI is **not** minted because the data remains private (see §5).

### Accessible
- Access is via the private GitHub repo + DVC remote. Retrieval protocol is documented (`git clone` → `dvc pull`). Access is restricted to the author and the course evaluator; the data is not openly downloadable, by design, given the privacy considerations for small sectors.

### Interoperable
- The data uses an open, non-proprietary format (CSV/UTF-8). Column semantics are documented in the Dataset Datasheet (`07_model_card/datasheet.md`), mapping each column to its survey question and to the enterprise-architecture metamodel dimension it represents.

### Reusable
- Provenance (collection method, dates, preprocessing steps) is documented in the datasheet. A usage restriction is explicit: the LatAm dataset must **not** be merged with the future English-language international dataset, as they constitute separate comparative strata.

## 3. Anonymisation strategy

- **No direct identifiers** are present in the analytical dataset: no name, no organisation name, no role, no contact field.
- **The one identifiable field** collected (optional email, for the aggregate report) was, by form design, to be handled separately from responses; it was blank for 19 of 23 respondents and was **removed entirely** from the analytical file before any analysis.
- **Quasi-identifier risk (k-anonymity view).** With n=23 and small strata (academic n=1, público n=8), a rich combination of categorical answers could in principle single out a respondent. Mitigation: the raw dataset is not published; only aggregate statistics are reported. No cell-level sector-by-organisation table is released. This effectively enforces a "do-not-disaggregate-below-safe-cell-size" rule rather than a formal k-anonymity transform, which would distort such a small dataset.
- **No differential privacy** is applied: at n=23 the noise required would overwhelm the signal. The chosen protection is non-publication of raw rows plus aggregate-only reporting.

## 4. Legal compliance

### Peru — Ley 29733 (Ley de Protección de Datos Personales)
- The only personal datum collected was an optional email, gathered with a stated, limited purpose (aggregate report delivery), separately from responses, and used for no other purpose. It was removed from the analytical set.
- No sensitive personal data (as defined by Law 29733 — health, biometric, etc.) was collected.
- Respondents were informed of the research purpose; participation was voluntary; data is stored securely in a private repository.

### GDPR (where an EU respondent is involved)
- The lawful basis analogue is consent (voluntary completion) with purpose limitation and data minimisation. Given anonymisation and non-publication, residual GDPR exposure is low. No cross-border transfer of personal data occurs because the identifiable field was removed.

## 5. Storage, backup, retention

- **Storage.** Analytical CSV and raw XLSX tracked via DVC; code and pointers in a private GitHub repository.
- **Backup.** DVC remote (local at present; a grader-accessible remote to be configured before final submission) plus GitHub for code/pointers.
- **Retention.** Data retained for the duration of the doctoral research. The optional-email field was not retained in the analytical set at any point.
- **Access control.** Private repository; collaborator access granted only to the course evaluator.

## 6. Legal-compliance checklist

- [x] No sensitive personal data (health, biometric) collected
- [x] Only personal datum (email) optional, purpose-limited, and removed from analytical set
- [x] Respondents informed of purpose; participation voluntary
- [x] Data minimisation applied (no name/org/role collected)
- [x] Raw rows not published; aggregate-only reporting for small strata
- [x] Open, non-proprietary storage format (CSV/UTF-8)
- [x] Provenance and column semantics documented (datasheet)
- [x] Usage restriction recorded (no merge with international dataset)
- [ ] Grader-accessible DVC remote configured (pending, before final submission)

## 7. AI Use Disclosure

This DMP was drafted with AI assistance to structure the FAIR/legal content against the study's actual data handling. The compliance decisions and the anonymisation strategy reflect the author's design choices, reviewed and approved. Green/Amber zone; disclosed per course policy.
