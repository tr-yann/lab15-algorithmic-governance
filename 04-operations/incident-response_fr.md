[🇬🇧 Read in English](incident-response_en.md) | 🇫🇷 Version Française

# Playbook de Réponse aux Incidents Algorithmiques

## 1. Le Scénario
Le système automatisé de prêt de FinBank commence soudainement à rejeter un nombre disproportionné de demandes de prêt provenant d'un groupe démographique spécifique. Un client se plaint sur les réseaux sociaux et le problème devient viral.

## 2. Phase 1 : Détection et Triage
1. **Identifier l'Anomalie :** L'équipe de surveillance remarque un pic de refus de prêts et une baisse de la satisfaction client (CSAT) pour une région spécifique.
2. **Isoler le Système :** Ne pas éteindre tout le système de prêt (cela paralyserait l'activité). Au lieu de cela, basculer le système en "Mode de Révision Humaine" (un humain doit approuver chaque refus).
3. **Préserver les Logs :** Prendre un instantané des logs du système et des résultats des décisions des 30 derniers jours. Ne pas écraser la base de données.

## 3. Phase 2 : Investigation
1. **Vérifier le Pipeline de Données :** Le fournisseur a-t-il mis à jour le modèle sous-jacent ? Un flux de données récent a-t-il provoqué un changement dans la distribution des données (Data Drift) ?
2. **Auditer le Biais :** Exécuter les métriques d'équité sur les transactions récentes. Le modèle viole-t-il le seuil "Equalized Odds" ?
3. **Impliquer le Fournisseur :** Escalader le problème à TechNova AI. Exiger une explication de tout changement récent du modèle.

## 4. Phase 3 : Remédiation
1. **Rollback :** Si le fournisseur a publié une nouvelle version du modèle récemment, revenir à la version précédente et stable.
2. **Réentraînement :** Si le problème est dû au Data Drift, le fournisseur doit réentraîner le modèle sur un ensemble de données équilibré et représentatif.
3. **Remédiation Client :** Identifier tous les clients qui ont été injustement rejetés pendant la fenêtre de l'incident. Les contacter, s'excuser et réviser manuellement leurs demandes.

## 5. Phase 4 : Déclaration Réglementaire
- **RGPD Article 22 :** La banque doit notifier le DPO. Si la décision automatisée a causé un préjudice financier, le client a le droit d'exiger une révision humaine.
- **EU AI Act :** Si l'incident a causé un préjudice aux droits fondamentaux, il doit être signalé à l'autorité nationale de surveillance du marché.
