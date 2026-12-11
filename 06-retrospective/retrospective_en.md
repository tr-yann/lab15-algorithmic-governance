[🇫🇷 Lire en Français](retrospective_fr.md) | 🇬🇧 English Version

# Retrospective: Lab 15

## What Worked Well
- **Risk Classification:** The EU AI Act classification was the most critical step. By determining that the loan chatbot is "High-Risk," we unlocked a whole set of mandatory controls (human oversight, logging, transparency) that would otherwise have been missed.
- **Vendor Assessment:** The questionnaire proved that you cannot just trust the vendor's marketing. You need to ask hard technical questions about data siloing, prompt injection defenses, and bias testing.

## What I Would Do Differently
- **Continuous Monitoring:** I would add a section on "Model Monitoring." In production, the bank needs a dashboard to track model drift and fairness metrics daily, not just during an incident.
- **User Education:** I would include a communication plan for customers. Customers need to know they are talking to a bot, and they need to understand their rights under GDPR Article 22.

## Residual Risks
- **Black Box Models:** Even with model cards, some foundation models are "black boxes." We may never fully understand why the algorithm made a specific decision. We mitigate this by enforcing human review for high-impact decisions.
- **Regulatory Evolution:** The EU AI Act is new, and the put in placeing standards (ISO 42001) are still maturing. The policy will need to be updated as regulators issue new guidance.
