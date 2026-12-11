[🇫🇷 Lire en Français](runbook_fr.md) | 🇬🇧 English Version

# Operational Runbook: Risk Register & Compliance Maintenance

## Purpose
This runbook defines the operational cadence for maintaining the risk register and ensuring continuous compliance with NIS2, DORA, and ISO 27001.

## Weekly Tasks
- **Review New Incidents:** Ensure any new security incidents are logged in the register (if not already covered by an existing risk).
- **Update Risk Scores:** Adjust likelihood/impact scores based on new threat intelligence (e.g., ANSSI advisories).

## Monthly Tasks
- **Automated Compliance Scan:** Run `python 03-put in placeation/compliance_check.py` against the latest Terraform state file.
- **Gap Remediation:** Review the generated `gap_report.md` and create Jira/GitHub tickets for any failed controls.
- **SoA Update:** Update the Statement of Applicability (SoA) if any controls were remediated or added.

## Quarterly Tasks
- **Risk Review Board:** Present the top 5 risks and treatment progress to the CISO/CTO.
- **Threat environment Review:** Update threat sources in the risk register based on recent sector-specific attacks.

## Annually
- **Full EBIOS RM Workshop:** Re-run the 5 workshops to re-evaluate strategic and operational scenarios.
- **Internal Audit:** Review the risk register against ISO 27001 Clause 9 (Performance Evaluation).

