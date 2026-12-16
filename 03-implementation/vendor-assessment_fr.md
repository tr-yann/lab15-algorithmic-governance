# Évaluation d'un moteur de règles tiers

## 1. Fournisseur et service
- **Fournisseur :** DecisionFlow Ltd (fictif)
- **Service :** CreditRules Platform
- **Version :** 2.4 (illustrative)
- **Rôle de traitement :** sous-traitant agissant sur instructions documentées du responsable de traitement, sous réserve de validation juridique.

## 2. Logique décisionnelle et transparence
- **Question :** Le fournisseur peut-il communiquer le catalogue complet des règles, les tables de décision, les codes motifs et l'historique des versions ?
  - **Réponse illustrative :** Oui. Chaque règle possède un responsable, une justification, une approbation, une date d'entrée en vigueur et un historique des changements.
- **Question :** FinBank peut-elle reproduire le résultat obtenu pour un client donné ?
  - **Réponse illustrative :** Oui, à partir de la version des règles, de l'instantané des données d'entrée, des codes motifs et de l'horodatage d'exécution.
- **Preuves requises :** catalogue des règles, trace de décision, cas de test, notes de version et approbations.

## 3. Protection des données
- Quelles données personnelles sont collectées, déduites ou restituées ?
- Quelles sont les finalités, bases juridiques, durées de conservation et procédures d'exercice des droits ?
- Des sous-traitants ultérieurs, transferts internationaux ou accès de support à distance sont-ils impliqués ?
- **Preuves requises :** cartographie des flux, accord de traitement, liste des sous-traitants, preuves de conservation/suppression, mesures de sécurité et AIPD si nécessaire.

## 4. Sécurité et résilience
- Les accès administrateurs, MFA, séparation des tâches et journaux d'activité privilégiée sont-ils imposés ?
- Les API sont-elles authentifiées, limitées en débit et protégées contre le rejeu, l'altération et les accès non autorisés ?
- Les paquets de règles sont-ils signés ou contrôlés en intégrité, et une version antérieure approuvée peut-elle être restaurée ?
- Des tests de sécurité indépendants, une notification d'incident et des tests de continuité sont-ils disponibles ?
- **Preuves requises :** revue des accès, synthèse des tests API, échantillon de gestion des changements, synthèse de test d'intrusion, SLA incident et test de reprise.

## 5. Équité, exactitude et garanties clients
- Le fournisseur teste-t-il les résultats entre groupes de clients pertinents selon des méthodes licites et proportionnées ?
- Les variables de substitution, défauts de qualité des données et seuils incohérents sont-ils évalués ?
- FinBank peut-elle expliquer les principaux facteurs et références de règles d'un résultat dans un langage compréhensible ?
- Le client peut-il demander une intervention humaine et contester un résultat lorsque cela s'applique ?
- **Preuves requises :** méthodologie de test, analyse des résultats, limites documentées, information client et procédure de recours.

## 6. Évaluation RSSI / DPO / Risques de crédit
- **Évaluation initiale :** moyenne, sous réserve de revue des preuves.
- **Conditions préalables à la production :** analyse juridique complète, y compris l'applicabilité de l'article 22 ; approbation de l'AIPD si nécessaire ; validation de l'exactitude des règles et des tests de résultats ; signature des clauses de traitement et de sécurité ; vérification des droits d'audit, SLA incidents, réversibilité et suppression ; test de la revue humaine et du retour arrière.
- **Décision :** aucune mise en production avant clôture de toutes les conditions par des responsables de contrôle nommés.
