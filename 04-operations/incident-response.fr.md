# Procédure de réponse aux incidents d'un système de décision automatisée

## 1. Scénario
Une nouvelle version du moteur de règles provoque une hausse importante des refus de crédit pour un segment de clientèle défini. Le premier triage révèle une modification du seuil de solvabilité et un possible défaut de correspondance des données sources.

## 2. Détection et triage
1. Détecter les variations inhabituelles des taux d'acceptation/refus, réclamations, dérogations, erreurs de qualité des données ou écarts par rapport aux seuils approuvés.
2. Ouvrir un dossier d'incident ; désigner un responsable d'incident, un responsable Risques de crédit, le DPO et un contact Juridique.
3. Identifier les versions de règles, fenêtres de déploiement, sources de données et populations de clients concernées.
4. Si un préjudice client ou un impact systémique est plausible, suspendre la règle concernée ou orienter les dossiers affectés vers une revue humaine qualifiée. Préserver le service lorsque cela reste sûr.

## 3. Enquête et conservation des preuves
1. Préserver des copies intègres des versions de règles, approbations, provenance des données, traces de décision, journaux système et enregistrements de déploiement.
2. Comparer la version concernée à la dernière version approuvée et reproduire des résultats représentatifs.
3. Vérifier les correspondances de données sources, paramètres de seuil, journaux d'accès, changements non autorisés et activités du fournisseur.
4. Évaluer l'ampleur de l'impact, le préjudice client, les écarts de résultats, les implications en matière de données personnelles et toute violation de données.
5. Ne pas écraser ni corriger silencieusement les historiques de décision.

## 4. Confinement et reprise
1. Revenir au dernier jeu de règles validé ou désactiver le parcours décisionnel concerné.
2. Imposer une revue humaine documentée pour les demandes affectées et les décisions ayant un impact significatif.
3. Corriger le défaut de données ou de règles par une approbation à deux personnes et des tests de non-régression.
4. Réexaminer les dossiers affectés lorsque cela est licite et approprié ; informer et réparer les préjudices clients par les canaux approuvés.
5. Reprendre l'automatisation uniquement après validation indépendante et approbation des Risques de crédit, de la Conformité et du responsable métier.

## 5. Réponse réglementaire et client
- Évaluer séparément les obligations de notification d'une violation de données personnelles au titre du RGPD et les droits/garanties de l'article 22.
- Fournir aux personnes concernées une information claire et l'accès aux mécanismes applicables de revue ou de contestation.
- Évaluer les obligations de déclaration aux superviseurs financiers et autorités de protection des consommateurs selon la juridiction, l'agrément et les seuils de matérialité.
- Documenter les décisions, justifications, notifications, résultats clients et enseignements.

## 6. Critères de clôture
L'incident ne peut être clôturé qu'après documentation de la cause racine, rapprochement de la population affectée, suivi des mesures de réparation, nouveaux tests des contrôles, acceptation du risque résiduel par un responsable habilité et attribution d'échéances aux actions post-incident.
