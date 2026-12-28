# Automated Decision System Incident Response Playbook

## 1. Scenario
A rules-engine release causes a material increase in credit refusals for a defined customer segment. Initial triage indicates a changed affordability threshold and a possible source-data mapping defect.

## 2. Detection and triage
1. Detect unusual approval/refusal rates, complaints, override rates, data-quality failures or deviations from approved thresholds.
2. Open an incident record; assign an incident lead, Credit Risk owner, DPO and Legal contact.
3. Identify affected rule versions, deployment windows, data sources and customer cohorts.
4. If customer harm or systemic impact is plausible, suspend the affected rule or route all impacted cases to qualified human review. Preserve safe service where possible.

## 3. Investigation and evidence preservation
1. Preserve immutable copies of rule versions, approvals, input provenance, decision traces, system logs and deployment records.
2. Compare the affected release with the last approved version and reproduce representative outcomes.
3. Check source-data mapping, threshold configuration, access logs, unauthorised changes and supplier activity.
4. Assess the scale of impact, customer detriment, disparate outcomes, data-protection implications and any personal-data breach.
5. Do not overwrite or silently correct historical decision records.

## 4. Containment and recovery
1. Roll back to the last validated rule set or disable the affected decision path.
2. Require documented human review for affected applications and any decisions with significant customer impact.
3. Correct the data or rule defect through maker-checker approval and regression testing.
4. Reprocess affected cases where lawful and appropriate; notify and remediate impacted customers through approved channels.
5. Resume automation only after independent validation and approval by Credit Risk, Compliance and the accountable business owner.

## 5. Regulatory and customer response
- Assess GDPR personal-data breach notification duties separately from the Article 22 rights and safeguards analysis.
- Provide affected individuals with clear information and access to applicable review or contest mechanisms.
- Assess reporting duties to financial supervisors and consumer-protection authorities based on the institution's jurisdiction, licence and materiality thresholds.
- Record decisions, rationale, notifications, customer outcomes and lessons learned.

## 6. Closure criteria
The incident may close only when the root cause is documented, the affected population is reconciled, customer remediation is tracked, controls are retested, residual risks are accepted by an authorised owner and post-incident actions have due dates.
