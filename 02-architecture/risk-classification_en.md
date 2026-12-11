[🇫🇷 Lire en Français](risk-classification_fr.md) | 🇬🇧 English Version

# EU AI Act Risk Classification

## 1. The Four Risk Tiers
The EU AI Act classifies systems based on the risk they pose to the health, safety, or fundamental rights of citizens.

1. **Unacceptable Risk:** Banned entirely (e.g., social scoring by governments, subliminal manipulation).
2. **High Risk:** Permitted, but subject to strict compliance (e.g., critical infrastructure, employment decisions, credit scoring).
3. **Limited Risk:** Subject to transparency obligations (e.g., chatbots must disclose they are machines).
4. **Minimal Risk:** No specific obligations (e.g., spam filters, video games).

## 2. Classifying the FinBank Chatbot
- **Function:** The chatbot answers questions about account balances and processes loan pre-approval requests.
- **Legal Assessment:** Because the chatbot assists with **credit scoring** (loan pre-approval), it is classified as a **High-Risk System** under Annex III of the AI Act.
- **Impact:** This classification means FinBank cannot just "plug it in." They must put in place a rigorous governance framework.

## 3. Compliance Obligations for High-Risk Systems
As a deployer of a High-Risk system, FinBank must:
1. **Risk Management System:** Establish a continuous risk management process (Article 9).
2. **Data Governance:** Ensure the vendor used high-quality, unbiased data to train the model (Article 10).
3. **Technical Documentation:** Maintain a dossier proving how the system works.
4. **Record-Keeping:** Automatically log every decision the system makes (Article 12).
5. **Human Oversight:** Ensure a human can override the machine's decision (Article 14).
6. **Transparency:** Notify the customer that they are interacting with a machine (Article 52).
