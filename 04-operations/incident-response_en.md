[🇫🇷 Lire en Français](incident-response_fr.md) | 🇬🇧 English Version

# Algorithmic Incident Response Playbook

## 1. The Scenario
The FinBank automated loan system suddenly starts rejecting a disproportionate number of loan applications from a specific demographic group. A customer complains on social media, and the issue goes viral.

## 2. Phase 1: Detection and Triage
1. **Identify the Anomaly:** The monitoring team notices a spike in loan rejections and a drop in customer satisfaction (CSAT) for a specific region.
2. **Isolate the System:** Do not shut down the entire loan system (this would halt the business). Instead, switch the system to "Human Review Mode" (a human must approve every rejection).
3. **Preserve Logs:** Take a snapshot of the system's logs and decision outputs for the last 30 days. Do not overwrite the database.

## 3. Phase 2: Investigation
1. **Check the Data Pipeline:** Did the vendor update the underlying model? Did a recent data feed cause a shift in the data distribution (Data Drift)?
2. **Audit the Bias:** Run the fairness metrics against the recent transactions. Is the model violating the "Equalized Odds" threshold?
3. **Engage the Vendor:** Escalate the issue to TechNova AI. Demand an explanation of any recent model changes.

## 4. Phase 3: Remediation
1. **Rollback:** If the vendor released a new model version recently, roll back to the previous, stable version.
2. **Retrain:** If the issue is data drift, the vendor must retrain the model on a balanced, representative dataset.
3. **Customer Remediation:** Identify all customers who were unfairly rejected during the incident window. Reach out to them, apologize, and manually review their applications.

## 5. Phase 4: Regulatory Reporting
- **GDPR Article 22:** The bank must notify the DPO. If the automated decision caused financial harm, the customer has the right to demand a human review.
- **EU AI Act:** If the incident caused harm to fundamental rights, it must be reported to the national market surveillance authority.
