[🇫🇷 Lire en Français](vendor-assessment_fr.md) | 🇬🇧 English Version

# Third-Party Automated System Assessment

## 1. Vendor Information
- **Vendor Name:** TechNova AI (Fictional)
- **System Name:** FinBot Assistant
- **Version:** 2.4

## 2. Transparency and Explainability
- **Q:** Can you provide a "Model Card" or technical documentation explaining how the model makes decisions?
  - **Vendor Answer:** Yes, we provide a standard model card detailing the architecture (Transformer-based) and the training data sources.
- **Q:** Can you explain a specific credit rejection decision for a single customer?
  - **Vendor Answer:** We provide a "reason code" API that generates the top 3 features that contributed to the rejection.

## 3. Data Privacy (GDPR)
- **Q:** Is customer data used to train or fine-tune your foundation models?
  - **Vendor Answer:** No. Customer data is siloed and encrypted. It is only used for inference, not for training.
- **Q:** Where is the data processed and stored?
  - **Vendor Answer:** Data is processed in the EU (Frankfurt region) and stored in the EU. No data leaves the EU.

## 4. Security and solidness
- **Q:** How do you protect against "Prompt Injection" (users tricking the bot into revealing other data)?
  - **Vendor Answer:** We use a dual-layer defense: an input classifier that blocks malicious prompts, and an output filter that scans for PII before displaying the response.
- **Q:** Have you conducted red teaming or adversarial testing?
  - **Vendor Answer:** Yes, we conduct quarterly red teaming. We can share the executive summary of the last report under NDA.

## 5. Bias and Fairness
- **Q:** How do you ensure the model does not discriminate based on gender, ethnicity, or age?
  - **Vendor Answer:** We test the model against a balanced dataset and measure fairness metrics (Demographic Parity, Equalized Odds) before every major release.

## 6. CISO Assessment
- **Risk Rating:** Medium.
- **Condition for Approval:** The vendor must sign a Data Processing Agreement (DPA) and provide the red teaming report. The bank must put in place a human-in-the-loop review for all loan rejections above €50,000.
