[Read in English](context_en.md) | Version Française

# Contexte : Gestion des risques NIS2/DORA pour une entité financière française

## Problématique métier
Le cas d'étude porte sur une société d'investissement française fictive de taille moyenne (environ 250 salariés et 40 M EUR de chiffre d'affaires). Il est supposé que cette société entre dans le champ d'application de DORA et qu'elle peut également être identifiée comme entité essentielle ou importante au titre des dispositions françaises transposant NIS2. Pour les exigences qui se recoupent, le dispositif de gestion des risques TIC et de notification des incidents TIC doit donc être conçu autour de DORA, en tant qu'acte juridique sectoriel spécifique. Les obligations NIS2 résiduelles pertinentes et les mécanismes nationaux de coordination doivent être évalués séparément ; le scénario ne présume pas que les articles 21 et 23 de NIS2 s'appliquent cumulativement aux mêmes exigences déjà couvertes par DORA.

La société ne dispose d'aucun cadre formel de gestion des risques. Le conseil d'administration exige un registre des risques défendable et une cartographie des contrôles avant la prochaine revue de supervision. L'autorité compétente et le circuit de supervision applicables doivent être confirmés en fonction de l'agrément et des activités réels de la société ; les références à l'ACPR et à l'AMF sont illustratives et ne constituent pas une qualification juridique.

## Contraintes réglementaires
- **DORA (règlement (UE) 2022/2554)** : chapitre II (gestion du risque TIC), chapitre III (gestion des incidents liés aux TIC), chapitre IV (risque lié aux prestataires tiers TIC) et chapitre V (tests de résilience opérationnelle numérique).
- **NIS2 (directive (UE) 2022/2555)** : pour les entités financières relevant de DORA, celui-ci constitue l'acte juridique sectoriel spécifique pour les exigences qui se recoupent en matière de gestion des risques TIC et de notification des incidents. D'autres dispositions de NIS2 peuvent rester pertinentes selon la classification de l'entité et la transposition française ; elles doivent être évaluées séparément, sans dupliquer les exigences sectorielles couvertes par DORA.
- **RGPD** : article 32 (sécurité du traitement), article 35 (AIPD).
- **ISO 27001:2022** : exigences du SMSI et contrôles de l'annexe A.
- **ISO 27005:2022** : lignes directrices sur la gestion des risques (cadre de référence, et non méthode imposée).
- **EBIOS RM** : méthode de gestion des risques de l'ANSSI, utilisée ici pour structurer l'évaluation.
- **NIST CSF 2.0** : fonctions Gouverner/Identifier/Protéger/Détecter/Répondre/Récupérer.

## Critères de réussite
1. Registre de plus de 30 risques, chacun évalué et attribué à un propriétaire.
2. Chaque risque est associé aux contrôles de l'annexe A de l'ISO 27001 et aux fonctions du NIST CSF 2.0.
3. Les exigences DORA relatives à la gestion des risques TIC et aux incidents sont explicitement couvertes.
4. Les obligations NIS2 résiduelles pertinentes et les exigences nationales de coordination sont identifiées sans dupliquer les exigences sectorielles de DORA.
5. Script automatisé de vérification de la conformité produisant un rapport d'écarts.
6. Projet de Déclaration d'applicabilité (SoA).

## Périmètre
- Inclus : systèmes TIC soutenant les services d'investissement, traitement des données clients et prestataires tiers TIC.
- Exclus : sécurité physique (chantier distinct), sécurité RH (politique distincte).

Il s'agit d'un cas d'étude de portfolio, et non d'un avis juridique ni d'une détermination de la classification réglementaire d'une entreprise réelle.
