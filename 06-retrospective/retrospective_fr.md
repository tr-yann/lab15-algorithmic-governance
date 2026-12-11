[🇬🇧 Read in English](retrospective_en.md) | 🇫🇷 Version Française

# Retour d'Expérience : Lab 15

## Ce qui a bien fonctionné
- **Classification des Risques :** La classification EU AI Act a été l'étape la plus critique. En déterminant que le chatbot de prêt est "à Haut Risque", nous avons débloqué tout un ensemble de contrôles obligatoires (supervision humaine, journalisation, transparence) qui auraient autrement été manqués.
- **Évaluation du Fournisseur :** Le questionnaire a prouvé que l'on ne peut pas se fier uniquement au marketing du fournisseur. Il faut poser des questions techniques difficiles sur l'isolement des données, les défenses contre l'injection de prompt et les tests de biais.

## Ce que je ferais différemment
- **Surveillance Continue :** J'ajouterais une section sur la "Surveillance du Modèle". En production, la banque a besoin d'un tableau de bord pour suivre la dérive du modèle et les métriques d'équité au quotidien, pas seulement pendant un incident.
- **Éducation des Utilisateurs :** J'inclurais un plan de communication pour les clients. Les clients doivent savoir qu'ils parlent à un bot et comprendre leurs droits en vertu de l'Article 22 du RGPD.

## Risques Résiduels
- **Modèles "Boîte Noire" :** Même avec des model cards, certains modèles de fondation sont des "boîtes noires". Nous ne comprendrons peut-être jamais pleinement pourquoi l'algorithme a pris une décision spécifique. Nous atténuons cela en imposant une révision humaine pour les décisions à fort impact.
- **Évolution Réglementaire :** L'EU AI Act est nouveau et les normes de mise en œuvre (ISO 42001) sont encore en maturation. La politique devra être mise à jour au fur et à mesure que les régulateurs publient de nouvelles directives.
