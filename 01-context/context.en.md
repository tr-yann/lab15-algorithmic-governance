# Context: Rules-Based Automated Credit Decisions

## Scenario
FinBank intends to procure a third-party rules engine for parts of its consumer-credit journey. The engine applies documented eligibility criteria, affordability thresholds and decision tables. It may recommend an outcome to a credit officer or, for narrowly defined low-impact cases, execute a pre-approved decision. It applies deterministic rules and documented decision tables.

## Principal Risks
1. **Fundamental rights and customer treatment:** Incorrect, opaque or discriminatory rules may unfairly deny access to credit or apply inconsistent terms.
2. **Data protection:** The institution must identify the lawful basis, purposes, data categories, retention periods, data sources and controller/processor roles. A DPIA may be required.
3. **Automated decisions:** Where a decision is based solely on automated processing and produces legal or similarly significant effects, GDPR Article 22 restrictions and safeguards must be assessed.
4. **Operational and security risk:** Unauthorised rule changes, stale data, API abuse, excessive privileges, weak audit trails or supplier outages may corrupt decisions.

## Governance and Compliance Constraints
- GDPR principles, data-subject rights and Article 22 safeguards where applicable.
- Applicable consumer-credit, equality, anti-discrimination and conduct-of-business requirements in each operating jurisdiction.
- EBA guidance and supervisory expectations relevant to loan origination, creditworthiness assessment and governance, where applicable.
- Contractual controls for processing, security, audit rights, subprocessors, incidents, business continuity and exit.

## Success Criteria
1. A documented legal and risk classification for each decision type.
2. A complete supplier assessment with evidence and accountable owners.
3. Traceable rule versions, decision inputs, outputs, overrides and approvals.
4. Human review, explanation and contest mechanisms appropriate to the decision.
5. Tested rollback, incident handling and customer-remediation procedures.


FinBank is a fictional case-study organisation. The scenario and decision records are illustrative and do not evidence a deployed credit-decision service, a real customer outcome or legal approval.
