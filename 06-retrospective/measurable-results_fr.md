# Résultats mesurables et registre des preuves

Ce lab est un exercice de conception de gouvernance. Aucune donnée client réelle, preuve fournisseur ou mesure de production n'a été utilisée. Le tableau définit les preuves nécessaires pour valider les contrôles proposés ; il ne prétend pas que ces contrôles ont été déployés.

| Mesure | Cible / critère d'acceptation | Preuves requises | Statut actuel |
|---|---|---|---|
| Traçabilité des décisions | Reconstituer une décision à partir de la version des règles, de la provenance des données, des motifs et de l'horodatage | Trace reproductible et catalogue approuvé des règles | Non testé |
| Contrôle des changements | Toute modification importante en production dispose d'une approbation à deux personnes et de preuves de non-régression | Ticket de changement, approbations, résultats de tests et enregistrement de mise en production | Conception définie |
| Revue humaine | Le réviseur dispose de l'autorité, des compétences, des informations et du temps nécessaires pour réexaminer le résultat | Procédure, formation et échantillon de dérogation | Non testé |
| Contestation client | Les demandes applicables sont orientées, suivies et résolues dans les délais approuvés | Information client, workflow et échantillon de dossier anonymisé | Conception définie |
| Surveillance des résultats | Références et seuils approuvés avant toute surveillance en production | Dictionnaire de données, définitions des métriques, validation des seuils et preuve du tableau de bord | Non mesuré |
| Réversibilité fournisseur | La restitution/suppression des données et la transition du service peuvent être exécutées et prouvées | Clauses contractuelles, plan de sortie et compte rendu d'exercice | Non testé |

## Reproduction et revue
1. Examiner le catalogue des règles et le questionnaire fournisseur dans le répertoire d'implémentation.
2. Sélectionner un cas de décision synthétique et documenter les entrées, la version des règles, le motif et le résultat.
3. Rejouer le même cas avec la même version et comparer le résultat.
4. Modifier une règle de test dans une copie hors production ; vérifier que le changement est bloqué en l'absence d'approbation et de preuve de non-régression.
5. Enregistrer les résultats comme preuves synthétiques et ne pas utiliser de données personnelles réelles de clients.

## Limites
Ce lab ne constitue ni un avis juridique, ni un système de production, ni une AIPD achevée, ni une preuve d'assurance fournisseur. L'analyse de l'article 22 doit être menée pour chaque traitement réel et chaque juridiction.
