[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Déploiement d'un Système de Décision Automatisé

## Le Scénario
"FinBank" souhaite déployer un système automatisé sur son portail client pour répondre aux questions sur les soldes de comptes, les demandes de prêt et l'historique des transactions. Le système utilise l'apprentissage automatique pour analyser la demande du client et générer une réponse. Le système est fourni par un fournisseur SaaS basé aux États-Unis.

## Les Risques
1. **Risque Réglementaire (EU AI Act) :** Ce système est-il qualifié de "Haut Risque" au titre du nouveau règlement européen sur l'IA ? Si oui, il nécessite une stricte supervision humaine, de la transparence et un enregistrement dans la base de données de l'UE.
2. **Risque pour la Vie Privée (RGPD) :** Le système traite des données personnelles (PII) des clients. Où sont stockées les données ? Sont-elles utilisées pour entraîner le modèle de fondation du fournisseur ?
3. **Risque de Sécurité :** Les attaques par injection de prompt. Un utilisateur malveillant pourrait tromper le système pour qu'il révèle les données financières d'un autre client.

## Contraintes Réglementaires et de Conformité
- **EU AI Act (2024) :** La référence mondiale pour la réglementation algorithmique.
- **NIST AI RMF 1.0 :** Le cadre américain de gestion des risques des systèmes automatisés.
- **ISO/IEC 42001:2023 :** La norme pour les Systèmes de Management de la prise de décision automatisée.
- **RGPD Article 22 :** Prise de décision individuelle automatisée (l'utilisateur a le droit de ne pas être soumis à une décision purement automatisée).

## Critères de Succès
1. **Classification :** Une classification claire et défendable du système automatisé au titre de l'EU AI Act.
2. **Diligence Raisonnable du Fournisseur :** Une évaluation complétée de la gouvernance du fournisseur.
3. **Contrôles Techniques :** Des exigences pour les défenses contre l'injection de prompt et l'anonymisation des données.
4. **Gouvernance :** Une politique d'entreprise définissant ce que les employés sont autorisés à faire avec les outils génératifs publics.
