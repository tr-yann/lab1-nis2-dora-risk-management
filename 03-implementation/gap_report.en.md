# Selected Baseline Control Findings

**4 findings detected in the supplied demonstration dataset.**

## Detailed Findings and Risk Mapping

### Resource: `client_data_bucket`
**Issue:** Publicly accessible S3 bucket (data leakage risk; ACL is set to `public-read`).
- **ISO 27001:** A.8.12, A.8.24
- **NIST CSF 2.0:** PR.DS-05, PR.PS-01
- **DORA:** Article 9 (protection and prevention)
- **NIS2:** Do not map the same ICT risk-management requirement cumulatively where DORA applies as the sector-specific act. Any residual NIS2 applicability must be assessed separately for the entity and French transposition.

**Associated Register Risks:** RISK-002, RISK-004, RISK-011, RISK-012, RISK-027, RISK-028.

### Resource: `client_data_bucket`
**Issue:** Storage lacks server-side encryption (no encryption configuration block found).
- **ISO 27001:** A.8.24
- **NIST CSF 2.0:** PR.DS-02
- **DORA:** Article 9
- **NIS2:** Article 21(2)(h) concerns cryptography and encryption; assess only where the relevant NIS2 obligation remains applicable and do not duplicate DORA's sector-specific requirements.

**Associated Register Risks:** RISK-004, RISK-011, RISK-027, RISK-028.

### Resource: `backup_bucket`
**Issue:** Storage lacks server-side encryption (no encryption configuration block found).
- **ISO 27001:** A.8.24
- **NIST CSF 2.0:** PR.DS-02
- **DORA:** Article 9
- **NIS2:** Any residual applicability of Article 21(2)(h) must be assessed separately.

**Associated Register Risks:** RISK-004, RISK-011, RISK-027, RISK-028.

### Resource: `GLOBAL`
**Issue:** CloudTrail logging is disabled (no `aws_cloudtrail` resource exists in the environment).
- **ISO 27001:** A.8.15, A.8.16
- **NIST CSF 2.0:** DE.CM-01, DE.AE-02
- **DORA:** Articles 9-10 (protection, prevention and detection)
- **NIS2:** Article 21(2)(b) concerns incident handling, not logging. Do not use it as a direct logging-control citation; assess residual NIS2 obligations separately.

**Associated Register Risks:** RISK-001, RISK-002, RISK-010, RISK-012.

## Interpretation Limits

This report reflects only the checks executed against the supplied demonstration Terraform state. It is not an exhaustive compliance assessment, legal opinion or certification. Regulatory mappings and associated risks must be validated against the actual scope, available evidence, entity classification and organisational context before decisions are made. The findings are sample outputs and do not demonstrate that a live AWS account was assessed.
