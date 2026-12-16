# Retour d'expérience : Lab 15

## Ce qui a bien fonctionné
- **Traçabilité des décisions :** Le catalogue des règles, l'historique des versions et les traces de décision permettent de reconstituer les raisons d'un résultat client.
- **Responsabilités de contrôle :** La répartition des responsabilités entre Risques de crédit, Juridique, Conformité, DPO et Sécurité évite que le fournisseur devienne de facto propriétaire de la décision.
- **Garanties clients :** La revue humaine, l'explication et les voies de contestation sont traitées comme des contrôles opérationnels, et pas uniquement comme des engagements de politique.

## Axes d'amélioration
- **Surveillance des résultats :** Définir une référence pour les taux d'acceptation/refus, dérogations, réclamations, recours et défauts de qualité des données. Analyser les groupes de clients pertinents de manière licite et proportionnée.
- **Assurance des changements :** Imposer des tests de non-régression, une approbation indépendante et un déploiement progressif pour toute modification importante des règles ou seuils.
- **Préparation opérationnelle :** Tester avant la production l'arrêt d'urgence, le retour arrière, la réparation des préjudices clients et l'escalade fournisseur.

## Risques résiduels
- **Complexité des règles :** L'interaction entre règles et exceptions peut produire des résultats difficiles à comprendre pour les équipes et les clients. Maintenir une justification décisionnelle simplifiée et rationaliser périodiquement les règles.
- **Qualité des données :** Des données sources incorrectes ou obsolètes peuvent produire des résultats injustes même si la logique est correcte. Définir les propriétaires de données, les rapprochements et les voies de rectification.
- **Dépendance fournisseur :** Une indisponibilité ou une perte de support du fournisseur peut perturber les décisions de crédit. Maintenir des dispositifs testés de continuité, portabilité et réversibilité.
- **Interprétation juridique :** L'applicabilité de l'article 22 dépend du processus décisionnel réel et de ses effets. Obtenir une analyse juridique propre à chaque juridiction plutôt que de s'appuyer sur une classification technologique générique.
