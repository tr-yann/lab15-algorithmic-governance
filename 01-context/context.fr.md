# Contexte : décisions de crédit automatisées fondées sur des règles

## Scénario
FinBank envisage d'acquérir un moteur de règles tiers pour certaines étapes de son parcours de crédit à la consommation. Le moteur applique des critères d'éligibilité documentés, des seuils de solvabilité et des tables de décision. Il peut recommander un résultat à un analyste crédit ou, pour des cas à faible impact strictement définis, exécuter une décision préalablement approuvée. Il applique des règles déterministes et des tables de décision documentées.

## Principaux risques
1. **Droits fondamentaux et traitement des clients :** des règles incorrectes, opaques ou discriminatoires peuvent conduire à des refus injustifiés ou à des conditions incohérentes.
2. **Protection des données :** l'établissement doit identifier la base juridique, les finalités, les catégories de données, les durées de conservation, les sources et les rôles de responsable/sous-traitant. Une AIPD peut être nécessaire.
3. **Décisions automatisées :** lorsqu'une décision repose exclusivement sur un traitement automatisé et produit des effets juridiques ou affecte significativement une personne, les restrictions et garanties de l'article 22 du RGPD doivent être évaluées.
4. **Risque opérationnel et sécurité :** modification non autorisée des règles, données obsolètes, abus d'API, privilèges excessifs, journaux insuffisants ou indisponibilité du fournisseur peuvent fausser les décisions.

## Contraintes de gouvernance et de conformité
- Principes du RGPD, droits des personnes et garanties de l'article 22 lorsqu'il s'applique.
- Exigences applicables en matière de crédit à la consommation, d'égalité, de non-discrimination et de conduite des affaires dans chaque juridiction.
- Orientations et attentes prudentielles pertinentes concernant l'octroi de prêts, l'évaluation de la solvabilité et la gouvernance, lorsqu'elles s'appliquent.
- Contrôles contractuels relatifs au traitement, à la sécurité, aux audits, aux sous-traitants, aux incidents, à la continuité et à la réversibilité.

## Critères de réussite
1. Classification juridique et analyse des risques documentées pour chaque type de décision.
2. Évaluation complète du fournisseur avec preuves et responsables identifiés.
3. Traçabilité des versions de règles, données d'entrée, résultats, dérogations et approbations.
4. Revue humaine, explication et mécanisme de contestation adaptés à la décision.
5. Procédures de retour arrière, de gestion des incidents et de réparation testées.


FinBank est une organisation fictive utilisée pour l'étude de cas. Le scénario et les enregistrements de décision sont illustratifs et ne prouvent ni le déploiement d'un service de décision de crédit, ni un résultat concernant un client réel, ni une validation juridique.
