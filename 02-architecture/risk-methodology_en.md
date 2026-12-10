# Risk Assessment Methodology

## Framework Choice: EBIOS RM as ISO 27005 Implementation

EBIOS RM (ANSSI) is the French national risk management method. ISO 27005:2022 
provides a model for risk management but does not prescribe a specific method. 
EBIOS RM is a valid instantiation of ISO 27005, widely recognized in France and 
increasingly in Europe.

**Decision:** Use EBIOS RM as primary method (French regulatory context, 
ANSSI recognition), with ISO 27005 as the conceptual framework for terminology 
and risk model. This satisfies both French supervisory expectations and 
international standards.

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
- **Intentional threat sources** (EBIOS RM focus): cybercriminals, state-sponsored, 
  insiders, hacktivists
- **Unintentional threat sources** (ISO 27005 requirement, added): human error, 
  technical failure, natural disaster
- Output: threat source register, business value assessment

### Workshop 3: Strategic Scenarios
- Map threat sources to business objectives
- Output: strategic risk scenarios (e.g., "state-sponsored actor targets client 
  data to cause reputational damage")

### Workshop 4: Operational Scenarios
- Map strategic scenarios to technical attack paths (MITRE ATT&CK)
- Output: operational scenarios with likelihood/impact

### Workshop 5: Risk Treatment
- Treatment options: avoid, reduce, transfer, accept
- Map to ISO 27001 Annex A controls
- Output: risk register with treatment plans, SoA draft

## Risk Scoring

**Likelihood** (1-4): based on threat capability, exposure, existing controls
**Impact** (1-4): based on NIS2/DORA/GDPR consequences (regulatory, financial, 
reputational, operational)
**Risk level** = Likelihood × Impact (1-16)

- 1-4: Low (accept)
- 5-8: Medium (monitor, treat if cost-effective)
- 9-12: High (treat required)
- 13-16: Critical (immediate treatment, board escalation)

## Control Mapping Approach

Every risk mapped to:
1. **ISO 27001:2022 Annex A** controls (primary)
2. **ISO 27002:2022** implementation guidance (how to implement)
3. **NIST CSF 2.0** function/category (Govern/Identify/Protect/Detect/Respond/Recover)
4. **NIS2 Article 21** requirement (if applicable)
5. **DORA** requirement (if applicable)

## Data Schema

```yaml
risk:
  id: RISK-001
  title: "Unauthorized access to client investment data"
  threat_source: "External cybercriminal"
  threat_type: "intentional"  # or "unintentional"
  asset: "Client data platform"
  likelihood: 3
  impact: 4
  risk_level: 12  # High
  owner: "CISO"
  treatment: "reduce"
  controls:
    iso27001: ["A.5.15", "A.8.2", "A.8.5"]
    iso27002: ["5.15", "8.2", "8.5"]
    nist_csf: ["PR.AA-01", "PR.AA-03", "PR.DS-01"]
    nis2_art21: ["21(2)(a)", "21(2)(h)"]
    dora: ["Art.9", "Art.10"]
  residual_risk: 6
  review_date: "2027-01-15"