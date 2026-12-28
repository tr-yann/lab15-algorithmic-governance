# Risk Classification for Automated Decisions

## 1. Classify by decision impact
Classify each use case by its actual effect, not by the technology label.

| Tier | Decision type | Governance baseline |
| --- | --- | --- |
| 1 : Administrative | Routing, document completeness checks, appointment scheduling | Access control, accuracy checks, audit logging and manual correction |
| 2 : Material but reviewable | Eligibility recommendation or affordability flag reviewed by an authorised officer before decision | Approved rules, documented rationale, reviewer competence, override logging and periodic outcome testing |
| 3 : Significant automated decision | Solely automated decision that may produce legal or similarly significant effects for an individual | Legal assessment under GDPR Article 22, applicable exception analysis, safeguards, meaningful information, human intervention where required and contest process |
| 4 : Critical / systemic | A rules change or data defect may affect a large customer population or create systemic unfairness | Formal change approval, independent testing, staged deployment, kill switch, rollback and executive risk acceptance |

## 2. FinBank assessment
- **Function:** Apply eligibility and affordability rules to consumer-credit applications.
- **Decision path:** A recommendation is reviewed by a credit officer for standard cases. Any automated refusal or other decision with legal or similarly significant effects must be separately assessed against Article 22.
- **Legal conclusion:** Do not assume Article 22 applies to every rules-based calculation or that human review automatically makes a decision non-automated. Document the actual decision path, the meaningfulness of human intervention and the applicable legal basis for each use case.
- **Required evidence:** Process maps, rule catalogue, data dictionary, decision logs, reviewer guidance, override records, customer notices and DPIA where required.

## 3. Minimum control requirements
1. Maintain an inventory of decision use cases, owners, purposes and affected customer groups.
2. Version-control rules and require maker-checker approval before production changes.
3. Test accuracy, consistency, disparate outcomes and edge cases before release and periodically thereafter.
4. Record the rule version, input data provenance, output, reason codes, reviewer action and timestamp for each decision.
5. Provide clear customer information and a practical route to request human intervention or contest a decision where required.
6. Reconcile source data, restrict privileged access and monitor supplier and API activity.
7. Define suspension thresholds, rollback procedures and customer-remediation ownership.
