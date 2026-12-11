[🇬🇧 Read in English](algorithmic-policy_en.md) | 🇫🇷 Version Française

# Politique d'Entreprise sur les Systèmes de Décision Automatisés

## 1. Objectif
Cette politique établit les règles pour le développement, l'acquisition et l'utilisation de systèmes de décision automatisés chez FinBank. Elle garantit la conformité avec l'EU AI Act, le RGPD et l'appétit pour le risque interne.

## 2. Périmètre
Cette politique s'applique à tous les employés, sous-traitants et fournisseurs tiers qui construisent ou utilisent des systèmes prenant des décisions automatisées affectant les clients (ex: approbations de prêt, limites de crédit, détection de fraude).

## 3. Le Mandat du "Human in the Loop" (Humain dans la Boucle)
- **Décisions à Haut Risque :** Pour toute décision automatisée ayant un impact significatif sur le bien-être financier d'un client (ex: refuser un prêt immobilier), un humain doit avoir le dernier mot. La machine ne peut fournir qu'une *recommandation*.
- **Exception :** Les décisions à fort volume et à faible impact (ex: signaler une transaction de 10 € pour fraude) peuvent être entièrement automatisées, à condition que le client puisse facilement faire appel.

## 4. Règles d'Utilisation des Données
- **Données Clients :** Les données clients ne peuvent pas être utilisées pour entraîner des modèles de fondation sans consentement explicite et éclairé.
- **Outils Génératifs Publics :** Il est strictement interdit aux employés de coller des données personnelles (PII), du code source ou des données financières internes dans des outils génératifs publics (ex: ChatGPT, Claude).

## 5. Exigences pour les Fournisseurs
Tous les fournisseurs de systèmes de décision automatisés doivent :
1. Fournir une model card et une documentation technique.
2. Permettre à FinBank de réaliser un audit de leurs données d'entraînement.
3. Se conformer à l'EU AI Act (même si le fournisseur est basé en dehors de l'UE).
