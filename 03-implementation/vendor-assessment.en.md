# Third-Party Rules Engine Assessment

## 1. Supplier and service
- **Supplier:** DecisionFlow Ltd (fictional)
- **Service:** CreditRules Platform
- **Version:** 2.4 (illustrative)
- **Processing role:** Processor acting on documented controller instructions, subject to legal confirmation.

## 2. Decision logic and transparency
- **Question:** Can the supplier provide the complete rule catalogue, decision tables, reason codes and version history?
  - **Illustrative response:** Yes. Each rule has an owner, rationale, approval record, effective date and change history.
- **Question:** Can FinBank reproduce a specific customer outcome?
  - **Illustrative response:** Yes, using the recorded rule version, input snapshot, reason codes and execution timestamp.
- **Evidence required:** Rule catalogue, sample decision trace, test cases, release notes and change approvals.

## 3. Data protection
- **Question:** Which personal data fields are collected, inferred or returned?
- **Question:** What are the purposes, lawful basis, retention schedule and data-subject rights workflow?
- **Question:** Are subprocessors, international transfers or remote support access involved?
- **Evidence required:** Data-flow diagram, processing agreement, subprocessor list, retention/deletion evidence, security measures and DPIA where required.

## 4. Security and resilience
- **Question:** Are administrative access, MFA, segregation of duties and privileged activity logging enforced?
- **Question:** Are APIs authenticated, rate-limited and protected against replay, tampering and unauthorised data access?
- **Question:** Are rule packages signed or integrity-checked, and can a prior approved version be restored?
- **Question:** Are independent security tests, incident notification and continuity tests available?
- **Evidence required:** Access review, API test summary, change-control sample, penetration-test executive summary, incident SLA and recovery test.

## 5. Fairness, accuracy and customer safeguards
- **Question:** Does the supplier test outcomes across relevant customer groups using lawful, proportionate methods?
- **Question:** Are proxy variables, data quality defects and inconsistent thresholds assessed?
- **Question:** Can FinBank explain the principal factors and rule references behind an outcome in understandable language?
- **Question:** Can a customer request human intervention and contest an outcome where applicable?
- **Evidence required:** Test methodology, outcome analysis, documented limitations, customer notice and appeal workflow.

## 6. CISO / DPO / Credit Risk assessment
- **Initial rating:** Medium, pending evidence review.
- **Conditions before production:** Complete legal assessment including Article 22 applicability; approve the DPIA where required; validate rule accuracy and outcome testing; sign the processing and security terms; verify audit rights, incident SLAs, exit and deletion; and test human review and rollback.
- **Decision:** No production approval until all conditions are closed by named control owners.
