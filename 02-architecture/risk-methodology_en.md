[Lire en Français](risk-methodology_fr.md) | English Version

# Risk Assessment Methodology

## Framework Choice: EBIOS RM as ISO 27005 implementation

EBIOS RM (ANSSI) is the French national risk management method. ISO 27005:2022 provides a model for risk management but does not prescribe a specific method. EBIOS RM is a valid instantiation of ISO 27005, widely recognized in France and increasingly in Europe.

**Decision:** Use EBIOS RM as primary method (French regulatory context, ANSSI recognition), with ISO 27005 as the conceptual framework for terminology and risk model. This provides a structured method for the French context and a traceable relationship to ISO 27005. Applicability, supervisory expectations and the current source requirements must still be validated for the entity and its activities.

**Alternatives rejected:**
- Pure ISO 27005: too abstract, no concrete workshop structure
- OCTAVE: less recognized in French financial sector
- CRAMM: legacy, declining adoption

## EBIOS RM Five Workshops (adapted)

### Workshop 1: Scope and Security Baseline
- Define scope: investment services platform, client data, ICT providers
- Security baseline: ISO 27001 Annex A + NIS2 Art. 21 + DORA Ch. II
- Output: scope document, asset inventory, baseline control set

### Workshop 2: Risk Sources and Objectives
- **Intentional threat sources** (EBIOS RM focus): cybercriminals, state-sponsored, insiders, hacktivists
- **Unintentional threat sources** (ISO 27005 requirement, added): human error, technical failure, natural disaster
- Output: threat source register, business value assessment

### Workshop 3: Strategic Scenarios
- Map threat sources to business objectives
- Output: strategic risk scenarios (e.g., "state-sponsored actor targets client data to cause reputational damage")

### Workshop 4: Operational Scenarios
- Map strategic scenarios to technical attack paths (MITRE ATT&CK)
- Output: operational scenarios with likelihood/impact

### Workshop 5: Risk Treatment
- Treatment options: avoid, reduce, transfer, accept
- Map to ISO 27001 Annex A controls
- Output: risk register with treatment plans, SoA draft

## Risk Scoring

**Likelihood** (1-4): based on threat capability, exposure, existing controls
**Impact** (1-4): based on NIS2/DORA/GDPR consequences (regulatory, financial, reputational, operational)
**Risk level** = Likelihood × Impact (1-16)

- 1-4: Low (accept)
- 5-8: Medium (monitor, treat if cost-effective)
- 9-12: High (treat required)
- 13-16: Critical (immediate treatment, board escalation)

## Control Mapping Approach

Every risk mapped to:
1. **ISO 27001:2022 Annex A** controls (primary)
2. **ISO 27002:2022** implementation guidance (how to put in place)
3. **NIST CSF 2.0** function/category (Govern/Identify/Protect/Detect/Respond/Recover)
4. **NIS2 Article 21** requirement (if applicable)
5. **DORA** requirement (if applicable)

## 5. PSSIE Alignment (French State Requirements)
For organizations working with the French public sector (or critical entities), the risk methodology must also align with the **PSSIE** (Politique de Sécurité des Systèmes d'Information de l'État).

While ISO 27005 and EBIOS RM focus on the organization's risk, the PSSIE focuses on the protection of State information and the continuity of public services.
- **Mapping:** Every risk related to public services (e.g., hosting citizen data) must be mapped to the PSSIE security zones (e.g., "Zone de confiance", "Zone démilitarisée").
- **Homologation:** The risk treatment plan must feed into the **Homologation de Sécurité (HAS)** process, which is mandatory for State information systems. Our risk register serves as the core input for the HAS dossier.

## Applicability and interpretation note

EBIOS RM is a structured risk-assessment method that can be used consistently with ISO 27005 principles; avoid claiming that its use automatically satisfies every supervisory expectation. The scoring bands in this document are an internal illustrative model, not an ISO, NIS2 or DORA scale. The PSSIE is relevant to French State information systems and arrangements within its scope; it is not automatically mandatory for every private-sector organisation or every critical entity. Confirm applicability and any homologation requirement with the competent authority and contracting framework.
