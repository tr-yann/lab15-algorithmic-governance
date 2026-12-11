[🇬🇧 Read in English](vendor-assessment_en.md) | 🇫🇷 Version Française

# Évaluation d'un Système Automatisé Tiers

## 1. Informations sur le Fournisseur
- **Nom du Fournisseur :** TechNova AI (Fictif)
- **Nom du Système :** FinBot Assistant
- **Version :** 2.4

## 2. Transparence et Explicabilité
- **Q :** Pouvez-vous fournir une "Model Card" ou une documentation technique expliquant comment le modèle prend ses décisions ?
  - **Réponse du Fournisseur :** Oui, nous fournissons une model card standard détaillant l'architecture (basée sur Transformer) et les sources de données d'entraînement.
- **Q :** Pouvez-vous expliquer une décision spécifique de refus de crédit pour un client donné ?
  - **Réponse du Fournisseur :** Nous fournissons une API de "code de raison" qui génère les 3 principales caractéristiques ayant contribué au refus.

## 3. Vie Privée des Données (RGPD)
- **Q :** Les données clients sont-elles utilisées pour entraîner ou affiner vos modèles de fondation ?
  - **Réponse du Fournisseur :** Non. Les données clients sont isolées et chiffrées. Elles ne sont utilisées que pour l'inférence, pas pour l'entraînement.
- **Q :** Où les données sont-elles traitées et stockées ?
  - **Réponse du Fournisseur :** Les données sont traitées dans l'UE (région de Francfort) et stockées dans l'UE. Aucune donnée ne quitte l'UE.

## 4. Sécurité et solidesse
- **Q :** Comment vous protégez-vous contre l'"Injection de Prompt" (les utilisateurs trompant le bot pour révéler d'autres données) ?
  - **Réponse du Fournisseur :** Nous utilisons une défense à double couche : un classificateur d'entrée qui bloque les prompts malveillants, et un filtre de sortie qui scanne les PII avant d'afficher la réponse.
- **Q :** Avez-vous mené des tests d'intrusion ou des tests contradictoires (red teaming) ?
  - **Réponse du Fournisseur :** Oui, nous menons des tests contradictoires chaque trimestre. Nous pouvons partager le résumé exécutif du dernier rapport sous NDA.

## 5. Biais et Équité
- **Q :** Comment vous assurez-vous que le modèle ne discrimine pas en fonction du sexe, de l'origine ethnique ou de l'âge ?
  - **Réponse du Fournisseur :** Nous testons le modèle sur un ensemble de données équilibré et mesurons les métriques d'équité (Parité Démographique, Equalized Odds) avant chaque version majeure.

## 6. Évaluation du CISO
- **Niveau de Risque :** Moyen.
- **Condition d'Approbation :** Le fournisseur doit signer un Accord de Traitement des Données (DPA) et fournir le rapport de test contradictoire. La banque doit mettre en œuvre une revue humaine (human-in-the-loop) pour tous les refus de prêt supérieurs à 50 000 €.
