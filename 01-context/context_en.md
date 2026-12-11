[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Automated Decision System Deployment

## The Scenario
"FinBank" wants to deploy an automated system on its customer portal to answer questions about account balances, loan applications, and transaction history. The system uses machine learning to analyze the customer's request and generate a response. The system is provided by a US-based SaaS vendor.

## The Risks
1. **Regulatory Risk (EU AI Act):** Does this system qualify as "High-Risk" under the new European AI Act? If so, it requires strict human oversight, transparency, and registration in the EU database.
2. **Privacy Risk (GDPR):** The system processes customer PII. Where is the data stored? Is it being used to train the vendor's foundation model?
3. **Security Risk:** Prompt injection attacks. A malicious user could trick the system into revealing another customer's financial data.

## Regulatory and Compliance Constraints
- **EU AI Act (2024):** The global benchmark for algorithmic regulation.
- **NIST AI RMF 1.0:** The US framework for risk management of automated systems.
- **ISO/IEC 42001:2023:** The standard for Management Systems for automated decision-making.
- **GDPR Article 22:** Automated individual decision-making (the user has the right not to be subject to a purely automated decision).

## Success Criteria
1. **Classification:** A clear, defensible classification of the automated system under the EU AI Act.
2. **Vendor Due Diligence:** A completed assessment of the vendor's governance.
3. **Technical Controls:** Requirements for prompt injection defenses and data anonymization.
4. **Governance:** A corporate policy defining what employees are allowed to do with public generative tools.
