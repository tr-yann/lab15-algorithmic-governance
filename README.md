# Lab 15: Deterministic Decision Governance

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A financial institution plans to procure a third-party system based exclusively on deterministic rules and decision tables to support selected customer credit decisions. The CISO, DPO, Compliance and Credit Risk functions must assess the decision logic, legal basis, customer safeguards, data protection, security and supplier controls before deployment. The scope is limited to explicitly defined rules and their controlled execution.

## Key Features
- **Decision Classification:** Identify decisions with legal or similarly significant effects and determine whether GDPR Article 22 applies.
- **Governance Framework:** Establish accountable decision owners, approval thresholds, change control, monitoring and independent challenge.
- **Vendor Assessment:** Review rule transparency, version control, test evidence, audit trails, data handling, resilience and subcontractors.
- **Incident Response:** Detect harmful outcomes, suspend affected rules, route cases to human review and remediate impacted customers.

## Advanced implementation / Implémentation avancée

- [Deterministic decision trace and override assurance (EN/FR)](05-governance/deterministic-decision-trace-assurance_en_fr.md)
- Deterministic rules engine and automated tests: `03-implementation/deterministic_decision.py`, `tests/test_deterministic_decision.py`.

## Repository Structure
- `01-context/`: Business scenario and control objectives.
- `02-architecture/`: Decision-risk classification and governance design.
- `03-implementation/`: Third-party supplier assessment.
- `04-operations/`: Decision-system incident response playbook.
- `05-governance/`: Corporate policy for automated decisions.

---

<details>
<summary><b>Version française</b></summary>

<a id="french-version"></a>
# Lab 15 : Gouvernance des décisions déterministes

## Problématique métier
Un établissement financier envisage de recourir à un système tiers reposant exclusivement sur des règles déterministes et des tables de décision afin d'assister certaines décisions de crédit. Le RSSI, le DPO, la Conformité et la Direction des Risques doivent évaluer la logique décisionnelle, la base juridique, les garanties offertes aux clients, la protection des données, la sécurité et les contrôles du fournisseur avant tout déploiement. Le périmètre est limité à des règles explicitement définies et à leur exécution maîtrisée.

## Fonctionnalités clés
- **Classification des décisions :** Identifier les décisions produisant des effets juridiques ou significatifs et déterminer l'applicabilité de l'article 22 du RGPD.
- **Cadre de gouvernance :** Définir les responsables, seuils d'approbation, contrôles des changements, mécanismes de surveillance et revues indépendantes.
- **Évaluation du fournisseur :** Examiner la transparence des règles, leur versionnement, les tests, les journaux d'audit, le traitement des données, la résilience et les sous-traitants.
- **Gestion des incidents :** Détecter les effets préjudiciables, suspendre les règles concernées, orienter les dossiers vers une revue humaine et remédier aux impacts clients.

## Structure du dépôt
- `01-context/` : Scénario métier et objectifs de contrôle.
- `02-architecture/` : Classification des risques décisionnels et conception de la gouvernance.
- `03-implementation/` : Évaluation du fournisseur tiers.
- `04-operations/` : Procédure de réponse aux incidents décisionnels.
- `05-governance/` : Politique d'entreprise relative aux décisions automatisées.

</details>

## Threat and resilience assurance / Assurance des menaces et de la résilience

- [Threat and resilience assurance (EN/FR)](docs/DETERMINISTIC_DECISION_ASSURANCE_EN_FR.md)


## Decision governance and outcome assurance / Gouvernance décisionnelle et assurance des résultats

- [Deterministic decision governance (EN/FR)](05-governance/deterministic-decision-governance-and-outcome-assurance_en_fr.md)


## Scenario status / Statut du scénario

The financial institution, supplier, decision rules and customer outcomes are fictional. The materials describe a governance design for a proposed deterministic rules-based system; they do not describe a deployed credit decision service or actual customer outcomes.

L’établissement financier, le fournisseur, les règles de décision et les résultats clients sont fictifs. Les documents décrivent une conception de gouvernance pour un système déterministe à règles envisagé ; ils ne décrivent ni un service de décision de crédit déployé ni des résultats clients réels.
