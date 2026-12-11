[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Gestion des Risques Prête pour NIS2/DORA pour une Entité Financière Française

## Le Problème Métier
Une entité financière française de taille moyenne (société de services d'investissement, ~250 employés, ~40M€ de chiffre d'affaires) est soumise à la fois à NIS2 (en tant qu'"entité importante" du secteur financier) et à DORA (en tant qu'entité financière). L'entreprise ne dispose d'aucun cadre formel de gestion des risques. Le conseil d'administration exige un registre des risques défendable et une cartographie des contrôles avant la prochaine revue de supervision (ACPR/AMF).

## Contraintes Réglementaires
- **NIS2** : Article 21 (mesures de gestion des risques), Article 23 (notification des incidents)
- **DORA** : Chapitre II (gestion du risque lié aux TIC), Chapitre IV (risque lié aux tiers)
- **RGPD** : Article 32 (sécurité du traitement), Article 35 (AIPD)
- **ISO 27001:2022** : Exigences du SMSI, contrôles de l'Annexe A
- **ISO 27005:2022** : Lignes directrices sur la gestion des risques (modèle, pas méthode)
- **EBIOS RM** : Méthode de l'ANSSI (standard national français, instanciation de l'ISO 27005)
- **NIST CSF 2.0** : Fonctions Gouverner/Identifier/Protéger/Détecter/Répondre/Récupérer

## Critères de Succès
1. Registre des risques avec 30+ risques, chacun évalué et attribué à un propriétaire
2. Chaque risque est mappé aux contrôles de l'Annexe A de l'ISO 27001 et aux fonctions du NIST CSF 2.0
3. Les exigences de l'Article 21 de NIS2 sont explicitement couvertes
4. Les exigences de DORA sur les risques TIC et les tiers sont traitées
5. Script automatisé de vérification de la conformité produisant un rapport d'écart (gap report)
6. Projet de Déclaration d'Applicabilité (SoA)

## Périmètre
- **Inclus** : Systèmes TIC soutenant les services d'investissement, traitement des données clients, fournisseurs TIC tiers
- **Exclus** : Sécurité physique (chantier séparé), sécurité RH (politique séparée)

