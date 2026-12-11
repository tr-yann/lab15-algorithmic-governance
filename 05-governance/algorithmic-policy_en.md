[🇫🇷 Lire en Français](algorithmic-policy_fr.md) | 🇬🇧 English Version

# Corporate Policy on Automated Decision Systems

## 1. Purpose
This policy establishes the rules for the development, procurement, and use of automated decision-making systems at FinBank. It ensures compliance with the EU AI Act, GDPR, and internal risk appetite.

## 2. Scope
This policy applies to all employees, contractors, and third-party vendors who build or use systems that make automated decisions affecting customers (e.g., loan approvals, credit limits, fraud detection).

## 3. The "Human in the Loop" Mandate
- **High-Risk Decisions:** For any automated decision that significantly impacts a customer's financial well-being (e.g., rejecting a mortgage), a human must have the final say. The machine can only provide a *recommendation*.
- **Exception:** High-volume, low-impact decisions (e.g., flagging a €10 transaction for fraud) can be fully automated, provided the customer can easily appeal.

## 4. Data Usage Rules
- **Customer Data:** Customer data cannot be used to train foundation models without explicit, informed consent.
- **Public Generative Tools:** Employees are strictly prohibited from pasting customer PII, source code, or internal financial data into public generative tools (e.g., ChatGPT, Claude).

## 5. Vendor Requirements
All vendors providing automated decision systems must:
1. Provide a model card and technical documentation.
2. Allow FinBank to conduct an audit of their training data.
3. Comply with the EU AI Act (even if the vendor is based outside the EU).
