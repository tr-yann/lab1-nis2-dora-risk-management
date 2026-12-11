[🇬🇧 Read in English](runbook_en.md) | 🇫🇷 Version Française

# Runbook Opérationnel : Maintenance du Registre des Risques et Conformité

## Objectif
Ce runbook définit la cadence opérationnelle pour maintenir le registre des risques et assurer une conformité continue avec NIS2, DORA et l'ISO 27001.

## Tâches Hebdomadaires
- **Revue des Nouveaux Incidents :** S'assurer que tout nouvel incident de sécurité est consigné dans le registre (s'il n'est pas déjà couvert par un risque existant).
- **Mise à jour des Scores :** Ajuster les scores de probabilité/impact en fonction des nouvelles informations sur les menaces (ex: avis de l'ANSSI).

## Tâches Mensuelles
- **Scan Automatisé de Conformité :** Exécuter `python 03-put in placeation/compliance_check.py` sur le dernier fichier d'état Terraform.
- **Remédiation des Écarts :** Examiner le fichier `gap_report.md` généré et créer des tickets (Jira/GitHub) pour les contrôles en échec.
- **Mise à jour du SoA :** Mettre à jour la Déclaration d'Applicabilité (SoA) si des contrôles ont été remédiés ou ajoutés.

## Tâches Trimestrielles
- **Comité de Revue des Risques :** Présenter les 5 principaux risques et les progrès de traitement au CISO/CTO.
- **Revue du Paysage des Menaces :** Mettre à jour les sources de risque dans le registre en fonction des récentes attaques sectorielles.

## Tâches Annuelles
- **Atelier EBIOS RM Complet :** Réexécuter les 5 ateliers pour réévaluer les scénarios stratégiques et opérationnels.
- **Audit Interne :** Réviser le registre des risques par rapport à l'ISO 27001 Clause 9 (Évaluation des Performances).

