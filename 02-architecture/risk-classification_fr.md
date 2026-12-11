[🇬🇧 Read in English](risk-classification_en.md) | 🇫🇷 Version Française

# Classification des Risques EU AI Act

## 1. Les Quatre Niveaux de Risque
L'EU AI Act classe les systèmes en fonction du risque qu'ils posent pour la santé, la sécurité ou les droits fondamentaux des citoyens.

1. **Risque Inacceptable :** Totalement interdit (ex: notation sociale par les gouvernements, manipulation subliminale).
2. **Haut Risque :** Autorisé, mais soumis à une conformité stricte (ex: infrastructure critique, décisions d'emploi, notation de crédit).
3. **Risque Limité :** Soumis à des obligations de transparence (ex: les chatbots doivent divulguer qu'ils sont des machines).
4. **Risque Minimal :** Aucune obligation spécifique (ex: filtres anti-spam, jeux vidéo).

## 2. Classification du Chatbot FinBank
- **Fonction :** Le chatbot répond aux questions sur les soldes de comptes et traite les demandes de pré-approbation de prêt.
- **Évaluation Juridique :** Étant donné que le chatbot aide à la **notation de crédit** (pré-approbation de prêt), il est classé comme un **Système à Haut Risque** au titre de l'Annexe III de l'AI Act.
- **Impact :** Cette classification signifie que FinBank ne peut pas sput in place "le brancher". Elle doit mettre en œuvre un cadre de gouvernance rigoureux.

## 3. Obligations de Conformité pour les Systèmes à Haut Risque
En tant que déployeur d'un système à haut risque, FinBank doit :
1. **Système de Gestion des Risques :** Établir un processus continu de gestion des risques (Article 9).
2. **Gouvernance des Données :** S'assurer que le fournisseur a utilisé des données de haute qualité et non biaisées pour entraîner le modèle (Article 10).
3. **Documentation Technique :** Tenir un dossier prouvant le fonctionnement du système.
4. **Tenue de Registres :** Enregistrer automatiquement chaque décision prise par le système (Article 12).
5. **Supervision Humaine :** S'assurer qu'un humain peut annuler la décision de la machine (Article 14).
6. **Transparence :** Notifier au client qu'il interagit avec une machine (Article 52).
