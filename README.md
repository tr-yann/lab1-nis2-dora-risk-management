# Lab 1: NIS2 DORA Ready Risk Management & Cross Framework Control Mapping

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A French mid-sized financial entity (investment services firm, ~250 employees) falls under both NIS2 and DORA. The firm has no formal risk management framework. The board requires a defensible risk register and control mapping before the next supervisory review.

## Key Features
- **30-Risk Register:** Aligned with EBIOS RM and ISO 27005, mapped to ISO 27001 and NIST CSF 2.0.
- **Automated Compliance Check:** A Python script that scans Terraform state files and maps misconfigurations directly to risks and DORA/NIS2 articles.
- **Bilingual Documentation:** Full operational runbooks, SoA drafts, and methodology in English and French.

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Risk methodology and framework mapping.
- `03-implementation/`: Python script, YAML register, and synthetic JSON state fixture (not a live Terraform state).
- `04-operations/`: Maintenance runbook.
- `05-governance/`: Statement of Applicability (SoA).
- `06-retrospective/`: Lessons learned.

## Incident reporting evidence / Preuves de déclaration des incidents

- [Incident reporting evidence (EN)](04-operations/incident-reporting-evidence_en.md)
- [Preuves de déclaration des incidents (FR)](04-operations/preuves-declaration-incidents_fr.md)

## Additional language resource / Ressource linguistique complémentaire

- [Automated gap report (EN)](03-implementation/gap_report.md)
- [Rapport automatisé des écarts (FR)](03-implementation/gap_report_fr.md)


---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 1 : Gestion des Risques et Cartographie des Contrôles (Prêt pour NIS2 DORA)

## Le Problème Métier
Une entité financière française de taille moyenne (société de gestion, ~250 employés) est soumise à la fois à NIS2 et à DORA. L'entreprise ne dispose d'aucun cadre formel de gestion des risques. Le conseil d'administration exige un registre des risques défendable avant la prochaine revue de supervision (ACPR/AMF).

## Fonctionnalités Clés
- **Registre des 30 Risques :** Aligné sur EBIOS RM et ISO 27005, mappé à l'ISO 27001 et au NIST CSF 2.0.
- **Vérification Automatisée :** Un script Python qui scanne les fichiers Terraform et relie les erreurs de configuration aux risques et aux articles DORA/NIS2.
- **Documentation Bilingue :** Runbooks, brouillons de SoA et méthodologies en anglais et en français.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Méthodologie des risques et mapping des frameworks.
- `03-implementation/` : Script Python, registre YAML et fixture JSON synthétique (pas un état Terraform réel).
- `04-operations/` : Runbook de maintenance.
- `05-governance/` : Déclaration d'Applicabilité (SoA).
- `06-retrospective/` : Retours d'expérience.


## Limites du périmètre et de l'assurance

Le script Python évalue un ensemble limité d'indicateurs issus de l'état Terraform : ACL S3 publiques, configuration du chiffrement côté serveur, paramètres S3 Block Public Access et activation de la journalisation CloudTrail. Il n'évalue pas toutes les politiques de bucket S3, les politiques de clés KMS, les paramètres CloudTrail à l'échelle de l'organisation, les contrôles d'identité ni l'ensemble des exigences NIS2/DORA/ISO 27001. Un résultat sans anomalie signifie uniquement que ces contrôles précis n'ont détecté aucun problème dans le fichier d'état fourni ; il ne constitue ni un avis de conformité ni une certification. Vérifier la provenance de l'état, le périmètre du compte et les preuves de contrôle avant toute décision de risque.

</details>



*Note : Inclut une méthodologie de risque quantitatif FAIR dans 02-architecture/






## Scope and assurance limitations

The Python checker evaluates a limited set of Terraform-state signals: public S3 ACLs, S3 server-side-encryption configuration, S3 Block Public Access flags and CloudTrail logging enablement. It does not evaluate every S3 bucket policy, KMS key policy, organisation-wide CloudTrail setting, identity control or the full requirements of NIS2/DORA/ISO 27001. A clean result means only that these specific checks found no issue in the supplied state file; it is not a compliance opinion or certification. Validate the state provenance, account scope and control evidence before using results in a risk decision.

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)
