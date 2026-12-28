[Read in English](runbook_en.md) | Version Française

# Runbook Opérationnel : Maintenance du Registre des Risques et Conformité

## Objectif
Ce runbook définit la cadence opérationnelle pour maintenir le registre des risques et assurer une conformité continue avec NIS2, DORA et l'ISO 27001.

## Tâches Hebdomadaires
- **Revue des Nouveaux Incidents :** S'assurer que tout nouvel incident de sécurité est consigné dans le registre (s'il n'est pas déjà couvert par un risque existant).
- **Mise à jour des Scores :** Ajuster les scores de probabilité/impact en fonction des nouvelles informations sur les menaces (ex: avis de l'ANSSI).

## Tâches Mensuelles
- **Scan Automatisé de Conformité :** Exécuter `python 03-implementation/compliance_check.py` sur le dernier fichier d'état Terraform.
- **Remédiation des Écarts :** Examiner le fichier `gap_report.md` généré, faire valider chaque constat et son applicabilité par un responsable habilité, puis créer les tickets de remédiation appropriés.
- **Mise à jour du SoA :** Mettre à jour la Déclaration d'Applicabilité (SoA) si des contrôles ont été remédiés ou ajoutés.

## Tâches Trimestrielles
- **Comité de Revue des Risques :** Présenter les 5 principaux risques et les progrès de traitement au CISO/CTO.
- **Revue du Paysage des Menaces :** Mettre à jour les sources de risque dans le registre en fonction des récentes attaques sectorielles.

## Tâches Annuelles
- **Atelier EBIOS RM Complet :** Réexécuter les 5 ateliers pour réévaluer les scénarios stratégiques et opérationnels.
- **Audit Interne :** Réviser le registre des risques par rapport à l'ISO 27001 Clause 9 (Évaluation des Performances).

## Applicabilité et limites des preuves

La périodicité ci-dessus constitue une suggestion opérationnelle interne, et non une fréquence réglementaire. Exécuter le script de conformité uniquement sur un fichier d'état documenté, actuel et autorisé ; confirmer sa source, son horodatage, le compte et l'environnement concernés. Un rapport d'écarts généré constitue un résultat technique à un instant donné, et non un avis de conformité. Ne créer des tickets de remédiation ni modifier la Déclaration d'applicabilité qu'après validation du constat et de son applicabilité par un responsable habilité.
