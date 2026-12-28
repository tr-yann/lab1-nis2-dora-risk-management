# Lab 1: DORA and NIS2 Risk Management & Cross-Framework Control Mapping

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
This fictional case study assumes a French mid-sized financial entity (investment services firm, approximately 250 employees) whose activities fall within DORA. Any residual NIS2 applicability must be assessed separately against the entity's classification and French transposition; the two regimes must not be assumed to apply cumulatively to the same ICT risk-management requirements. The scenario begins with an incomplete risk-management framework and a board request for a risk register and control mapping.

## Key Features
- **30-Risk Register:** Aligned with EBIOS RM and ISO 27005, mapped to ISO 27001 and NIST CSF 2.0.
- **Selected baseline control check:** A Python script that evaluates a limited set of Terraform-state signals and maps findings to risk-register references and selected framework controls. It is not a compliance assessment.
- **Bilingual Documentation:** Full operational runbooks, SoA drafts, and methodology in English and French.

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Risk methodology and framework mapping.
- `03-implementation/`: Python script, YAML register, and synthetic JSON state fixture (not a live Terraform state).
- `04-operations/`: Maintenance runbook.
- `05-governance/`: Statement of Applicability (SoA).
- `06-retrospective/`: Lessons learned.

## Incident reporting evidence / Preuves de déclaration des incidents

- [Incident reporting evidence (EN)](04-operations/incident-reporting-evidence.en.md)
- [Preuves de déclaration des incidents (FR)](04-operations/preuves-declaration-incidents.fr.md)

## Additional language resource / Ressource linguistique complémentaire

- [Automated gap report (EN)]([English](03-implementation/gap_report.en.md) | [Français](03-implementation/gap_report.fr.md))
- [Rapport automatisé des écarts (FR)](03-implementation/gap_report.fr.md)


---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 1 : Gestion des risques DORA/NIS2 et cartographie inter-référentiels

## Le Problème Métier
Ce cas d'étude fictif suppose une entité financière française de taille moyenne (société de services d'investissement, environ 250 salariés) dont les activités relèvent de DORA. Toute applicabilité résiduelle de NIS2 doit être évaluée séparément au regard de la classification de l'entité et de la transposition française ; il ne faut pas présumer que les deux régimes s'appliquent cumulativement aux mêmes exigences de gestion des risques TIC. Le scénario part d'un cadre de gestion des risques incomplet et d'une demande du conseil visant un registre des risques et une cartographie des contrôles.

## Fonctionnalités Clés
- **Registre des 30 Risques :** Aligné sur EBIOS RM et ISO 27005, mappé à l'ISO 27001 et au NIST CSF 2.0.
- **Vérification de contrôles ciblés :** Un script Python qui évalue un ensemble limité d’indicateurs issus d’un fichier d’état Terraform et met les constats en correspondance avec le registre des risques et certains contrôles de référentiels. Il ne s’agit pas d’une évaluation de conformité.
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










## Scope and assurance limitations

The Python checker evaluates a limited set of Terraform-state signals: public S3 ACLs, S3 server-side-encryption configuration, S3 Block Public Access flags and CloudTrail logging enablement. It does not evaluate every S3 bucket policy, KMS key policy, organisation-wide CloudTrail setting, identity control or the full requirements of NIS2/DORA/ISO 27001. A clean result means only that these specific checks found no issue in the supplied state file; it is not a compliance opinion or certification. Validate the state provenance, account scope and control evidence before using results in a risk decision.

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)

## Risk-register governance assurance / Assurance du registre des risques

- [Risk-register governance assurance methodology (EN/FR)](05-governance/risk-register-governance-assurance.en-fr.md)
- [Risk scoring, treatment and appetite validation](03-implementation/risk_governance.py)
- [Automated governance tests](tests/test_risk_governance.py)

## Executive leadership deliverables

- [Executive cyber risk oversight pack (EN)](05-governance/executive-risk-oversight-pack.en.md)
- [Dossier de pilotage exécutif des risques cyber (FR)](05-governance/executive-risk-oversight-pack.fr.md)
