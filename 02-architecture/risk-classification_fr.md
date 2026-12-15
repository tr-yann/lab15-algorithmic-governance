# Classification des risques des décisions automatisées

## 1. Classer selon l'impact de la décision
Chaque cas d'usage doit être classé selon ses effets réels, et non selon l'étiquette technologique.

| Niveau | Type de décision | Socle de gouvernance |
| --- | --- | --- |
| 1 — Administratif | Routage, vérification de complétude, prise de rendez-vous | Contrôle d'accès, vérification de l'exactitude, journalisation et correction manuelle |
| 2 — Matériel avec revue | Recommandation d'éligibilité ou indicateur de solvabilité examiné par un agent habilité avant décision | Règles approuvées, justification documentée, compétence du réviseur, journal des dérogations et tests périodiques des résultats |
| 3 — Décision automatisée significative | Décision exclusivement automatisée pouvant produire des effets juridiques ou similaires importants pour une personne | Analyse juridique au titre de l'article 22 du RGPD, examen des exceptions et garanties, information compréhensible, intervention humaine lorsque requise et procédure de contestation |
| 4 — Critique / systémique | Modification de règles ou défaut de données susceptible d'affecter une population importante ou de créer une inégalité systémique | Approbation formelle des changements, tests indépendants, déploiement progressif, arrêt d'urgence, retour arrière et acceptation du risque par la direction compétente |

## 2. Évaluation de FinBank
- **Fonction :** appliquer des règles d'éligibilité et de solvabilité aux demandes de crédit à la consommation.
- **Parcours décisionnel :** une recommandation est examinée par un analyste crédit pour les cas standards. Tout refus automatisé ou toute décision produisant des effets juridiques ou similaires importants doit faire l'objet d'une analyse spécifique au regard de l'article 22.
- **Conclusion juridique :** ne pas supposer que l'article 22 s'applique à tout calcul fondé sur des règles, ni qu'une intervention humaine rend automatiquement la décision non automatisée. Documenter le parcours réel, la portée effective de l'intervention humaine et la base juridique applicable à chaque cas.
- **Preuves requises :** cartographies de processus, catalogue de règles, dictionnaire de données, journaux de décision, consignes de revue, dérogations, informations clients et AIPD si nécessaire.

## 3. Exigences minimales de contrôle
1. Tenir un inventaire des cas d'usage, responsables, finalités et catégories de clients concernés.
2. Versionner les règles et imposer une approbation à deux personnes avant toute modification en production.
3. Tester l'exactitude, la cohérence, les écarts de résultats et les cas limites avant chaque mise en production puis périodiquement.
4. Enregistrer pour chaque décision la version des règles, la provenance des données, le résultat, les motifs, l'action du réviseur et l'horodatage.
5. Fournir une information claire et un moyen pratique de demander une intervention humaine ou de contester une décision lorsque cela est requis.
6. Rapprocher les données sources, limiter les privilèges et surveiller les activités du fournisseur et des API.
7. Définir les seuils de suspension, le retour arrière et les responsabilités de réparation des préjudices clients.
