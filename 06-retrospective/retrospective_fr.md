[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 1

## Ce qui a bien fonctionné
- **Intégration EBIOS RM + ISO 27005 :** L'utilisation d'EBIOS RM comme méthode principale a fourni une structure d'atelier claire, tandis que la terminologie ISO 27005 l'a rendue défendable à l'international.
- **Exemple de contrôle automatisé :** Le script Python illustre comment certains champs du registre des risques peuvent être vérifiés à partir de données structurées d'Infrastructure as Code. Il s'agit d'un outil de validation limité, et non d'un système GRC automatisé ni d'une preuve de conformité réglementaire.
- **Cartographie multi-référentiels :** La mise en correspondance de certains risques avec ISO 27001, NIST CSF 2.0, NIS2 et DORA illustre l'analyse de thèmes de contrôle communs. L'applicabilité et les doublons doivent être évalués au regard du périmètre réglementaire réel de l'entité.

## Ce que je ferais différemment
- **Inventaire des Actifs d'Abord :** EBIOS RM suppose que vous disposez déjà d'un inventaire des actifs. J'aurais dû construire l'inventaire avant de rédiger les scénarios de risque.
- **État Terraform Réel :** Le script Python a été testé sur un fichier `.tfstate` factice. Le tester sur un véritable environnement AWS fournirait des cas limites plus réalistes.

## Risques Résiduels
- La cotation des risques reste subjective (qualitative). Un modèle quantitatif (comme FAIR) pourrait être appliqué à l'avenir.
- Le registre des risques tiers est un modèle, non rempli avec de vrais contrats.
- Les délais de déclaration NIS2/DORA n'ont pas encore été testés via un exercice sur table (sera abordé dans le Lab 3).

## Prochaines Étapes
- Passer au **Lab 2 : Zone de Transit Cloud (Landing Zone) Multi-Frameworks** pour implémenter les garde-fous techniques réels (Terraform) que ce registre des risques exige.


