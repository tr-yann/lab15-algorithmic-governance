# Retrospective: Lab 15

## What Worked Well
- **Decision traceability:** The rule catalogue, version history and decision trace make it possible to reconstruct why a customer received a particular outcome.
- **Control ownership:** Assigning clear responsibilities to Credit Risk, Legal, Compliance, the DPO and Security prevents the supplier from becoming the de facto decision owner.
- **Customer safeguards:** Human review, explanation and contest routes are treated as operational controls rather than policy statements alone.

## What I Would Improve
- **Outcome monitoring:** Establish a baseline for approval/refusal rates, overrides, complaints, appeals and data-quality defects. Analyse relevant customer groups lawfully and proportionately.
- **Change assurance:** Require regression tests, independent approval and staged rollout for material changes to decision rules or thresholds.
- **Operational readiness:** Exercise the kill switch, rollback, customer remediation and supplier escalation procedures before production.

## Residual Risks
- **Rule complexity:** Interacting rules and exceptions can create outcomes that are difficult for staff and customers to understand. Maintain a simplified decision rationale and periodic rule rationalisation.
- **Data quality:** Incorrect or stale source data may produce unfair outcomes even where the rule logic is correct. Establish data ownership, reconciliation and correction paths.
- **Supplier dependency:** A supplier outage or loss of support may disrupt credit decisions. Maintain tested continuity, data portability and exit arrangements.
- **Legal interpretation:** Article 22 applicability depends on the actual decision process and its effects. Obtain jurisdiction-specific legal review rather than relying on a generic technology classification.
